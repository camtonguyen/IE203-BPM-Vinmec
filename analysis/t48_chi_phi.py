#!/usr/bin/env python3
"""T48 – Định lượng chi phí nhân công mỗi lượt khám C1.

Chi phí một lượt = Σ (số phút nhân viên làm việc với người bệnh × đơn giá giờ của vai trò ÷ 60).
- Thời gian: data/event_log.csv (DỮ LIỆU MÔ PHỎNG, xem data/README.md), chỉ các dòng có cột resource; dòng "Chờ ..."
  không có nhân viên nên không tính. Loại 3 lượt ngoài Vinmec.
- Đơn giá: data/cost_rates.csv (loai = nhan_cong), lương theo tin tuyển dụng ÷ 208 giờ/tháng, chưa gồm bảo hiểm,
  thưởng, chi phí gián tiếp.
- Giả định thêm (⚠): mỗi lượt bảo hiểm tư nhân tốn GIA_DINH_BAO_LANH_PHUT phút của Nhân viên bảo lãnh viện phí
  (log chỉ ghi người bệnh chờ, không ghi thời gian nhân viên làm hồ sơ).

Chạy (từ thư mục gốc repo):  python analysis/t48_chi_phi.py
Kết quả:  analysis/cost.xlsx (có công thức, đổi đơn giá ở sheet Don_gia là chi phí tự tính lại),
          analysis/output/t48-*.csv
"""

from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "analysis" / "output"
XLSX = ROOT / "analysis" / "cost.xlsx"

GIA_DINH_BAO_LANH_PHUT = 10  # ⚠ giả định của nhóm, chưa có nguồn
HE_SO_GIAN_TIEP = 1.0  # 1.0 = chỉ lương; đổi trong sheet Don_gia để thử độ nhạy
BAO_LANH = "Nhân viên bảo lãnh viện phí"


def doc_du_lieu():
    log = pd.read_csv(ROOT / "data" / "event_log.csv")
    log["note"] = log["note"].fillna("")
    log = log[~log["note"].str.contains("ngoài Vinmec")].copy()
    for c in ("start_time", "end_time"):
        log[c] = pd.to_datetime(log[c], format="%Y-%m-%d %H:%M")
    log["phut"] = (log["end_time"] - log["start_time"]).dt.total_seconds() / 60
    rates = pd.read_csv(ROOT / "data" / "cost_rates.csv")
    gia_dv = rates[rates["loai"] == "dich_vu"].copy()
    rates = rates[rates["loai"] == "nhan_cong"].set_index("ten")["gia_tri_vnd"]
    return log, rates, gia_dv


