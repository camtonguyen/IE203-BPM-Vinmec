#!/usr/bin/env python3
"""Ghép report/sections/*.md thành Word, dùng report.docx làm khung (bìa, kiểu, lề, chân trang).

Chạy: python report/build_report.py [đường_dẫn_ra.docx]   (cần pandoc và python-docx)
- Bỏ ghi chú nội bộ ("Người viết", "Ghi chú chốt số liệu"), đánh lại số Bảng/Hình theo chương,
  gộp và đánh lại Tài liệu tham khảo, đổi link tương đối của repo thành chữ thường.
- Mục lục là trường Word: mở file, bấm "Cập nhật" (hoặc đồng ý hộp thoại) để có số trang.
"""
import copy, re, subprocess, sys, tempfile
from pathlib import Path
import docx
from docx.oxml.ns import qn
from docx.oxml import parse_xml

R = Path(__file__).resolve().parent
S = R / "sections"
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else R / "report.docx"
FRAME = R / "khung.docx"  # khung bìa, kiểu, lề, chân trang (bản report.docx lúc dựng khung T54)

# (file, chương, {thay tiêu đề}) theo thứ tự trong báo cáo. 04-phan-tich-quy-trinh.md là bản nháp cũ, không ghép.
PARTS = [
    ("00-tom-tat-mo-dau.md", 0, {}),
    ("01-gioi-thieu.md", 1, {"# CHƯƠNG 1. GIỚI THIỆU DOANH NGHIỆP VÀ PHẠM VI ĐỀ TÀI": "# Chương 1. GIỚI THIỆU BỆNH VIỆN VINMEC"}),
    ("02-chuong.md", 2, {}),
    ("02-1-kien-truc-quy-trinh.md", 2, {}),
    ("02-phuong-phap-thuc-hien.md", 2, {"# CHƯƠNG 2. HỆ THỐNG QUY TRÌNH NGHIỆP VỤ": ""}),
    ("03-chuong.md", 3, {}),
    ("03-1-dat-lich.md", 3, {" (C4)\n": "\n"}), ("03-2-tiep-don.md", 3, {" (C1, đoạn đầu)\n": "\n"}), ("03-3-kham-lam-sang.md", 3, {" (C1, đoạn khám và kết luận)\n": "\n"}),
    ("03-4-can-lam-sang.md", 3, {"## 3.4. Chỉ định và thực hiện cận lâm sàng (C2)": "## 3.4. Quy trình chỉ định và thực hiện cận lâm sàng"}), ("03-5-thanh-toan.md", 3, {" (C3)\n": "\n"}),
    ("03-mo-hinh-hoa-bpmn-va-phan-tich.md", 3, {"# CHƯƠNG 3. MÔ HÌNH HÓA BPMN VÀ PHÂN TÍCH QUY TRÌNH": ""}),
    ("04-chuong.md", 4, {}),
    ("04-1-diem-nghen-nguyen-nhan-goc.md", 4, {"## 4.1. Điểm nghẽn và nguyên nhân gốc": "## 4.1. Xác định điểm nghẽn và nguyên nhân gốc"}),
    ("04-2-giai-phap-cai-tien-c1.md", 4, {"## 4.2. Đề xuất giải pháp cải tiến (C1 Khám ngoại trú)": "## 4.2. Đề xuất giải pháp cải tiến"}),
    ("04-2-giai-phap-cai-tien-c3.md", 4, {"## 4.2 (tiếp). Đề xuất giải pháp cải tiến (C3 Thanh toán, bảo lãnh bảo hiểm)": "### 4.2.4. Giải pháp riêng của C3 (thanh toán, bảo lãnh bảo hiểm)"}),
    ("04-3-to-be-c1.md", 4, {"## 4.3. Mô hình hóa quy trình sau cải tiến (TO-BE) của C1": "## 4.3. Mô hình hóa quy trình sau cải tiến (TO-BE)\n\n### 4.3.1. Quy trình C1 sau cải tiến"}),
    ("04-3-to-be-c3.md", 4, {"## 4.3 (tiếp). Mô hình hóa quy trình sau cải tiến (TO-BE) của C3": "### 4.3.2. Quy trình C3 sau cải tiến"}),
    ("04-de-xuat-cai-tien.md", 4, {"# CHƯƠNG 4. ĐỀ XUẤT CẢI TIẾN QUY TRÌNH": "", "## 4.4. So sánh as-is và to-be theo mô phỏng": "## 4.4. Đánh giá hiệu quả cải tiến"}),
    ("04-5-trien-khai-thu-nghiem.md", 4, {}),
    ("05-ket-luan.md", 5, {}),
]
CHAP_HEAD = {2: "# Chương 2. HỆ THỐNG QUY TRÌNH NGHIỆP VỤ TẠI VINMEC", 3: "# Chương 3. MÔ HÌNH HÓA BPMN VÀ PHÂN TÍCH QUY TRÌNH",
             4: "# Chương 4. ĐỀ XUẤT CẢI TIẾN QUY TRÌNH"}
