#!/usr/bin/env python3
"""T44 – Định lượng thời gian và chất lượng C1 bằng PM4Py trên data/event_log.csv.

LƯU Ý: event_log.csv hiện là DỮ LIỆU MÔ PHỎNG (xem data/README.md). Mọi con số in ra chỉ minh họa phương pháp.

Chạy (từ thư mục gốc repo):
    pip install -r requirements.txt        # pm4py, pandas, matplotlib; cần Graphviz để vẽ DFG
    python analysis/t44_dinh_luong.py

Kết quả:
    analysis/output/t44-*.csv              bảng số
    analysis/figures/t44-*.png             hình
Phân loại VA/BVA/NVA của từng hoạt động lấy theo analysis/T42-va-bva-nva-C1-C3.md (bảng PHAN_LOAI dưới đây).
"""

import shutil
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
import pm4py  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / "data" / "event_log.csv"
OUT = ROOT / "analysis" / "output"
FIG = ROOT / "analysis" / "figures"

# Phân loại theo T42 (Dumas và cộng sự, 2018, chương 6): VA tạo giá trị cho người bệnh,
# BVA cần cho bệnh viện (thu tiền, định danh, pháp lý), NVA là chờ đợi, di chuyển.
PHAN_LOAI = {
    "Đo sinh hiệu": "VA",
    "Khám lần 1": "VA",
    "Xét nghiệm - lấy mẫu": "VA",
    "Chẩn đoán hình ảnh": "VA",
    "Thăm dò chức năng": "VA",
    "Khám lần 2 - đọc kết quả": "VA",
    "Lĩnh thuốc": "VA",  # gồm cả chờ ở nhà thuốc (không tách được trong log) -> VA bị ước lượng cao
    "Tiếp đón - mở hồ sơ": "BVA",
    "Thanh toán": "BVA",
    "Chờ đo sinh hiệu": "NVA",
    "Chờ khám": "NVA",
    "Chờ thanh toán": "NVA",
    "Chờ bảo lãnh": "NVA",
    "Chờ cận lâm sàng": "NVA",
    "Chờ kết quả": "NVA",
    "Di chuyển": "NVA",
}
UU_TIEN = {"VA": 3, "BVA": 2, "NVA": 1}  # phút chồng nhau tính cho loại ưu tiên cao hơn
NGUONG_CHO_KHAM = 30  # phút, ngưỡng nhóm chọn để đếm lượt chờ khám lâu (giả định)
NGUONG_CHU_KY = 180  # phút


def doc_log():
    df = pd.read_csv(LOG)
    df["start_time"] = pd.to_datetime(df["start_time"], format="%Y-%m-%d %H:%M")
    df["end_time"] = pd.to_datetime(df["end_time"], format="%Y-%m-%d %H:%M")
    df["note"] = df["note"].fillna("")
    df["resource"] = df["resource"].fillna("")
    df["phut"] = (df["end_time"] - df["start_time"]).dt.total_seconds() / 60
    df["loai"] = df["activity"].map(PHAN_LOAI).fillna("NVA")
    ngoai = df["note"].str.contains("ngoài Vinmec")
    return df[~ngoai].copy(), df[ngoai].copy()


def thuoc_tinh_luot(g):
    note = " ".join(g["note"])
    acts = set(g["activity"])
    co_xn = "Xét nghiệm - lấy mẫu" in acts
    co_ha = "Chẩn đoán hình ảnh" in acts
    return pd.Series({
        "den": "đến muộn" if "đến muộn" in note else ("có lịch hẹn" if "có lịch hẹn" in note else "đến trực tiếp"),
        "chi_tra": "bảo hiểm tư nhân" if "bảo hiểm tư nhân" in note else "tự chi trả",
        "cls": "cả hai" if co_xn and co_ha else ("xét nghiệm" if co_xn else ("CĐHA" if co_ha else "không")),
        "thuoc": "có" if "Lĩnh thuốc" in acts else "không",
        "ngay": g["start_time"].min().strftime("%a %d/%m"),
    })


