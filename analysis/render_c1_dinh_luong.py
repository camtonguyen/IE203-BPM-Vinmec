"""Vẽ sơ đồ as-is gắn nhãn định lượng ra PNG: C1 (slide 25, 27) và C3 (Bảng 3.31 của báo cáo).

Đọc bpmn/as-is/*.bpmn và analysis/output/c{1,3}-nhan-dinh-luong.csv,
dựng bằng bpmn-js (CDN, cần mạng) rồi chụp bằng Chrome headless.
Chạy: python analysis/render_c1_dinh_luong.py
"""
import csv, json, subprocess, tempfile
from pathlib import Path

R = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BJS = "https://unpkg.com/bpmn-js@17.11.1/dist"
W, H = 3600, 1100
OUT = {25: ("C1-dinh-luong-thoi-gian-xac-suat.png", "Ước lượng thời gian và xác suất nhánh trên mô hình C1 as-is (30 lượt mô phỏng)"),
       27: ("C1-dinh-luong-31-task.png", "Thời gian của cả 31 task trên mô hình C1 as-is (mô phỏng, tách từ hoạt động gộp và giả định)"),
       3: ("C3-dinh-luong-23-task.png", "Thời gian của cả 23 task trên mô hình C3 as-is (mô phỏng, tách từ hoạt động gộp, BN-03 và giả định)")}
LEGEND = {25: [("va", "task VA"), ("bva", "task BVA"), ("tm", "thời gian xử lý trung bình (phút)"), ("nva", "thời gian chờ"), ("pr", "xác suất nhánh XOR")],
          27: [("tm", "trung bình 30 lượt mô phỏng"), ("mv", "tách từ hoạt động gộp"), ("gs", "nhóm giả định, chưa có nguồn"), ("nva", "thời gian chờ"), ("en", "tổng thời gian tới sự kiện kết thúc")],
          3: [("tm", "trung bình 30 lượt mô phỏng"), ("mv", "tách từ hoạt động gộp"), ("gs", "nhóm giả định, chưa có nguồn"), ("bn", "lời kể BN-03"), ("nva", "thời gian chờ"), ("en", "tổng thời gian tới sự kiện kết thúc (gồm khám)")]}

# Dịch riêng các nhãn chạm cổng, task hoặc chữ (đơn vị sơ đồ): (ảnh, phần tử) -> vị trí ghi đè
NUDGE = {(25, "T_CDHA"): {"top": -20}, (25, "T_YeuCauBaoLanh"): {"left": -28},
         (25, "F15"): {"top": 4, "left": 3}, (25, "F28"): {"top": 2}, (25, "F29"): {"left": 3},
         (25, "F37"): {"left": 3}, (25, "F38"): {"top": 2}, (25, "F64"): {"top": -42, "left": -2},
         (25, "F72"): {"top": 2}, (25, "F73"): {"left": 3}, (27, "T_KiemTraBHYT"): {"top": -10}}