def thuoc_tinh(g):
    note = " ".join(g["note"])
    acts = set(g["activity"])
    xn, ha = "Xét nghiệm - lấy mẫu" in acts, "Chẩn đoán hình ảnh" in acts
    return pd.Series({
        "den": "có lịch hẹn" if ("có lịch hẹn" in note or "đến muộn" in note) else "đến trực tiếp",
        "chi_tra": "bảo hiểm tư nhân" if "bảo hiểm tư nhân" in note else "tự chi trả",
        "cls": "cả hai" if xn and ha else ("xét nghiệm" if xn else ("CĐHA" if ha else "không")),
        "thuoc": "có" if "Lĩnh thuốc" in acts else "không",
    })


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    log, rates, gia_dv = doc_du_lieu()
    roles = [r for r in rates.index if r != BAO_LANH] + [BAO_LANH]

    lam = log[log["resource"].notna() & (log["resource"] != "")]
    thieu = set(lam["resource"]) - set(rates.index)
    assert not thieu, f"Vai trò chưa có đơn giá: {thieu}"

    phut = lam.pivot_table(index="case_id", columns="resource", values="phut", aggfunc="sum", fill_value=0)
    luot = log.groupby("case_id").apply(thuoc_tinh, include_groups=False)
    phut = phut.reindex(index=luot.index, columns=roles, fill_value=0)
    phut[BAO_LANH] = (luot["chi_tra"] == "bảo hiểm tư nhân") * GIA_DINH_BAO_LANH_PHUT

    chi_phi = phut * rates[roles] / 60 * HE_SO_GIAN_TIEP
    luot["phut_nhan_vien"] = phut.sum(axis=1)
    luot["chi_phi_vnd"] = chi_phi.sum(axis=1).round(0)
    luot["chi_phi_khong_bao_lanh"] = chi_phi.drop(columns=BAO_LANH).sum(axis=1).round(0)

    # Theo vai trò
    vt = pd.DataFrame({
        "don_gia_vnd_gio": rates[roles],
        "tong_phut": phut.sum(),
        "tong_chi_phi_vnd": chi_phi.sum().round(0),
    })
    vt["ty_trong"] = (vt["tong_chi_phi_vnd"] / vt["tong_chi_phi_vnd"].sum()).round(3)
    vt["chi_phi_tb_moi_luot"] = (vt["tong_chi_phi_vnd"] / len(luot)).round(0)

    # Theo hoạt động
    lam = lam.assign(chi_phi=lam["phut"] * lam["resource"].map(rates) / 60)
    hd = lam.groupby(["activity", "resource"]).agg(so_lan=("phut", "size"), tong_phut=("phut", "sum"),
                                                   tong_chi_phi_vnd=("chi_phi", "sum")).round(0)
    hd["chi_phi_tb_moi_lan"] = (hd["tong_chi_phi_vnd"] / hd["so_lan"]).round(0)
    hd = hd.sort_values("tong_chi_phi_vnd", ascending=False)

    # Theo nhóm
    nhom = []
    for cot in ["den", "chi_tra", "cls", "thuoc"]:
        g = luot.groupby(cot).agg(so_luot=("chi_phi_vnd", "size"), chi_phi_tb=("chi_phi_vnd", "mean"),
                                  chi_phi_min=("chi_phi_vnd", "min"), chi_phi_max=("chi_phi_vnd", "max"),
                                  phut_nhan_vien_tb=("phut_nhan_vien", "mean")).round(0)
        g.insert(0, "thuoc_tinh", cot)
        nhom.append(g)
    nhom = pd.concat(nhom)

    tong = pd.Series({
        "so_luot": len(luot),
        "chi_phi_tb_vnd": round(luot["chi_phi_vnd"].mean()),
        "chi_phi_trung_vi_vnd": round(luot["chi_phi_vnd"].median()),
        "chi_phi_min_vnd": luot["chi_phi_vnd"].min(),
        "chi_phi_max_vnd": luot["chi_phi_vnd"].max(),
        "chi_phi_tb_khong_tinh_gia_dinh_bao_lanh": round(luot["chi_phi_khong_bao_lanh"].mean()),
        "phut_nhan_vien_tb": round(luot["phut_nhan_vien"].mean(), 1),
    })

    luot.join(phut.add_prefix("phut_")).to_csv(OUT / "t48-theo-luot.csv")
    vt.to_csv(OUT / "t48-theo-vai-tro.csv")
    hd.to_csv(OUT / "t48-theo-hoat-dong.csv")
    nhom.to_csv(OUT / "t48-theo-nhom.csv")
    tong.to_csv(OUT / "t48-tong-hop.csv", header=["gia_tri"])

    ghi_excel(luot, phut, roles, rates, gia_dv)

    pd.set_option("display.width", 160)
    print("Event log MÔ PHỎNG –", len(luot), "lượt")
    print("\n== Tổng hợp\n", tong)
    print("\n== Theo vai trò\n", vt)
    print("\n== Theo hoạt động\n", hd)
    print("\n== Theo nhóm\n", nhom)