def phan_bo_thoi_gian(g):
    """Gán từng phút của lượt khám cho VA/BVA/NVA; phút không có dòng nào = khoảng trống (đi lại ≤ 3 phút)."""
    bat_dau, ket_thuc = g["start_time"].min(), g["end_time"].max()
    n = int((ket_thuc - bat_dau).total_seconds() // 60)
    nhan = ["Trống"] * n
    for _, r in g.iterrows():
        a = int((r["start_time"] - bat_dau).total_seconds() // 60)
        b = int((r["end_time"] - bat_dau).total_seconds() // 60)
        for i in range(a, b):
            cu = nhan[i]
            if cu == "Trống" or UU_TIEN[r["loai"]] > UU_TIEN[cu]:
                nhan[i] = r["loai"]
    s = pd.Series(nhan).value_counts()
    return pd.Series({
        "chu_ky": n,
        "VA": s.get("VA", 0),
        "BVA": s.get("BVA", 0),
        "NVA": s.get("NVA", 0),
        "Trong": s.get("Trống", 0),
    })


def kpi_luot(g):
    g = g.sort_values("start_time")
    tiep_don = g[g["activity"] == "Tiếp đón - mở hồ sơ"]["end_time"].min()
    kham1 = g[g["activity"] == "Khám lần 1"]["start_time"].min()
    cho = g[g["activity"].str.startswith("Chờ")]
    return pd.Series({
        "cho_kham_M2": (kham1 - tiep_don).total_seconds() / 60,  # định nghĩa KPI M2
        "tong_cho": cho["phut"].sum(),
        "so_lan_thanh_toan": int((g["activity"] == "Thanh toán").sum()),
        "so_buoc": len(g),
    })


def thong_ke(s):
    return pd.Series({"n": len(s), "tb": s.mean(), "trung_vi": s.median(),
                      "p90": s.quantile(0.9), "min": s.min(), "max": s.max()}).round(1)


def ve_dfg(log_pm, ten):
    if shutil.which("dot") is None:
        print("  (bỏ qua vẽ DFG: chưa cài Graphviz)")
        return
    dfg, sa, ea = pm4py.discover_dfg(log_pm)
    pm4py.save_vis_dfg(dfg, sa, ea, str(FIG / f"{ten}-tan-suat.png"))
    # Không vẽ DFG thời gian: log ghi "Chờ ..." thành hoạt động riêng nên thời gian trên cạnh gần như bằng 0;
    # thời gian chờ đọc ở bảng theo hoạt động.


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    FIG.mkdir(parents=True, exist_ok=True)
    df, ngoai = doc_log()
    print(f"Event log MÔ PHỎNG: {df['case_id'].nunique()} lượt Vinmec, {len(df)} dòng "
          f"(loại {ngoai['case_id'].nunique()} lượt ngoài Vinmec)")

    # PM4Py: định dạng log, biến thể, DFG
    log_pm = pm4py.format_dataframe(df.assign(start_timestamp=df["start_time"]), case_id="case_id",
                                    activity_key="activity", timestamp_key="end_time",
                                    start_timestamp_key="start_timestamp")
    variants = pm4py.get_variants(log_pm)
    bien_the = (pd.DataFrame([{"bien_the": " → ".join(k), "so_luot": (v if isinstance(v, int) else len(v))}
                              for k, v in variants.items()])
                .sort_values("so_luot", ascending=False))
    bien_the.to_csv(OUT / "t44-bien-the.csv", index=False)
    print(f"Số biến thể (variant): {len(bien_the)}")
    ve_dfg(log_pm, "t44-dfg")

    # Thời gian chu kỳ tính tay (start đầu tiên → end cuối cùng). Không dùng pm4py.get_all_case_durations vì bản
    # 2.7.x lỗi KeyError khi log có cột start_timestamp, và hàm đó trả danh sách đã sắp xếp (mất mã lượt).

    # Theo hoạt động
    hd = df.groupby("activity")["phut"].apply(thong_ke).unstack()
    hd["loai"] = hd.index.map(PHAN_LOAI)
    hd["tong_phut"] = df.groupby("activity")["phut"].sum()
    hd = hd.sort_values("tong_phut", ascending=False)
    hd.to_csv(OUT / "t44-theo-hoat-dong.csv")

    # Theo lượt
    luot = df.groupby("case_id").apply(thuoc_tinh_luot, include_groups=False)
    luot = luot.join(df.groupby("case_id").apply(phan_bo_thoi_gian, include_groups=False))
    luot = luot.join(df.groupby("case_id").apply(kpi_luot, include_groups=False))
    luot["hieu_suat_dong"] = (luot["VA"] / luot["chu_ky"]).round(3)
    luot["ty_le_cho"] = ((luot["NVA"] + luot["Trong"]) / luot["chu_ky"]).round(3)
    luot.to_csv(OUT / "t44-theo-luot.csv")

    # Tổng hợp
    tong = pd.DataFrame({
        "Thời gian chu kỳ (phút)": thong_ke(luot["chu_ky"]),
        "Chờ khám theo KPI M2 (phút)": thong_ke(luot["cho_kham_M2"]),
        "Hiệu suất dòng chảy (%)": thong_ke(luot["hieu_suat_dong"] * 100),
        "Tỉ lệ thời gian chờ (%)": thong_ke(luot["ty_le_cho"] * 100),
        "Số lần thanh toán": thong_ke(luot["so_lan_thanh_toan"]),
    }).T
    tong.to_csv(OUT / "t44-tong-hop.csv")

    phan_bo = luot[["VA", "BVA", "NVA", "Trong"]].sum()
    phan_bo_pct = (phan_bo / phan_bo.sum() * 100).round(1)
    pd.DataFrame({"phut": phan_bo, "phan_tram": phan_bo_pct}).to_csv(OUT / "t44-phan-bo-va.csv")

    nhom = []
    for cot in ["den", "chi_tra", "cls", "thuoc"]:
        g = luot.groupby(cot).agg(so_luot=("chu_ky", "size"), chu_ky_tb=("chu_ky", "mean"),
                                  chu_ky_max=("chu_ky", "max"), cho_kham_tb=("cho_kham_M2", "mean"),
                                  hieu_suat_dong_tb=("hieu_suat_dong", "mean")).round(2)
        g.insert(0, "thuoc_tinh", cot)
        nhom.append(g)
    nhom = pd.concat(nhom)
    nhom.to_csv(OUT / "t44-theo-nhom.csv")

    chat_luong = pd.Series({
        f"Lượt chờ khám (KPI M2) > {NGUONG_CHO_KHAM} phút": f"{(luot['cho_kham_M2'] > NGUONG_CHO_KHAM).sum()}/{len(luot)}",
        f"Lượt có thời gian chu kỳ > {NGUONG_CHU_KY} phút": f"{(luot['chu_ky'] > NGUONG_CHU_KY).sum()}/{len(luot)}",
        "Lượt phải thanh toán ≥ 3 lần": f"{(luot['so_lan_thanh_toan'] >= 3).sum()}/{len(luot)}",
        "Lượt có chỉ định bổ sung / khám lại (làm lại)": "0 (log chưa ghi hoạt động này)",
        "Lượt đến muộn so với giờ hẹn": f"{(luot['den'] == 'đến muộn').sum()}/{len(luot)}",
    })
    chat_luong.to_csv(OUT / "t44-chat-luong.csv", header=["gia_tri"])

    # Hình
    fig, ax = plt.subplots(figsize=(8, 4.5))
    top = hd.head(10)[::-1]
    mau = {"VA": "#2a7f62", "BVA": "#d9a441", "NVA": "#c0504d"}
    ax.barh(top.index, top["tong_phut"], color=[mau[x] for x in top["loai"]])
    ax.set_xlabel("Tổng số phút trên 30 lượt (mô phỏng)")
    for lo, c in mau.items():
        ax.bar(0, 0, color=c, label=lo)
    ax.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig(FIG / "t44-tong-thoi-gian-theo-hoat-dong.png", dpi=150)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    theo_cls = luot.groupby("cls")[["VA", "BVA", "NVA", "Trong"]].mean().reindex(["không", "xét nghiệm", "CĐHA", "cả hai"])
    bottom = None
    for col, c in [("VA", mau["VA"]), ("BVA", mau["BVA"]), ("NVA", mau["NVA"]), ("Trong", "#bbbbbb")]:
        ax.bar(theo_cls.index, theo_cls[col], bottom=bottom, color=c, label="Trống (đi lại)" if col == "Trong" else col)
        bottom = theo_cls[col] if bottom is None else bottom + theo_cls[col]
    ax.set_ylim(0, bottom.max() * 1.1)
    ax.set_ylabel("Phút trung bình mỗi lượt (mô phỏng)")
    ax.set_xlabel("Loại cận lâm sàng")
    ax.legend(loc="upper left")
    fig.tight_layout()
    fig.savefig(FIG / "t44-phan-bo-thoi-gian-theo-cls.png", dpi=150)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    nhom_ct = [luot[luot["cls"] == k]["chu_ky"] for k in ["không", "xét nghiệm", "CĐHA", "cả hai"]]
    ax.boxplot(nhom_ct, tick_labels=["không", "xét nghiệm", "CĐHA", "cả hai"])
    ax.axhline(NGUONG_CHU_KY, ls="--", color="grey")
    ax.set_ylabel("Thời gian chu kỳ (phút, mô phỏng)")
    ax.set_xlabel("Loại cận lâm sàng")
    fig.tight_layout()
    fig.savefig(FIG / "t44-chu-ky-theo-cls.png", dpi=150)
    plt.close("all")

    pd.set_option("display.width", 160)
    print("\n== Tổng hợp\n", tong)
    print("\n== Phân bổ thời gian (phút, %)\n", pd.DataFrame({"phut": phan_bo, "%": phan_bo_pct}))
    print("\n== Theo hoạt động\n", hd)
    print("\n== Theo nhóm\n", nhom)
    print("\n== Chất lượng\n", chat_luong)
    print("\n== 5 biến thể nhiều nhất\n", bien_the.head(5).to_string(index=False))
    print("\n== Lượt ngoài Vinmec (tham khảo)\n",
          ngoai.groupby("case_id").agg(bd=("start_time", "min"), kt=("end_time", "max"))
          .assign(chu_ky=lambda x: (x.kt - x.bd).dt.total_seconds() / 60)[["chu_ky"]])


if __name__ == "__main__":
    main()
