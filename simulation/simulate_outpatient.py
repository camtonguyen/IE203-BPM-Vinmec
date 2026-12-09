#!/usr/bin/env python3
"""T49 – Mô phỏng SimPy (Discrete-Event Simulation) so sánh C1 As-Is vs To-Be.

Đồ án: IE203.G12 – Phân tích, mô hình hóa và cải tiến quy trình khám ngoại trú
tại Bệnh viện Đa khoa Quốc tế Vinmec Central Park.
Người thực hiện: Đinh Hoàng Phát (MSSV: 26410086).

LƯU Ý HỌC THUẬT:
- Tham số thời gian kế thừa các mốc Vinmec công bố (Khám lần 1: 20–40 phút,
  Trả xét nghiệm đơn giản: 60–120 phút, Bảo lãnh BHTN: 15–45 phút) và các khoảng
  giả định trong `scripts/sinh_event_log_mau.py` (`data/event_log.csv` mô phỏng).
- Năng lực nguồn lực (số quầy/phòng/bác sĩ) và tốc độ đến là giả định của nhóm.
- Mọi kết quả là kết quả MÔ PHỎNG để kiểm chứng định lượng các giả thuyết TB-01..TB-08
  trong `analysis/to-be-changes.md`, không phải số đo thực tế tại bệnh viện.

Chạy từ thư mục gốc repository:
    python simulation/simulate_outpatient.py
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import random

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import simpy

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "simulation" / "output"
FIG_DIR = ROOT / "simulation" / "figures"

DEFAULT_SEED = 20261208
DEFAULT_REPLICATIONS = 30

# Giờ làm việc ngoại trú Vinmec Central Park: 07:30-12:00 (270p) & 13:00-16:30 (210p) -> 480 phút/ngày
SHIFT_ARRIVAL_END = 420.0
SHIFT_OBSERVE_MIN = 480.0

# Tỉ lệ nhánh khớp scripts/sinh_event_log_mau.py (L01-L30)
P_BOOKED = 15 / 30           # 50% đặt hẹn trước (13 đúng giờ + 2 muộn)
P_LATE_GIVEN_BOOKED = 2 / 15
P_INSURED = 9 / 30           # 30% bảo hiểm tư nhân có bảo lãnh
P_DRUG = 21 / 30             # 70% có đơn thuốc
CLS_WEIGHTS = [
    ((), 12 / 30),           # 40% không CLS
    (("xn",), 6 / 30),       # 20% chỉ XN
    (("cdha",), 6 / 30),     # 20% chỉ CĐHA
    (("xn", "cdha"), 6 / 30) # 20% cả hai (song song)
]


@dataclass(frozen=True)
class SimConfig:
    name: str
    is_to_be: bool = False
    replications: int = DEFAULT_REPLICATIONS
    seed: int = DEFAULT_SEED
    mean_interarrival: float = 5.0  # ~85 lượt đến/ngày trong khối phòng khám mẫu
    peak_factor: float = 1.0        # 1.0 = ngày thường; 1.5 = Thứ 7 (nhân cả tốc độ đến và thời gian chờ/tiếp đón/thu ngân)

    # Năng lực nguồn lực giả định (cùng giá trị giữa As-Is và To-Be trong cặp so sánh chuẩn)
    cap_reception: int = 2
    cap_nurse: int = 2
    cap_doctor: int = 6
    cap_lab: int = 2
    cap_imaging: int = 2
    cap_cashier: int = 3
    cap_pharmacist: int = 2

    # Tham số cải tiến To-Be (TB-01 .. TB-08)
    app_checkin_rate: float = 0.50       # TB-01: tỉ lệ đã khai hồ sơ trên app (QR check-in)
    app_pay_rate: float = 0.60           # TB-03: tỉ lệ thanh toán qua app/QR (thay vì tại quầy)
    enable_tb05_priority: bool = True    # TB-05: báo có KQ (bỏ trễ 2-5p) & ưu tiên Khám lần 2
    enable_tb07_auto_claim: bool = True  # TB-07: gửi hồ sơ bảo lãnh tự động (bỏ trễ gửi 5-10p)
    enable_tb08_parallel_drug: bool = True  # TB-08: soạn thuốc song song chờ bảo lãnh/thanh toán


def merge_intervals(intervals: list[tuple[float, float]]) -> float:
    """Tính tổng độ dài hợp các khoảng thời gian (tránh cộng trùng khi song song, theo chuẩn T44)."""
    if not intervals:
        return 0.0
    sorted_iv = sorted(intervals, key=lambda x: x[0])
    total = 0.0
    cur_s, cur_e = sorted_iv[0]
    for s, e in sorted_iv[1:]:
        if s <= cur_e:
            cur_e = max(cur_e, e)
        else:
            total += max(0.0, cur_e - cur_s)
            cur_s, cur_e = s, e
    total += max(0.0, cur_e - cur_s)
    return total


class OutpatientResources:
    """Tập nguồn lực bệnh viện ngoại trú trong một lần chạy mô phỏng."""

    def __init__(self, env: simpy.Environment, cfg: SimConfig):
        self.env = env
        self.cfg = cfg
        self.reception = simpy.Resource(env, capacity=cfg.cap_reception)
        self.nurse = simpy.Resource(env, capacity=cfg.cap_nurse)
        self.doctor = simpy.PriorityResource(env, capacity=cfg.cap_doctor)
        self.lab = simpy.Resource(env, capacity=cfg.cap_lab)
        self.imaging = simpy.Resource(env, capacity=cfg.cap_imaging)
        self.cashier = simpy.Resource(env, capacity=cfg.cap_cashier)
        self.pharmacist = simpy.Resource(env, capacity=cfg.cap_pharmacist)

        self.busy = {
            "Lễ tân": 0.0,
            "Điều dưỡng": 0.0,
            "Bác sĩ": 0.0,
            "KTV XN": 0.0,
            "KTV CĐHA": 0.0,
            "Thu ngân": 0.0,
            "Dược sĩ": 0.0,
        }
        self.records: list[dict] = []


def sample_cls(rng: random.Random) -> tuple[str, ...]:
    r = rng.random()
    acc = 0.0
    for val, w in CLS_WEIGHTS:
        acc += w
        if r <= acc:
            return val
    return ()


def simulate_patient(env: simpy.Environment, pid: str, res: OutpatientResources, rng: random.Random):
    """Mô phỏng hành trình 1 lượt khám C1 (As-Is hoặc To-Be theo TB-01..TB-08)."""
    cfg = res.cfg
    pf = cfg.peak_factor

    is_booked = rng.random() < P_BOOKED
    # Giữ cùng tỉ lệ đến muộn giữa As-Is và To-Be (TB-02 chưa có bằng chứng làm giảm đến muộn)
    is_late = is_booked and (rng.random() < P_LATE_GIVEN_BOOKED)
    is_insured = rng.random() < P_INSURED
    cls_kinds = sample_cls(rng)
    has_drug = rng.random() < P_DRUG
    u_app_checkin = rng.random()
    pay_rng = random.Random(rng.randint(1, 10**9))

    t_arrival = env.now
    va_intervals: list[tuple[float, float]] = []
    wait_nva_total = 0.0
    counter_payments = 0
    total_payments = 0

    def do_cashier_or_app():
        nonlocal wait_nva_total, counter_payments, total_payments
        total_payments += 1
        if cfg.is_to_be and pay_rng.random() < cfg.app_pay_rate:
            # TB-03: Thanh toán qua App / QR (BVA tự phục vụ, không xếp hàng quầy thu ngân)
            dur = pay_rng.uniform(1.0, 2.0)
            yield env.timeout(dur)
            return 0.0, dur
        t0 = env.now
        with res.cashier.request() as req:
            yield req
            w = env.now - t0
            wait_nva_total += w
            # Cùng phân phối 3-10 phút tại quầy cho cả As-Is và To-Be (khớp sinh_event_log_mau.py)
            dur = pay_rng.uniform(3.0, 10.0) * pf
            yield env.timeout(dur)
            res.busy["Thu ngân"] += dur
            counter_payments += 1
            return w, dur

    # ------------------------------------------------------------------
    # 1. Tiếp đón (TB-01, TB-02)
    # ------------------------------------------------------------------
    t0 = env.now
    if cfg.is_to_be and u_app_checkin < cfg.app_checkin_rate:
        # TB-01: Quét mã QR check-in (đã khai hồ sơ trên app), tải nhẹ hỗ trợ kiosk
        dur = rng.uniform(1.0, 2.0)
        yield env.timeout(dur)
        res.busy["Lễ tân"] += dur * 0.2
        wait_reception = 0.0
    else:
        with res.reception.request() as req:
            yield req
            wait_reception = env.now - t0
            wait_nva_total += wait_reception
            # TB-01 bỏ bước lấy số riêng tại quầy (giả định 3-8p vs 3-10p ở As-Is)
            max_dur = 8.0 if cfg.is_to_be else 10.0
            dur = rng.uniform(3.0, max_dur) * pf
            yield env.timeout(dur)
            res.busy["Lễ tân"] += dur
    t_end_tiep_don = env.now

    # Đóng tạm ứng bảo lãnh nếu BHTN (C1 bước 4)
    wait_pay_total = 0.0
    if is_insured:
        w, _ = yield env.process(do_cashier_or_app())
        wait_pay_total += w

    # ------------------------------------------------------------------
    # 2. Đo sinh hiệu
    # ------------------------------------------------------------------
    t0 = env.now
    with res.nurse.request() as req:
        yield req
        w_vitals = env.now - t0
        wait_nva_total += w_vitals
        s_start = env.now
        dur_vitals = rng.uniform(3.0, 6.0)
        yield env.timeout(dur_vitals)
        va_intervals.append((s_start, env.now))
        res.busy["Điều dưỡng"] += dur_vitals

    # ------------------------------------------------------------------
    # 3. Chờ khám & Khám lần 1 (TB-02 giữ nguyên độ trễ; TB-06 cộng thời gian tư vấn đơn)
    # ------------------------------------------------------------------
    # Khớp sinh_event_log_mau.py: Chờ thêm do đến trực tiếp/muộn = 5-20 phút ở cả As-Is & To-Be
    # (TB-02 chỉ gửi số thứ tự/giờ dự kiến, không giả định tự làm ngắn thời gian chờ)
    if (not is_booked) or is_late:
        extra_wait = rng.uniform(5.0, 20.0) * pf
        yield env.timeout(extra_wait)
        wait_nva_total += extra_wait

    t0 = env.now
    with res.doctor.request(priority=1) as req:
        yield req
        w_kham1 = env.now - t0
        wait_nva_total += w_kham1
        t_start_kham1 = env.now
        s_start = env.now
        # Nguồn Vinmec công bố: mỗi lượt khám ~30 phút (20-40 phút)
        dur_kham1 = rng.uniform(20.0, 40.0)
        # TB-06: khi kê đơn trong To-Be, bác sĩ xác nhận chi phí & điều chỉnh đơn (+1..3 phút)
        if cfg.is_to_be and has_drug:
            dur_kham1 += rng.uniform(1.0, 3.0)
        yield env.timeout(dur_kham1)
        va_intervals.append((s_start, env.now))
        res.busy["Bác sĩ"] += dur_kham1

    # KPI M2 (theo định nghĩa T44): từ kết thúc Tiếp đón đến bắt đầu Khám lần 1
    kpi_m2_cho_kham = t_start_kham1 - t_end_tiep_don

    # ------------------------------------------------------------------
    # 4. Cận lâm sàng (nếu có): TB-04, TB-05
    # ------------------------------------------------------------------
    wait_cls_total = 0.0
    wait_result = 0.0
    w_kham2 = 0.0
    if cls_kinds:
        if cfg.is_to_be:
            # TB-04: Xác nhận chỉ định & chi phí dự kiến (0.5-1.5 phút)
            yield env.timeout(rng.uniform(0.5, 1.5))

        w, _ = yield env.process(do_cashier_or_app())
        wait_pay_total += w

        xn_ready_at = 0.0
        cdha_ready_at = 0.0

        def run_xn():
            nonlocal wait_cls_total, wait_nva_total, xn_ready_at
            t_req = env.now
            with res.lab.request() as req:
                yield req
                w_xn = env.now - t_req
                wait_cls_total += w_xn
                wait_nva_total += w_xn
                s_s = env.now
                dur_xn = rng.uniform(5.0, 10.0)
                yield env.timeout(dur_xn)
                va_intervals.append((s_s, env.now))
                res.busy["KTV XN"] += dur_xn
                # Nguồn Vinmec: xét nghiệm đơn giản 60-120 phút tính từ lúc lấy mẫu
                xn_ready_at = env.now + rng.uniform(60.0, 120.0)

        def run_cdha():
            nonlocal wait_cls_total, wait_nva_total, cdha_ready_at
            t_req = env.now
            with res.imaging.request() as req:
                yield req
                w_im = env.now - t_req
                wait_cls_total += w_im
                wait_nva_total += w_im
                s_s = env.now
                dur_im = rng.uniform(10.0, 30.0)
                yield env.timeout(dur_im)
                va_intervals.append((s_s, env.now))
                res.busy["KTV CĐHA"] += dur_im
                cdha_ready_at = env.now + rng.uniform(15.0, 45.0)

        procs = []
        if "xn" in cls_kinds:
            procs.append(env.process(run_xn()))
        if "cdha" in cls_kinds:
            procs.append(env.process(run_cdha()))
        yield simpy.AllOf(env, procs)

        ready_target = max(xn_ready_at, cdha_ready_at)
        wait_result = max(0.0, ready_target - env.now)
        # TB-05: báo có kết quả & giờ quay lại -> bỏ trễ nhận biết 2-5 phút khi tắt TB-05 hoặc ở As-Is
        if not (cfg.is_to_be and cfg.enable_tb05_priority):
            wait_result += rng.uniform(2.0, 5.0)
        yield env.timeout(wait_result)
        wait_nva_total += wait_result

        # Khám lần 2 - đọc kết quả (TB-05: priority=0 được ưu tiên trong To-Be)
        prio2 = 0 if (cfg.is_to_be and cfg.enable_tb05_priority) else 1
        t0 = env.now
        with res.doctor.request(priority=prio2) as req:
            yield req
            w_kham2 = env.now - t0
            wait_nva_total += w_kham2
            s_s = env.now
            dur_kham2 = rng.uniform(5.0, 15.0)
            yield env.timeout(dur_kham2)
            va_intervals.append((s_s, env.now))
            res.busy["Bác sĩ"] += dur_kham2

    # ------------------------------------------------------------------
    # 5. Bảo lãnh BHTN, Thanh toán cuối & Nhà thuốc (TB-07, TB-08)
    # ------------------------------------------------------------------
    prep_drug_proc = None
    if has_drug and cfg.is_to_be and cfg.enable_tb08_parallel_drug:
        # TB-08: Ngay khi có đơn thuốc (sau kết luận), Dược sĩ soạn thuốc song song với Bảo lãnh/Thanh toán
        def prepare_drug():
            with res.pharmacist.request() as req:
                yield req
                dur_prep = rng.uniform(3.0, 7.0)
                yield env.timeout(dur_prep)
                res.busy["Dược sĩ"] += dur_prep

        prep_drug_proc = env.process(prepare_drug())

    wait_guarantee = 0.0
    if is_insured:
        # Nguồn Vinmec: bảo lãnh 15-45 phút. Tách giả định thành: gửi hồ sơ (5-10p) + duyệt (10-35p)
        prep_send = 0.0 if (cfg.is_to_be and cfg.enable_tb07_auto_claim) else rng.uniform(5.0, 10.0)
        insurer_review = rng.uniform(10.0, 35.0)
        wait_guarantee = prep_send + insurer_review
        yield env.timeout(wait_guarantee)
        wait_nva_total += wait_guarantee
        w, _ = yield env.process(do_cashier_or_app())
        wait_pay_total += w
    elif not cls_kinds:
        w, _ = yield env.process(do_cashier_or_app())
        wait_pay_total += w
    elif has_drug:
        w, _ = yield env.process(do_cashier_or_app())
        wait_pay_total += w

    wait_pharmacy = 0.0
    if has_drug:
        if prep_drug_proc is not None:
            # Parallel Join của TB-08: chờ soạn thuốc xong (nếu chưa xong trong lúc chờ thanh toán/bảo lãnh)
            t_wait_prep = env.now
            yield prep_drug_proc
            wait_pharmacy += env.now - t_wait_prep
            wait_nva_total += env.now - t_wait_prep

            t0 = env.now
            with res.pharmacist.request() as req:
                yield req
                w_ph = env.now - t0
                wait_pharmacy += w_ph
                wait_nva_total += w_ph
                s_s = env.now
                # TB-06 + TB-08: phát & tư vấn thuốc đã soạn (giả định 2-4.5 phút)
                dur_disp = rng.uniform(2.0, 4.5)
                yield env.timeout(dur_disp)
                va_intervals.append((s_s, env.now))
                res.busy["Dược sĩ"] += dur_disp
        else:
            t0 = env.now
            with res.pharmacist.request() as req:
                yield req
                w_ph = env.now - t0
                wait_pharmacy += w_ph
                wait_nva_total += w_ph
                s_s = env.now
                # Khớp sinh_event_log_mau.py: Lĩnh thuốc 5-20 phút
                dur_disp = rng.uniform(5.0, 20.0)
                yield env.timeout(dur_disp)
                va_intervals.append((s_s, env.now))
                res.busy["Dược sĩ"] += dur_disp

    t_end = env.now
    cycle_time = t_end - t_arrival
    va_time = merge_intervals(va_intervals)
    flow_eff = (va_time / cycle_time * 100.0) if cycle_time > 0 else 0.0
    wait_ratio = (wait_nva_total / cycle_time * 100.0) if cycle_time > 0 else 0.0

    cls_group = (
        "Cả hai" if cls_kinds == ("xn", "cdha")
        else "Chỉ xét nghiệm" if cls_kinds == ("xn",)
        else "Chỉ CĐHA" if cls_kinds == ("cdha",)
        else "Không"
    )
    res.records.append({
        "patient_id": pid,
        "scenario": cfg.name,
        "cls_group": cls_group,
        "pay_group": "Bảo hiểm tư nhân" if is_insured else "Tự chi trả",
        "has_drug": has_drug,
        "arrival_time": t_arrival,
        "end_time": t_end,
        "cycle_time": cycle_time,
        "kpi_m2_cho_kham": kpi_m2_cho_kham,
        "wait_kham1": w_kham1,
        "wait_kham2": w_kham2,
        "wait_reception": wait_reception,
        "wait_vitals": w_vitals,
        "wait_cls": wait_cls_total,
        "wait_result": wait_result,
        "wait_guarantee": wait_guarantee,
        "wait_pay": wait_pay_total,
        "wait_pharmacy": wait_pharmacy,
        "wait_nva_total": wait_nva_total,
        "va_time": va_time,
        "flow_efficiency": flow_eff,
        "wait_ratio": wait_ratio,
        "total_payments": total_payments,
        "counter_payments": counter_payments,
        "completed_in_shift": t_end <= SHIFT_OBSERVE_MIN,
    })


def run_replication(cfg: SimConfig, rep_seed: int) -> tuple[pd.DataFrame, dict[str, float], float, float]:
    """Chạy 1 ngày khám mô phỏng (1 replication) với Common Random Numbers (CRN)."""
    arrival_rng = random.Random(rep_seed)
    env = simpy.Environment()
    res = OutpatientResources(env, cfg)

    def arrival_generator():
        idx = 1
        while env.now < SHIFT_ARRIVAL_END:
            eff_inter = cfg.mean_interarrival / cfg.peak_factor
            yield env.timeout(arrival_rng.expovariate(1.0 / eff_inter))
            if env.now >= SHIFT_ARRIVAL_END:
                break
            p_rng = random.Random(rep_seed * 10000 + idx)
            env.process(simulate_patient(env, f"L{idx:03d}", res, p_rng))
            idx += 1

    env.process(arrival_generator())
    env.run()

    df = pd.DataFrame(res.records)
    horizon = max(SHIFT_OBSERVE_MIN, float(df["end_time"].max()) if len(df) else SHIFT_OBSERVE_MIN)
    caps = {
        "Lễ tân": cfg.cap_reception,
        "Điều dưỡng": cfg.cap_nurse,
        "Bác sĩ": cfg.cap_doctor,
        "KTV XN": cfg.cap_lab,
        "KTV CĐHA": cfg.cap_imaging,
        "Thu ngân": cfg.cap_cashier,
        "Dược sĩ": cfg.cap_pharmacist,
    }
    util = {role: min(100.0, res.busy[role] / (caps[role] * horizon) * 100.0) for role in caps}
    arrivals = float(len(df))
    completed_480 = float(df["completed_in_shift"].sum())
    return df, util, arrivals, completed_480


def run_scenario(cfg: SimConfig) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Chạy N replications cho một kịch bản và tổng hợp kết quả."""
    all_dfs = []
    util_rows = []
    for rep in range(cfg.replications):
        df_rep, util, arr, comp = run_replication(cfg, cfg.seed + rep * 101)
        df_rep["replication"] = rep + 1
        all_dfs.append(df_rep)
        util["replication"] = rep + 1
        util["arrivals_day"] = arr
        util["completed_480_day"] = comp
        util_rows.append(util)

    return pd.concat(all_dfs, ignore_index=True), pd.DataFrame(util_rows)