def ghi_excel(luot, phut, roles, rates, gia_dv):
    wb = Workbook()
    dam = Font(bold=True)
    vang = PatternFill("solid", fgColor="FFF2CC")

    ws = wb.active
    ws.title = "Huong_dan"
    for i, dong in enumerate([
        "T48 – Chi phí nhân công mỗi lượt khám C1 (Nguyễn Quang Hòa, 26410042)",
        "DỮ LIỆU MÔ PHỎNG: thời gian lấy từ data/event_log.csv (không phải số đo tại Vinmec). Chỉ minh họa phương pháp.",
        "Chi phí lượt = Σ phút nhân viên × đơn giá giờ ÷ 60 × hệ số gián tiếp.",
        "Ô nền vàng ở sheet Don_gia sửa được (đơn giá, hệ số gián tiếp, phút bảo lãnh); sheet Theo_luot và Tong_hop tự tính lại.",
        "Đơn giá: data/cost_rates.csv (tin tuyển dụng, truy cập 04/12/2026; lương ÷ 208 giờ/tháng; chưa gồm BHXH, thưởng, chi phí gián tiếp).",
        f"⚠ Giả định: mỗi lượt bảo hiểm tư nhân tốn {GIA_DINH_BAO_LANH_PHUT} phút nhân viên bảo lãnh (log không ghi).",
        "⚠ 'Lĩnh thuốc' trong log gồm cả thời gian chờ ở nhà thuốc nên chi phí dược sĩ bị ước lượng cao.",
        "Script tạo file: analysis/t48_chi_phi.py. Diễn giải: analysis/T48-chi-phi.md.",
    ], start=1):
        ws.cell(row=i, column=1, value=dong).font = dam if i == 1 else Font()
    ws.column_dimensions["A"].width = 120

    # Đơn giá
    dg = wb.create_sheet("Don_gia")
    dg.append(["Vai trò", "Đơn giá (VND/giờ)", "Lương tháng min", "Lương tháng max", "Nguồn", "Ngày truy cập"])
    src = pd.read_csv(ROOT / "data" / "cost_rates.csv").set_index("ten")
    for r in roles:
        s = src.loc[r]
        dg.append([r, int(rates[r]), s["luong_thang_min"], s["luong_thang_max"], s["source_url"], s["accessed_date"]])
        dg.cell(row=dg.max_row, column=2).fill = vang
    n_roles = len(roles)
    dg.append([])
    dg.append(["Hệ số chi phí gián tiếp", HE_SO_GIAN_TIEP])
    he_so = f"Don_gia!$B${dg.max_row}"
    dg.cell(row=dg.max_row, column=2).fill = vang
    dg.append(["Phút nhân viên bảo lãnh / lượt BHTN (⚠ giả định)", GIA_DINH_BAO_LANH_PHUT])
    phut_bl = f"Don_gia!$B${dg.max_row}"
    dg.cell(row=dg.max_row, column=2).fill = vang
    dg.append([])
    dg.append(["Giá dịch vụ người bệnh trả (tham khảo, không phải chi phí bệnh viện)"])
    dg.cell(row=dg.max_row, column=1).font = dam
    for _, s in gia_dv.iterrows():
        dg.append([s["ten"], int(s["gia_tri_vnd"]), None, None, s["source_url"], s["accessed_date"]])
    dg.column_dimensions["A"].width = 52
    dg.column_dimensions["B"].width = 18
    dg.column_dimensions["E"].width = 60

    # Theo lượt (công thức)
    tl = wb.create_sheet("Theo_luot")
    hdr = ["Lượt", "Cách đến", "Chi trả", "Cận lâm sàng", "Đơn thuốc"] + [f"Phút – {r}" for r in roles] + ["Phút nhân viên", "Chi phí (VND)"]
    tl.append(hdr)
    c0 = 6  # cột phút đầu tiên
    for cid in luot.index:
        row = [cid, luot.at[cid, "den"], luot.at[cid, "chi_tra"], luot.at[cid, "cls"], luot.at[cid, "thuoc"]]
        row += [float(phut.at[cid, r]) for r in roles[:-1]]
        tl.append(row)
        i = tl.max_row
        # phút bảo lãnh lấy theo ô giả định
        tl.cell(row=i, column=c0 + n_roles - 1, value=f'=IF(C{i}="bảo hiểm tư nhân",{phut_bl},0)')
        a, b = get_column_letter(c0), get_column_letter(c0 + n_roles - 1)
        tl.cell(row=i, column=c0 + n_roles, value=f"=SUM({a}{i}:{b}{i})")
        tong = "+".join(f"{get_column_letter(c0 + k)}{i}*Don_gia!$B${k + 2}" for k in range(n_roles))
        tl.cell(row=i, column=c0 + n_roles + 1, value=f"=ROUND(({tong})/60*{he_so},0)")
    last = tl.max_row
    cp = get_column_letter(c0 + n_roles + 1)
    for c in range(1, len(hdr) + 1):
        tl.cell(row=1, column=c).font = dam
    tl.column_dimensions["A"].width = 8

    # Tổng hợp (công thức)
    th = wb.create_sheet("Tong_hop")
    rng = f"Theo_luot!{cp}2:{cp}{last}"
    th.append(["Chỉ số (dữ liệu mô phỏng)", "Giá trị (VND)"])
    th.append(["Số lượt", f"=COUNT({rng})"])
    th.append(["Chi phí nhân công trung bình / lượt", f"=ROUND(AVERAGE({rng}),0)"])
    th.append(["Trung vị", f"=ROUND(MEDIAN({rng}),0)"])
    th.append(["Thấp nhất", f"=MIN({rng})"])
    th.append(["Cao nhất", f"=MAX({rng})"])
    th.append([])
    th.append(["Trung bình theo nhóm", "Giá trị (VND)"])
    for col, ten, vals in [("B", "Cách đến", ["có lịch hẹn", "đến trực tiếp"]),
                           ("C", "Chi trả", ["tự chi trả", "bảo hiểm tư nhân"]),
                           ("D", "Cận lâm sàng", ["không", "xét nghiệm", "CĐHA", "cả hai"]),
                           ("E", "Đơn thuốc", ["có", "không"])]:
        for v in vals:
            th.append([f"{ten}: {v}", f'=ROUND(AVERAGEIF(Theo_luot!{col}2:{col}{last},"{v}",{rng}),0)'])
    th.append([])
    th.append(["Theo vai trò", "Tổng chi phí 30 lượt (VND)"])
    for k, r in enumerate(roles):
        col = get_column_letter(c0 + k)
        th.append([r, f"=ROUND(SUM(Theo_luot!{col}2:{col}{last})*Don_gia!$B${k + 2}/60*{he_so},0)"])
    for row in th.iter_rows():
        if row[0].value in ("Chỉ số (dữ liệu mô phỏng)", "Trung bình theo nhóm", "Theo vai trò"):
            for c in row:
                c.font = dam
    th.column_dimensions["A"].width = 42
    th.column_dimensions["B"].width = 26
    wb.move_sheet("Tong_hop", offset=-3)
    wb.save(XLSX)


if __name__ == "__main__":
    main()