CAP = re.compile(r"^\**(Bảng|Hình) (\d+)\.(\d+|x)\.\s")
LABEL = re.compile(r"\b(Bảng|Hình) (\d+)\.(\d+|x)\b")
ENTRY = re.compile(r"^(?:\[(\d+)\]|(\d+)\.)\s+(.*)")


def load(name, heads):
    if name.endswith("-chuong.md"):
        return CHAP_HEAD[int(name[0:2])] + "\n"
    t = (S / name).read_text(encoding="utf8")
    for a, b in heads.items():
        assert a in t, (name, a)
        t = t.replace(a, b, 1)
    t = re.sub(r"^> (\*\*)?Người viết.*(\n>.*)*\n?", "", t, flags=re.M)           # ghi chú nội bộ đầu mục
    t = re.sub(r"^## Ghi chú chốt số liệu.*", "", t, flags=re.M | re.S)
    return t


def appendix():
    """Phụ lục A–C lấy nguyên từ bộ câu hỏi, phiếu khảo sát và mẫu biên bản; đề mục con đổi thành chữ đậm để mục lục gọn."""
    def grab(path):
        lines = []
        for l in (R.parent / path).read_text(encoding="utf8").splitlines()[1:]:
            if "Rubric" in l: continue
            m = re.match(r"^#{1,6}\s+\**(.*?)\**\s*$", l)
            lines.append(f"**{m.group(1)}**" if m else l)
        return "\n".join(lines).strip()
    return ("# PHỤ LỤC\n\n## Phụ lục A. Bộ câu hỏi phỏng vấn\n\n" + grab("interviews/questions.md") +
            "\n\n## Phụ lục B. Biểu mẫu khảo sát người bệnh\n\n" + grab("interviews/survey/questions.md") +
            "\n\n## Phụ lục C. Mẫu biên bản phỏng vấn\n\n" + grab("interviews/notes/_template.md"))


def split_refs(t):
    """Tách mục 'Tài liệu tham khảo' cuối file: trả (thân, {số cũ: nội dung})."""
    m = re.search(r"^#{2,3} Tài liệu tham khảo.*$", t, flags=re.M)
    if not m:
        return t, {}
    body, refs, cur = t[:m.start()], {}, None
    for line in t[m.end():].splitlines():
        e = ENTRY.match(line)
        if e:
            cur = int(e.group(1) or e.group(2)); refs[cur] = e.group(3).strip()
        elif cur and line.strip() and line.startswith((" ", "\t")):
            refs[cur] += " " + line.strip()
    return body, refs


def clean_links(t):                      # [chữ](đường/dẫn/tương/đối) -> chữ
    return re.sub(r"(?<!!)\[([^\]]+)\]\((?!https?://|mailto:)[^)]*\)", r"\1", t)