def summarize_kpis(df: pd.DataFrame, df_util: pd.DataFrame) -> dict[str, float]:
    return {
        "Số lượt đến mô phỏng": float(len(df)),
        "Số lượt đến TB (ca/ngày)": float(df_util["arrivals_day"].mean()),
        "Số ca hoàn tất trong 480 phút (ca/ngày)": float(df_util["completed_480_day"].mean()),
        "Tỉ lệ hoàn tất trong 480 phút (%)": float(df["completed_in_shift"].mean() * 100.0),
        "Thời gian chu kỳ TB (phút)": float(df["cycle_time"].mean()),
        "Thời gian chu kỳ Trung vị (phút)": float(df["cycle_time"].median()),
        "Thời gian chu kỳ P90 (phút)": float(df["cycle_time"].quantile(0.90)),
        "Chờ khám KPI M2 TB (phút)": float(df["kpi_m2_cho_kham"].mean()),
        "Chờ khám lần 1 (phút)": float(df["wait_kham1"].mean()),
        "Chờ khám lần 2 - đọc KQ (phút)": float(df[df["cls_group"] != "Không"]["wait_kham2"].mean()),
        "Chờ tại quầy thu ngân (phút)": float(df["wait_pay"].mean()),
        "Chờ bảo lãnh BHTN (phút)": float(df[df["pay_group"] == "Bảo hiểm tư nhân"]["wait_guarantee"].mean()),
        "Chờ nhận thuốc (phút)": float(df[df["has_drug"]]["wait_pharmacy"].mean()),
        "Tổng thời gian chờ NVA TB (phút)": float(df["wait_nva_total"].mean()),
        "Hiệu suất dòng chảy VA (%)": float(df["flow_efficiency"].mean()),
        "Tỉ lệ thời gian chờ (%)": float(df["wait_ratio"].mean()),
        "Số lần trả tiền tại quầy TB": float(df["counter_payments"].mean()),
    }


