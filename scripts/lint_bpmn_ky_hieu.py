#!/usr/bin/env python3
"""Soát lỗi ký hiệu BPMN 2.0 (T39) – bổ sung cho scripts/check_bpmn.py.

check_bpmn.py chỉ đếm cổng và tìm cặp split/join. Script này soát các lỗi ký hiệu
hay bị trừ điểm khi chấm sơ đồ:

  K1  Cổng vừa tách vừa gộp (một cổng có >1 vào và >1 ra)
  K2  Task có >1 luồng vào (gộp ngầm, không qua cổng)
  K3  Task có >1 luồng ra (tách ngầm, không qua cổng)
  K4  Start event có luồng vào / end event có luồng ra
  K5  Phần tử không có luồng vào hoặc không có luồng ra (cụt)
  K6  Phần tử không đi tới được từ start, hoặc không đi tới được end
  K7  Cổng tách song song nhưng gộp bằng XOR (thiếu đồng bộ), hoặc
      cổng tách XOR nhưng gộp bằng song song (kẹt luồng / deadlock)
  K8  Message flow nối hai phần tử trong cùng một pool
  K9  Phần tử không có tên (task, event, cổng tách), nhánh ra của cổng XOR/OR không có nhãn
  K10 Phần tử nằm ngoài lane hoặc nằm trong >1 lane
  K11 Phần tử thiếu hình (BPMNShape) / luồng thiếu đường (BPMNEdge)
  K12 Hai hình chồng lên nhau trên sơ đồ
  K13 Sau cổng event-based không phải là catch event / receive task

Cách chạy:  python scripts/lint_bpmn_ky_hieu.py [thư-mục-hoặc-file ...]
Mặc định quét bpmn/. Thoát với mã 0 kể cả khi có lỗi (chỉ để báo cáo).
"""

import sys
import xml.etree.ElementTree as ET
from collections import defaultdict, deque
from pathlib import Path

NS = {
    "bpmn": "http://www.omg.org/spec/BPMN/20100524/MODEL",
    "bpmndi": "http://www.omg.org/spec/BPMN/20100524/DI",
    "dc": "http://www.omg.org/spec/DD/20100524/DC",
}
B = "{%s}" % NS["bpmn"]

TASKS = {"task", "userTask", "serviceTask", "sendTask", "receiveTask", "manualTask",
         "businessRuleTask", "scriptTask", "subProcess", "callActivity"}
GATEWAYS = {"exclusiveGateway", "inclusiveGateway", "parallelGateway",
            "eventBasedGateway", "complexGateway"}
EVENTS = {"startEvent", "endEvent", "intermediateThrowEvent",
          "intermediateCatchEvent", "boundaryEvent"}
FLOW_NODES = TASKS | GATEWAYS | EVENTS


def local(tag):
    return tag.split("}", 1)[1] if "}" in tag else tag


def label(n):
    name = (n["name"] or "").replace("\n", " ").strip()
    return f"{n['id']} «{name}»" if name else n["id"]