def main():
    counters, order, key2n, out, unresolved = {}, [], {}, [], []
    texts, locals_, owners = [], [], {}
    for name, ch, heads in PARTS:          # lượt 1: đọc, tách tham khảo, đánh số lại Bảng/Hình theo chương
        t, refs = split_refs(load(name, heads))
        refs = {n: clean_links(x) for n, x in refs.items()}
        t, local = clean_links(t), {}
        for line in t.splitlines():
            c = CAP.match(line)
            if c:
                kind = c.group(1)
                counters[(ch, kind)] = counters.get((ch, kind), 0) + 1
                old = f"{kind} {c.group(2)}.{c.group(3)}"
                assert old not in local, f"{name}: chú thích trùng nhãn {old}; đánh số riêng từng hình, bảng"
                local[old] = f"{kind} {ch}.{counters[(ch, kind)]}"
                owners.setdefault(old, set()).add(local[old])
        texts.append((name, t, refs)); locals_.append(local)
    for (name, t, refs), local in zip(texts, locals_):
        def relabel(m):                     # ưu tiên số trong file; nếu không có thì dùng nhãn duy nhất ở file khác
            k = m.group(0)
            if k in local: return local[k]
            if len(owners.get(k, ())) == 1: return next(iter(owners[k]))
            if k in owners: unresolved.append((name, k, "nhiều nơi định nghĩa"))
            return k
        t = LABEL.sub(relabel, t)
        # tài liệu tham khảo toàn cục
        remap = {}
        for n, txt in refs.items():
            if name == "01-gioi-thieu.md" and "Truy cập" not in txt:
                txt += " Truy cập lần cuối 18/11/2026."
            url = re.search(r"https?://\S+", txt)
            k = (url.group(0).rstrip(".,)") if url else re.sub(r"\W+", "", txt.lower()))
            if k not in key2n:
                order.append(txt); key2n[k] = len(order)
            remap[n] = key2n[k]
        def cite(m):
            n = int(m.group(1))
            if n in remap: return f"[{remap[n]}]"
            unresolved.append((name, n)); return m.group(0)
        t = re.sub(r"\[(\d+)\](?!\()", cite, t)
        # ảnh: đường dẫn tuyệt đối, bỏ alt (tránh pandoc tự thêm chú thích), vừa khổ giấy
        def img(m):
            p = (S / m.group(2)).resolve(); assert p.exists(), p
            w = "100%" if "bpmn" in str(p) or "architecture" in str(p) else "85%"
            return f"![]({p}){{width={w}}}"
        t = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)\s*", lambda m: img(m) + "\n", t)
        # chú thích Bảng/Hình thành đoạn kiểu riêng
        lines = []
        for line in t.splitlines():
            c = CAP.match(line)
            if c:
                style = "Table Caption" if c.group(1) == "Bảng" else "Image Caption"
                lines += ["", f'::: {{custom-style="{style}"}}', line.replace("**", "").strip(), ":::", ""]
            else:
                lines.append(line)
        out.append("\n".join(lines))
    out.append("\n# TÀI LIỆU THAM KHẢO\n\n" + "\n\n".join(f'::: {{custom-style="Reference"}}\n[{i}] {r}\n:::' for i, r in enumerate(order, 1)))
    out.append(appendix())
    md = "\n\n".join(out)
    md = re.sub(r"\n{3,}", "\n\n", md)

    tmp = Path(tempfile.mkdtemp())
    (tmp / "all.md").write_text(md, encoding="utf8")
    subprocess.run(["pandoc", str(tmp / "all.md"), "-f", "markdown+pipe_tables-auto_identifiers-smart", "-o", str(tmp / "body.docx"),
                    f"--reference-doc={FRAME}"], check=True)
    assemble(tmp / "body.docx", md)
    print("refs:", len(order), "| chưa khớp:", unresolved)