def make_charts(df_asis: pd.DataFrame, df_tobe: pd.DataFrame, util_asis: pd.DataFrame, util_tobe: pd.DataFrame, df_sens: pd.DataFrame):
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 10})

    # Hình 1: So sánh As-Is vs To-Be (Cycle Time, KPI M2, Chờ NVA, Hiệu suất dòng chảy)
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    metrics = [
        ("Thời gian chu kỳ\n(phút)", df_asis["cycle_time"].mean(), df_tobe["cycle_time"].mean()),
        ("Chờ khám KPI M2\n(phút)", df_asis["kpi_m2_cho_kham"].mean(), df_tobe["kpi_m2_cho_kham"].mean()),
        ("Tổng chờ NVA\n(phút)", df_asis["wait_nva_total"].mean(), df_tobe["wait_nva_total"].mean()),
        ("Hiệu suất dòng chảy\n(%)", df_asis["flow_efficiency"].mean(), df_tobe["flow_efficiency"].mean()),
    ]
    labels = [m[0] for m in metrics]
    v_asis = [m[1] for m in metrics]
    v_tobe = [m[2] for m in metrics]
    x = np.arange(len(labels))
    w = 0.35
    b1 = axes[0].bar(x - w / 2, v_asis, w, label="As-Is", color="#dc2626", alpha=0.85)
    b2 = axes[0].bar(x + w / 2, v_tobe, w, label="To-Be", color="#0284c7", alpha=0.9)
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(labels)
    axes[0].set_title("Chỉ số chu trình & hiệu suất (TB 30 ngày mô phỏng)")
    axes[0].set_ylim(0, 235)
    axes[0].grid(axis="y", linestyle="--", alpha=0.5)
    axes[0].legend()
    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            axes[0].annotate(f"{h:.1f}", xy=(bar.get_x() + bar.get_width() / 2, h),
                             xytext=(0, 3), textcoords="offset points", ha="center", fontsize=9)

    axes[1].hist(df_asis["cycle_time"], bins=24, alpha=0.55, label="As-Is", color="#dc2626", density=True)
    axes[1].hist(df_tobe["cycle_time"], bins=24, alpha=0.60, label="To-Be", color="#0284c7", density=True)
    axes[1].axvline(164.0, color="#7f1d1d", linestyle="--", linewidth=1.5, label="T44 event_log TB (164,0p)")
    axes[1].set_title("Phân bố thời gian chu kỳ: As-Is vs To-Be")
    axes[1].set_xlabel("Thời gian chu kỳ (phút)")
    axes[1].set_ylabel("Mật độ")
    axes[1].grid(axis="y", linestyle="--", alpha=0.5)
    axes[1].legend()
    plt.tight_layout()
    fig.savefig(FIG_DIR / "t49-so-sanh-as-is-to-be.png", dpi=160)
    plt.close(fig)

    # Hình 2: Điểm nghẽn thời gian chờ theo công đoạn & Tỉ lệ sử dụng tài nguyên
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    wait_cols = [
        ("Tiếp đón", "wait_reception"),
        ("Đo sinh hiệu", "wait_vitals"),
        ("Khám lần 1", "wait_kham1"),
        ("Cận lâm sàng", "wait_cls"),
        ("Chờ KQ CLS", "wait_result"),
        ("Khám lần 2", "wait_kham2"),
        ("Bảo lãnh BHTN", "wait_guarantee"),
        ("Thu ngân", "wait_pay"),
        ("Nhà thuốc", "wait_pharmacy"),
    ]
    w_labels = [c[0] for c in wait_cols]
    wa = [df_asis[c[1]].mean() for c in wait_cols]
    wt = [df_tobe[c[1]].mean() for c in wait_cols]
    y = np.arange(len(w_labels))
    axes[0].barh(y - 0.18, wa, 0.35, label="As-Is", color="#dc2626", alpha=0.85)
    axes[0].barh(y + 0.18, wt, 0.35, label="To-Be", color="#0284c7", alpha=0.9)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels(w_labels)
    axes[0].invert_yaxis()
    axes[0].set_xlabel("Thời gian chờ trung bình mỗi lượt (phút)")
    axes[0].set_title("Phân rã thời gian chờ theo công đoạn")
    axes[0].grid(axis="x", linestyle="--", alpha=0.5)
    axes[0].legend()

    roles = ["Lễ tân", "Điều dưỡng", "Bác sĩ", "KTV XN", "KTV CĐHA", "Thu ngân", "Dược sĩ"]
    ua = [util_asis[r].mean() for r in roles]
    ut = [util_tobe[r].mean() for r in roles]
    xr = np.arange(len(roles))
    axes[1].bar(xr - 0.18, ua, 0.35, label="As-Is", color="#f97316", alpha=0.85)
    axes[1].bar(xr + 0.18, ut, 0.35, label="To-Be", color="#16a34a", alpha=0.85)
    axes[1].axhline(85, color="#991b1b", linestyle="--", linewidth=1.2, label="Ngưỡng tham chiếu (85%)")
    axes[1].set_xticks(xr)
    axes[1].set_xticklabels(roles, rotation=20, ha="right")
    axes[1].set_ylabel("Mức sử dụng (%)")
    axes[1].set_title("Hiệu suất sử dụng nguồn lực")
    axes[1].grid(axis="y", linestyle="--", alpha=0.5)
    axes[1].legend()
    plt.tight_layout()
    fig.savefig(FIG_DIR / "t49-tai-nguyen-va-nut-co-chai.png", dpi=160)
    plt.close(fig)

    # Hình 3: Phân tích độ nhạy (App adoption, Đánh đổi TB-05, & Đối chiếu cùng số Bác sĩ 6 vs 7)
    fig, axes = plt.subplots(1, 3, figsize=(16.0, 4.7))
    app_df = df_sens[df_sens["nhom"] == "App_Adoption"]
    axes[0].plot(app_df["tham_so"], app_df["cycle_time_mean"], marker="o", color="#0284c7", linewidth=2, label="Chu kỳ TB (phút)")
    axes[0].plot(app_df["tham_so"], app_df["kpi_m2_mean"], marker="s", color="#059669", linewidth=2, label="Chờ khám KPI M2 (phút)")
    axes[0].set_title("Độ nhạy theo tỉ lệ dùng App (TB-01 & TB-03)")
    axes[0].set_xlabel("Tỉ lệ dùng App (%)")
    axes[0].set_ylabel("Thời gian (phút)")
    axes[0].set_ylim(40, 210)
    axes[0].grid(True, linestyle="--", alpha=0.5)
    axes[0].legend()

    prio_df = df_sens[df_sens["nhom"] == "TB05_Priority"]
    xp = np.arange(len(prio_df))
    b1 = axes[1].bar(xp - 0.18, prio_df["wait_kham1"], 0.35, label="Chờ Khám lần 1 (phút)", color="#f59e0b")
    b2 = axes[1].bar(xp + 0.18, prio_df["wait_kham2"], 0.35, label="Chờ Khám lần 2 - đọc KQ (phút)", color="#2563eb")
    axes[1].set_xticks(xp)
    axes[1].set_xticklabels(["Tắt TB-05", "Bật TB-05"])
    axes[1].set_ylabel("Thời gian chờ (phút)")
    axes[1].set_ylim(0, 72)
    axes[1].set_title("Đánh đổi TB-05 (Ưu tiên đọc KQ)")
    axes[1].grid(axis="y", linestyle="--", alpha=0.5)
    axes[1].legend(loc="upper right")
    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            axes[1].annotate(f"{h:.1f}", xy=(bar.get_x() + bar.get_width() / 2, h),
                             xytext=(0, 3), textcoords="offset points", ha="center", fontsize=9)

    cap_order = [
        ("As-Is (6 BS)", "As-Is (6 BS)"),
        ("To-Be (6 BS)", "To-Be (6 BS)"),
        ("As-Is (+1 BS, ngày thường)", "As-Is (7 BS)"),
        ("To-Be (+1 BS, ngày thường)", "To-Be (7 BS)"),
    ]
    cap_rows = []
    for full_name, short_lbl in cap_order:
        row = df_sens[df_sens["ten_kich_ban"] == full_name].iloc[0]
        cap_rows.append((short_lbl, float(row["cycle_time_mean"]), float(row["kpi_m2_mean"])))

    xc = np.arange(len(cap_rows))
    bc1 = axes[2].bar(xc - 0.18, [r[1] for r in cap_rows], 0.35, label="Chu kỳ TB (phút)", color="#0284c7")
    bc2 = axes[2].bar(xc + 0.18, [r[2] for r in cap_rows], 0.35, label="Chờ khám KPI M2 (phút)", color="#16a34a")
    axes[2].set_xticks(xc)
    axes[2].set_xticklabels([r[0] for r in cap_rows])
    axes[2].set_ylabel("Thời gian (phút)")
    axes[2].set_ylim(0, 245)
    axes[2].set_title("So sánh cùng số Bác sĩ (6 BS vs 7 BS)")
    axes[2].grid(axis="y", linestyle="--", alpha=0.5)
    axes[2].legend(loc="upper right")
    for bars in (bc1, bc2):
        for bar in bars:
            h = bar.get_height()
            axes[2].annotate(f"{h:.1f}", xy=(bar.get_x() + bar.get_width() / 2, h),
                             xytext=(0, 3), textcoords="offset points", ha="center", fontsize=9)

    plt.tight_layout()
    fig.savefig(FIG_DIR / "t49-phan-tich-do-nhay.png", dpi=160)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="T49 – Mô phỏng SimPy C1 As-Is vs To-Be")
    parser.add_argument("--replications", type=int, default=DEFAULT_REPLICATIONS)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    FIG_DIR.mkdir(parents=True, exist_ok=True)

    cfg_asis = SimConfig(name="As-Is", is_to_be=False, replications=args.replications, seed=args.seed)
    cfg_tobe = SimConfig(name="To-Be", is_to_be=True, replications=args.replications, seed=args.seed)

    df_asis, util_asis = run_scenario(cfg_asis)
    df_tobe, util_tobe = run_scenario(cfg_tobe)

    sum_asis = summarize_kpis(df_asis, util_asis)
    sum_tobe = summarize_kpis(df_tobe, util_tobe)

    rows_summary = []
    for k in sum_asis:
        va = sum_asis[k]
        vt = sum_tobe[k]
        diff = vt - va
        pct = (diff / va * 100.0) if va != 0 else 0.0
        rows_summary.append({
            "chi_so": k,
            "as_is": round(va, 2),
            "to_be": round(vt, 2),
            "chenh_lech": round(diff, 2),
            "thay_doi_pct": round(pct, 1),
        })
    df_summary = pd.DataFrame(rows_summary)
    df_summary.to_csv(OUT_DIR / "t49-tong-hop-as-is-vs-to-be.csv", index=False)

    # Phân nhóm theo Cận lâm sàng & Chi trả (giống Bảng 5 T44)
    df_both = pd.concat([df_asis, df_tobe], ignore_index=True)
    grp_rows = []
    for col, label in [("cls_group", "Cận lâm sàng"), ("pay_group", "Chi trả")]:
        for val in df_both[col].unique():
            for sc in ["As-Is", "To-Be"]:
                sub = df_both[(df_both[col] == val) & (df_both["scenario"] == sc)]
                grp_rows.append({
                    "thuoc_tinh": label,
                    "nhom": val,
                    "kich_ban": sc,
                    "so_luot": len(sub),
                    "chu_ky_tb": round(sub["cycle_time"].mean(), 1),
                    "chu_ky_p90": round(sub["cycle_time"].quantile(0.9), 1),
                    "cho_kham_m2_tb": round(sub["kpi_m2_cho_kham"].mean(), 1),
                    "hieu_suat_va_pct": round(sub["flow_efficiency"].mean(), 1),
                })
    pd.DataFrame(grp_rows).to_csv(OUT_DIR / "t49-theo-nhom.csv", index=False)

    # Sử dụng nguồn lực
    roles = ["Lễ tân", "Điều dưỡng", "Bác sĩ", "KTV XN", "KTV CĐHA", "Thu ngân", "Dược sĩ"]
    util_table = pd.DataFrame([
        {
            "vai_tro": r,
            "as_is_pct": round(util_asis[r].mean(), 1),
            "to_be_pct": round(util_tobe[r].mean(), 1),
            "chenh_lech_pct": round(util_tobe[r].mean() - util_asis[r].mean(), 1),
        }
        for r in roles
    ])
    util_table.to_csv(OUT_DIR / "t49-su-dung-tai-nguyen.csv", index=False)

    # Bảng tách tác động từng cờ TB-05, TB-07, TB-08 (Ablation)
    ablation_configs = [
        ("To-Be (Đầy đủ TB-01..TB-08)", SimConfig(name="To-Be Full", is_to_be=True, replications=args.replications, seed=args.seed)),
        ("To-Be (Tắt TB-05)", SimConfig(name="To-Be No TB05", is_to_be=True, enable_tb05_priority=False, replications=args.replications, seed=args.seed)),
        ("To-Be (Tắt TB-07)", SimConfig(name="To-Be No TB07", is_to_be=True, enable_tb07_auto_claim=False, replications=args.replications, seed=args.seed)),
        ("To-Be (Tắt TB-08)", SimConfig(name="To-Be No TB08", is_to_be=True, enable_tb08_parallel_drug=False, replications=args.replications, seed=args.seed)),
    ]
    ab_rows = []
    for label, c_ab in ablation_configs:
        dab, _ = run_scenario(c_ab)
        ab_rows.append({
            "kich_ban": label,
            "chu_ky_tb": round(dab["cycle_time"].mean(), 2),
            "chu_ky_co_cls_tb": round(dab[dab["cls_group"] != "Không"]["cycle_time"].mean(), 2),
            "chu_ky_bhtn_tb": round(dab[dab["pay_group"] == "Bảo hiểm tư nhân"]["cycle_time"].mean(), 2),
            "cho_kham_m2_tb": round(dab["kpi_m2_cho_kham"].mean(), 2),
            "cho_kham1_tb": round(dab["wait_kham1"].mean(), 2),
            "cho_kham2_tb": round(dab[dab["cls_group"] != "Không"]["wait_kham2"].mean(), 2),
            "cho_bao_lanh_bhtn_tb": round(dab[dab["pay_group"] == "Bảo hiểm tư nhân"]["wait_guarantee"].mean(), 2),
            "cho_thuoc_tb": round(dab[dab["has_drug"]]["wait_pharmacy"].mean(), 2),
        })
    df_ablation = pd.DataFrame(ab_rows)
    df_ablation.to_csv(OUT_DIR / "t49-tach-tac-dong-tb.csv", index=False)

    # Phân tích độ nhạy (App adoption, TB-05 Priority, và As-Is vs To-Be ở cùng 6 BS vs 7 BS cả ngày thường & Thứ 7)
    sens_rows = []
    for rate in [0.30, 0.50, 0.70]:
        c_s = SimConfig(name=f"App {int(rate*100)}%", is_to_be=True, app_checkin_rate=rate, app_pay_rate=rate,
                        replications=args.replications, seed=args.seed)
        ds, us = run_scenario(c_s)
        sens_rows.append({
            "nhom": "App_Adoption",
            "ten_kich_ban": c_s.name,
            "tham_so": int(rate * 100),
            "cycle_time_mean": round(ds["cycle_time"].mean(), 2),
            "kpi_m2_mean": round(ds["kpi_m2_cho_kham"].mean(), 2),
            "wait_kham1": round(ds["wait_kham1"].mean(), 2),
            "wait_kham2": round(ds[ds["cls_group"] != "Không"]["wait_kham2"].mean(), 2),
            "cashier_util_pct": round(us["Thu ngân"].mean(), 1),
            "completed_480_pct": round(ds["completed_in_shift"].mean() * 100.0, 1),
        })

    for label, prio_flag in [("To-Be (Không ưu tiên K2)", False), ("To-Be (Có ưu tiên TB-05)", True)]:
        c_p = SimConfig(name=label, is_to_be=True, enable_tb05_priority=prio_flag,
                        replications=args.replications, seed=args.seed)
        dp, up = run_scenario(c_p)
        sens_rows.append({
            "nhom": "TB05_Priority",
            "ten_kich_ban": label,
            "tham_so": 1 if prio_flag else 0,
            "cycle_time_mean": round(dp["cycle_time"].mean(), 2),
            "kpi_m2_mean": round(dp["kpi_m2_cho_kham"].mean(), 2),
            "wait_kham1": round(dp["wait_kham1"].mean(), 2),
            "wait_kham2": round(dp[dp["cls_group"] != "Không"]["wait_kham2"].mean(), 2),
            "cashier_util_pct": round(up["Thu ngân"].mean(), 1),
            "completed_480_pct": round(dp["completed_in_shift"].mean() * 100.0, 1),
        })

    for label, is_tb, pf_val, cap_doc in [
        ("As-Is (6 BS)", False, 1.0, 6),
        ("To-Be (6 BS)", True, 1.0, 6),
        ("As-Is (+1 BS, ngày thường)", False, 1.0, 7),
        ("To-Be (+1 BS, ngày thường)", True, 1.0, 7),
        ("As-Is Thứ 7 (6 BS, ×1.5)", False, 1.5, 6),
        ("To-Be Thứ 7 (6 BS, ×1.5)", True, 1.5, 6),
        ("As-Is Thứ 7 (+1 BS, ×1.5)", False, 1.5, 7),
        ("To-Be Thứ 7 (+1 BS, ×1.5)", True, 1.5, 7),
    ]:
        c_pk = SimConfig(name=label, is_to_be=is_tb, peak_factor=pf_val, cap_doctor=cap_doc,
                         replications=args.replications, seed=args.seed)
        dpk, upk = run_scenario(c_pk)
        sens_rows.append({
            "nhom": "Peak_and_Capacity",
            "ten_kich_ban": label,
            "tham_so": cap_doc,
            "cycle_time_mean": round(dpk["cycle_time"].mean(), 2),
            "kpi_m2_mean": round(dpk["kpi_m2_cho_kham"].mean(), 2),
            "wait_kham1": round(dpk["wait_kham1"].mean(), 2),
            "wait_kham2": round(dpk[dpk["cls_group"] != "Không"]["wait_kham2"].mean(), 2),
            "cashier_util_pct": round(upk["Thu ngân"].mean(), 1),
            "completed_480_pct": round(dpk["completed_in_shift"].mean() * 100.0, 1),
        })

    df_sens = pd.DataFrame(sens_rows)
    df_sens.to_csv(OUT_DIR / "t49-phan-tich-do-nhay.csv", index=False)

    sample_df = pd.concat([
        df_asis[df_asis["replication"] == 1],
        df_tobe[df_tobe["replication"] == 1],
    ], ignore_index=True)
    sample_df.to_csv(OUT_DIR / "t49-chi-tiet-luot-mau.csv", index=False)

    make_charts(df_asis, df_tobe, util_asis, util_tobe, df_sens)

    print("=== T49 SIMPY SIMULATION SUMMARY ===")
    print(df_summary.to_string(index=False))
    print("\n=== RESOURCE UTILIZATION (%) ===")
    print(util_table.to_string(index=False))
    print("\n=== ABLATION ANALYSIS (TACH TAC DONG TB-05, TB-07, TB-08) ===")
    print(df_ablation.to_string(index=False))
    print("\n=== SENSITIVITY ANALYSIS ===")
    print(df_sens.to_string(index=False))


if __name__ == "__main__":
    main()