PAGE = """<!doctype html><meta charset=utf-8><link rel=stylesheet href="%(b)s/assets/bpmn-js.css">
<style>body{margin:0;font-family:system-ui,sans-serif;background:#fff}h1{font-size:34px;margin:16px 24px 6px;color:#0B3550}
.lg{margin:0 24px 8px;font-size:22px}.lg span{margin-right:22px}#c{width:%(w)dpx;height:%(h)dpx}
.bdg{display:inline-block;white-space:nowrap;padding:2px 9px;border-radius:999px;font:700 17px/1.3 system-ui,sans-serif;color:#fff}
.nva{background:#c2410c}.mv{background:#2949a8}.gs{background:#8a5a00}.en{background:#0B3550}.tm{background:#11653a}.pr{background:#5b21b6}.bn{background:#0f766e}.bdg.pr{padding:0 4px}
.va{background:#dcf2e4;color:#11653a;border:2px solid #11653a}.bva{background:#fdf0d5;color:#8a5a00;border:2px solid #8a5a00}
.m-va:not(.djs-connection) .djs-visual>:nth-child(1){fill:#dcf2e4!important;stroke:#11653a!important;stroke-width:2.5px!important}
.m-bva:not(.djs-connection) .djs-visual>:nth-child(1){fill:#fdf0d5!important;stroke:#8a5a00!important;stroke-width:2.5px!important}</style>
<h1>%(title)s</h1><div class=lg>%(legend)s</div><div id=c></div>
<script src="%(b)s/bpmn-navigated-viewer.development.js"></script><script>
const rows=%(rows)s, xml=%(xml)s, slide=%(slide)d, nudge=%(nudge)s;
const at=(id,pos)=>({...pos,...nudge[id]});
(async()=>{const v=new BpmnJS({container:'#c'});await v.importXML(xml);
const c=v.get('canvas'),o=v.get('overlays'),reg=v.get('elementRegistry');
const add=(id,cls,t,pos)=>{if(reg.get(id))o.add(id,{position:at(id,pos),html:`<span class="bdg ${cls}">${t}</span>`})};
const mid=(id,cls,t,pos)=>{const e=reg.get(id);if(e)o.add(id,{position:at(id,{...pos,left:e.width/2}),html:`<span class="bdg ${cls}" style="position:absolute;transform:translateX(-50%%)">${t}</span>`})};
for(const [id,k,t] of rows){
 if(k==='phan_loai')c.addMarker(id,k==='phan_loai'&&t==='VA'?'m-va':'m-bva');
 else if(slide==25&&k==='xu_ly')add(id,'tm',t,{top:-24,left:-6});
 else if(slide==25&&k==='cho')add(id,'nva',t,{bottom:-8,left:-40});
 else if(k==='xac_suat'){const e=reg.get(id);if(e)o.add(id,{position:at(id,{top:-4,left:-4}),html:`<span class="bdg pr">${t}</span>`})}
 else if(slide==27&&k.startsWith('task_'))mid(id,k.slice(5),t,{top:-14});
 else if(slide==27&&k==='cho'&&id==='T_XetNghiem'){const e=reg.get(id);o.add(id,{position:{top:e.height/2-10,left:e.width+4},html:`<span class="bdg nva">${t}</span>`})}  // nhánh Cả hai: đặt bên phải để không bị nhãn CĐHA đè
 else if(slide==27&&k==='cho')mid(id,'nva',t,{bottom:10});
 else if(slide==27&&k==='ket_thuc')mid(id,'en',t,{top:-34});}
c.zoom('fit-viewport');document.title='ready'})();</script>"""


def main():
    jobs = {25: ("c1", "C1-kham-ngoai-tru"), 27: ("c1", "C1-kham-ngoai-tru"), 3: ("c3", "C3-thanh-toan-bao-hiem")}
    for key, (name, title) in OUT.items():
        proc, model = jobs[key]
        xml = (R / f"bpmn/as-is/{model}.bpmn").read_text(encoding="utf8")
        allrows = list(csv.DictReader(open(R / f"analysis/output/{proc}-nhan-dinh-luong.csv", encoding="utf8")))
        rows = [[r["element_id"], r["loai"], r["nhan"]] for r in allrows if proc == "c3" or int(r["slide"]) == key]
        slide = 25 if key == 25 else 27     # C3 vẽ cùng kiểu với slide 27
        legend = "".join(f'<span><span class="bdg {k}">&nbsp;</span> {t}</span>' for k, t in LEGEND[key])
        h = 1450 if proc == "c3" else H     # C3 cao hơn để vừa khổ ngang
        html = PAGE % dict(b=BJS, w=W, h=h, title=title, legend=legend, rows=json.dumps(rows), xml=json.dumps(xml), slide=slide,
                           nudge=json.dumps({i: v for (k, i), v in NUDGE.items() if k == key}))
        tmp = Path(tempfile.mkdtemp()) / "p.html"
        tmp.write_text(html, encoding="utf8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", f"--window-size={W},{h + 120}", "--hide-scrollbars",
                        "--virtual-time-budget=15000", f"--screenshot={R / 'bpmn/png' / name}", f"file://{tmp}"], check=True)
        print("ghi", name)


if __name__ == "__main__":
    main()