def assemble(body_path, md):
    frame, body = docx.Document(str(FRAME)), docx.Document(str(body_path))
    fb, bb = frame.element.body, body.element.body
    # 1) phần đầu của khung: bìa, lời cảm ơn, mục lục, ... đến trước "TÓM TẮT ĐỒ ÁN" (Heading 1 đầu tiên)
    front = []
    for el in fb:
        if el.tag == qn("w:p") and el.find(".//" + qn("w:pStyle")) is not None and el.find(".//" + qn("w:pStyle")).get(qn("w:val")) == "Heading1":
            break
        front.append(el)
    first = bb[0]
    heads = [(m.group(1), m.group(2)) for m in re.finditer(r"^(#{1,4}) (.+)$", md, flags=re.M)]
    caps = {"Bảng": [], "Hình": []}
    for m in re.finditer(r"^((Bảng|Hình) \d+\.\d+\..*)$", md, flags=re.M):
        caps[m.group(2)].append(m.group(1).replace("**", ""))
    for el in front:
        if el.tag == qn("w:sdt"):
            title = el.find(".//" + qn("w:alias")).get(qn("w:val")) if el.find(".//" + qn("w:alias")) is not None else ""
            el = toc_sdt(title, heads, caps)
            if el is None: continue
        if el.tag == qn("w:p") and "".join(el.itertext()).startswith("[Nhóm viết sau cùng"):
            for para in (S / "00-loi-cam-on.md").read_text(encoding="utf8").strip().split("\n\n"):
                q = copy.deepcopy(el)
                ts = q.findall(".//" + qn("w:t"))
                ts[0].text = para
                for x in ts[1:]: x.getparent().getparent().remove(x.getparent())
                first.addprevious(q)
            continue
        first.addprevious(copy.deepcopy(el))
    # 3) bảng có viền, ảnh căn giữa, kiểu chú thích dựa trên Caption
    for tbl in body.element.body.iter(qn("w:tbl")):
        pr = tbl.find(qn("w:tblPr"))
        for old in pr.findall(qn("w:tblBorders")): pr.remove(old)
        pr.append(parse_xml('<w:tblBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">' +
                            "".join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="000000"/>' for s in ("top", "left", "bottom", "right", "insideH", "insideV")) + "</w:tblBorders>"))
    for p in body.paragraphs:
        if p._p.find(".//" + qn("w:drawing")) is not None: p.alignment = 1
    cap = next(s for s in body.styles if s.name == "Caption")
    for n in ("Table Caption", "Image Caption", "Reference"):
        try: s = body.styles[n]
        except KeyError: continue
        s.base_style = cap if n != "Reference" else body.styles["Normal"]
    # 4) sectPr cuối: lấy của khung (chân trang, số trang bắt đầu từ 1), trỏ lại id quan hệ chân trang của file mới
    new = copy.deepcopy(fb.find(qn("w:sectPr")) if fb[-1].tag != qn("w:sectPr") else fb[-1])
    rid = next(r.rId for r in body.part.rels.values() if r.reltype.endswith("/footer"))
    for ref in new.findall(qn("w:footerReference")): ref.set(qn("r:id"), rid)
    old = bb.find(qn("w:sectPr")); bb.replace(old, new)
    body.save(str(OUT))


def toc_sdt(title, heads, caps):
    """Mục lục / danh mục hình / danh mục bảng. Danh mục từ viết tắt giữ nguyên (không phải mục lục)."""
    W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
    if "Mục lục" in title:
        items = [(f"TOC{len(h)}", t) for h, t in heads]
        instr = 'TOC \\h \\o "1-4"'
    elif "hình" in title.lower():
        items = [("TOC1", c) for c in caps["Hình"]]; instr = 'TOC \\h \\z \\t "Image Caption,1"'
    elif "bảng" in title.lower():
        items = [("TOC1", c) for c in caps["Bảng"]]; instr = 'TOC \\h \\z \\t "Table Caption,1"'
    else:
        return None
    esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;")
    ps = []
    for i, (st, tx) in enumerate(items):
        begin = (f'<w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r><w:r><w:instrText xml:space="preserve">{esc(instr)}</w:instrText></w:r>'
                 '<w:r><w:fldChar w:fldCharType="separate"/></w:r>') if i == 0 else ""
        end = '<w:r><w:fldChar w:fldCharType="end"/></w:r>' if i == len(items) - 1 else ""
        ps.append(f'<w:p><w:pPr><w:pStyle w:val="{st}"/></w:pPr>{begin}<w:r><w:t xml:space="preserve">{esc(tx)}</w:t></w:r>{end}</w:p>')
    return parse_xml(f'<w:sdt {W}><w:sdtPr><w:alias w:val="{title}"/><w:docPartObj><w:docPartGallery w:val="Table of Contents"/><w:docPartUnique/></w:docPartObj></w:sdtPr><w:sdtContent>{"".join(ps)}</w:sdtContent></w:sdt>')


if __name__ == "__main__":
    main()