def lint(path: Path):
    root = ET.parse(path).getroot()
    issues = []  # (mã, mô tả)

    nodes = {}
    node_pool = {}
    for proc in root.iter(B + "process"):
        pid = proc.get("id")
        for el in proc.iter():
            if not el.tag.startswith(B):  # bỏ phần tử mở rộng (zeebe:userTask, camunda:...)
                continue
            t = local(el.tag)
            if t in FLOW_NODES:
                nodes[el.get("id")] = {"id": el.get("id"), "type": t,
                                       "name": el.get("name"), "el": el,
                                       "default": el.get("default")}
                node_pool[el.get("id")] = pid

    participants = {p.get("id"): p.get("processRef") for p in root.iter(B + "participant")}
    part_of_proc = {v: k for k, v in participants.items() if v}

    flows = {}
    out = defaultdict(list)
    inc = defaultdict(list)
    for f in root.iter(B + "sequenceFlow"):
        fid, s, t = f.get("id"), f.get("sourceRef"), f.get("targetRef")
        flows[fid] = {"id": fid, "src": s, "tgt": t, "name": (f.get("name") or "").strip(),
                      "cond": f.find("bpmn:conditionExpression", NS) is not None}
        out[s].append(fid)
        inc[t].append(fid)

    # K1–K5
    for nid, n in nodes.items():
        ni, no = len(inc[nid]), len(out[nid])
        t = n["type"]
        if t in GATEWAYS and ni > 1 and no > 1:
            issues.append(("K1", f"Cổng {label(n)} vừa gộp ({ni} vào) vừa tách ({no} ra) – nên tách thành 2 cổng"))
        if t in TASKS and ni > 1:
            issues.append(("K2", f"Task {label(n)} có {ni} luồng vào – nên gộp bằng cổng XOR trước task"))
        if t in TASKS and no > 1:
            issues.append(("K3", f"Task {label(n)} có {no} luồng ra – nên tách bằng cổng sau task"))
        if t == "startEvent" and ni:
            issues.append(("K4", f"Start event {label(n)} có luồng vào"))
        if t == "endEvent" and no:
            issues.append(("K4", f"End event {label(n)} có luồng ra"))
        if t not in ("startEvent", "boundaryEvent") and ni == 0:
            # catch event của event-based gateway luôn có luồng vào; cái nào không có là cụt
            issues.append(("K5", f"{t} {label(n)} không có luồng vào"))
        if t != "endEvent" and no == 0:
            issues.append(("K5", f"{t} {label(n)} không có luồng ra (cụt)"))

    # K6 – reachability (boundary event coi như nối từ task chủ)
    succ = defaultdict(set)
    for f in flows.values():
        succ[f["src"]].add(f["tgt"])
    for nid, n in nodes.items():
        if n["type"] == "boundaryEvent":
            succ[n["el"].get("attachedToRef")].add(nid)
    pred = defaultdict(set)
    for s, ts in succ.items():
        for t in ts:
            pred[t].add(s)

    def bfs(starts, g):
        seen, q = set(starts), deque(starts)
        while q:
            x = q.popleft()
            for y in g[x]:
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        return seen

    starts = [i for i, n in nodes.items() if n["type"] == "startEvent"]
    ends = [i for i, n in nodes.items() if n["type"] == "endEvent"]
    fwd, back = bfs(starts, succ), bfs(ends, pred)
    for nid, n in nodes.items():
        if nid not in fwd:
            issues.append(("K6", f"{n['type']} {label(n)} không đi tới được từ start event"))
        elif nid not in back:
            issues.append(("K6", f"{n['type']} {label(n)} không có đường tới end event (vòng lặp kín)"))

    # K7 – ghép cặp tách/gộp: với mỗi cổng gộp, đi ngược từng nhánh vào tới cổng tách
    # gần nhất mà mọi nhánh cùng đi qua (dominator gần nhất, xấp xỉ bằng giao các tập tổ tiên).
    def ancestors(x, stop_at):
        seen, q = set(), deque([x])
        while q:
            y = q.popleft()
            for p in pred[y]:
                if p not in seen:
                    seen.add(p)
                    if p != stop_at:
                        q.append(p)
        return seen

    def dist_back(start):
        d, q = {start: 0}, deque([start])
        while q:
            y = q.popleft()
            for p in pred[y]:
                if p not in d:
                    d[p] = d[y] + 1
                    q.append(p)
        return d

    for nid, n in nodes.items():
        if n["type"] not in ("parallelGateway", "exclusiveGateway", "inclusiveGateway") or len(inc[nid]) < 2:
            continue
        branch_sets = []
        for fid in inc[nid]:
            src = flows[fid]["src"]
            branch_sets.append(ancestors(src, nid) | {src})
        common = set.intersection(*branch_sets)
        splits = [c for c in common if nodes.get(c, {}).get("type") in GATEWAYS and len(out[c]) > 1]
        if not splits:
            continue
        d = dist_back(nid)
        split = min(splits, key=lambda c: d.get(c, 1e9))
        st, jt = nodes[split]["type"], n["type"]
        # chỉ báo khi mọi nhánh vào đều xuất phát từ cổng tách đó (không có vòng lặp quay về)
        loop_back = any(nid in ancestors(flows[f]["src"], None) for f in inc[nid])
        if loop_back:
            continue
        if st == "parallelGateway" and jt == "exclusiveGateway":
            issues.append(("K7", f"Tách song song tại {label(nodes[split])} nhưng gộp bằng XOR tại {label(n)} – thiếu đồng bộ, các nhánh sau gộp chạy nhiều lần"))
        if st in ("exclusiveGateway", "eventBasedGateway") and jt == "parallelGateway":
            issues.append(("K7", f"Tách XOR tại {label(nodes[split])} nhưng gộp bằng song song tại {label(n)} – kẹt luồng (deadlock)"))

    # K8 – message flow trong cùng pool
    lane_owner = {}
    for mf in root.iter(B + "messageFlow"):
        s, t = mf.get("sourceRef"), mf.get("targetRef")
        ps = part_of_proc.get(node_pool.get(s)) if s in node_pool else s
        pt = part_of_proc.get(node_pool.get(t)) if t in node_pool else t
        if ps and pt and ps == pt:
            issues.append(("K8", f"Message flow {mf.get('id')} «{mf.get('name') or ''}» nối hai phần tử trong cùng pool {ps}"))

    # K9 – nhãn
    for nid, n in nodes.items():
        t = n["type"]
        nm = (n["name"] or "").strip()
        if t in TASKS and not nm:
            issues.append(("K9", f"Task {nid} không có tên"))
        if t in ("startEvent", "endEvent") and not nm:
            issues.append(("K9", f"{t} {nid} không có tên (nên ghi trạng thái, vd 'Người bệnh đã ra về')"))
        if t in ("exclusiveGateway", "inclusiveGateway") and len(out[nid]) > 1:
            if not nm:
                issues.append(("K9", f"Cổng tách {nid} không có câu hỏi điều kiện"))
            for fid in out[nid]:
                f = flows[fid]
                if not f["name"] and not f["cond"] and n["default"] != fid:
                    issues.append(("K9", f"Nhánh {fid} ra từ cổng {label(n)} không có nhãn điều kiện"))
        if t == "parallelGateway" and nm.endswith("?"):
            issues.append(("K9", f"Cổng song song {label(n)} đặt tên dạng câu hỏi – cổng AND không có điều kiện"))

    # K10 – lane
    lane_count = defaultdict(int)
    has_lanes = False
    for lane in root.iter(B + "lane"):
        has_lanes = True
        for ref in lane.findall("bpmn:flowNodeRef", NS):
            lane_count[ref.text.strip()] += 1
    if has_lanes:
        for nid, n in nodes.items():
            if n["type"] == "boundaryEvent":
                continue
            c = lane_count.get(nid, 0)
            if c == 0:
                issues.append(("K10", f"{n['type']} {label(n)} không thuộc lane nào"))
            elif c > 1:
                issues.append(("K10", f"{n['type']} {label(n)} khai báo trong {c} lane"))

    # K11, K12 – sơ đồ
    shapes = {}
    for sh in root.iter("{%s}BPMNShape" % NS["bpmndi"]):
        bd = sh.find("dc:Bounds", NS)
        if bd is not None:
            shapes[sh.get("bpmnElement")] = tuple(float(bd.get(k)) for k in ("x", "y", "width", "height"))
    edges = {e.get("bpmnElement") for e in root.iter("{%s}BPMNEdge" % NS["bpmndi"])}
    for nid, n in nodes.items():
        if nid not in shapes:
            issues.append(("K11", f"{n['type']} {label(n)} không có hình trên sơ đồ"))
    for fid in flows:
        if fid not in edges:
            issues.append(("K11", f"Luồng {fid} không có đường vẽ trên sơ đồ"))
    ids = [i for i in nodes if i in shapes and nodes[i]["type"] != "boundaryEvent"]
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            a, b = shapes[ids[i]], shapes[ids[j]]
            ox = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
            oy = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
            if ox > 2 and oy > 2:
                issues.append(("K12", f"Hình {label(nodes[ids[i]])} chồng lên {label(nodes[ids[j]])}"))

    # K13 – event-based gateway
    for nid, n in nodes.items():
        if n["type"] == "eventBasedGateway":
            for fid in out[nid]:
                tgt = nodes.get(flows[fid]["tgt"])
                if tgt and tgt["type"] not in ("intermediateCatchEvent", "receiveTask"):
                    issues.append(("K13", f"Sau cổng event-based {label(n)} là {tgt['type']} {label(tgt)} – phải là catch event"))

    return issues, nodes, flows


def main(args):
    targets = [Path(a) for a in args] or [Path("bpmn")]
    files = []
    for t in targets:
        files += sorted(t.rglob("*.bpmn")) if t.is_dir() else [t]
    total = 0
    for f in files:
        issues, nodes, flows = lint(f)
        total += len(issues)
        print(f"\n## {f}  ({len(nodes)} phần tử, {len(flows)} luồng) – {len(issues)} điểm cần xem")
        for code, msg in sorted(issues, key=lambda x: int(x[0][1:])):
            print(f"  [{code}] {msg}")
    print(f"\nTổng: {total} điểm cần xem trong {len(files)} file")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
