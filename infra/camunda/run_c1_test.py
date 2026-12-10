#!/usr/bin/env python3
"""Deploy C1 to-be BPMN lên Camunda 8 và kiểm thử hai ca giả lập (T50).

Script chỉ dùng thư viện chuẩn Python, xác định đường dẫn tương đối theo vị trí file
và KHÔNG tự động xóa deployment hoặc process instance sau khi chạy.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
DEFAULT_BPMN = REPO_ROOT / "bpmn" / "to-be" / "C1-kham-ngoai-tru.bpmn"
TEST_CASES_DIR = SCRIPT_DIR / "test-cases"


class CamundaHttpError(RuntimeError):
    """Lỗi HTTP khi gọi Camunda 8 REST API v2."""

    def __init__(self, message: str, status_code: int | None = None) -> None:
        super().__init__(message)
        self.status_code = status_code


def request_json(
    base_url: str,
    method: str,
    path: str,
    body: dict[str, Any] | None = None,
    timeout: float = 15.0,
) -> dict[str, Any] | None:
    """Gửi HTTP JSON request và báo lỗi HTTP rõ ràng nếu thất bại."""
    url = f"{base_url.rstrip('/')}{path}"
    data = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Content-Type": "application/json"} if body is not None else {}
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw else None
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace").strip()
        raise CamundaHttpError(
            f"HTTP {exc.code} {exc.reason} khi {method} {url}: {err_body}", status_code=exc.code
        ) from exc
    except urllib.error.URLError as exc:
        raise CamundaHttpError(f"Không kết nối được {url}: {exc.reason}") from exc


def deploy_bpmn(base_url: str, bpmn_path: Path, timeout: float = 30.0) -> dict[str, Any]:
    """Deploy file BPMN gốc qua POST /v2/deployments bằng multipart/form-data."""
    if not bpmn_path.is_file():
        raise FileNotFoundError(f"Không tìm thấy file BPMN: {bpmn_path}")

    boundary = f"----CamundaDeployBoundary{uuid.uuid4().hex}"
    content = bpmn_path.read_bytes()
    parts = [
        f"--{boundary}\r\n".encode("utf-8"),
        (
            f'Content-Disposition: form-data; name="resources"; '
            f'filename="{bpmn_path.name}"\r\n'
        ).encode("utf-8"),
        b"Content-Type: application/xml\r\n\r\n",
        content,
        f"\r\n--{boundary}--\r\n".encode("utf-8"),
    ]
    payload = b"".join(parts)

    url = f"{base_url.rstrip('/')}/v2/deployments"
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace").strip()
        raise CamundaHttpError(
            f"HTTP {exc.code} {exc.reason} khi POST {url}: {err_body}", status_code=exc.code
        ) from exc
    except urllib.error.URLError as exc:
        raise CamundaHttpError(f"Không kết nối được {url}: {exc.reason}") from exc


def extract_process_definition(deploy_resp: dict[str, Any]) -> dict[str, Any]:
    """Trích xuất processDefinition từ kết quả deploy vừa trả về."""
    for entry in deploy_resp.get("deployments", []):
        proc = entry.get("processDefinition")
        if proc:
            return proc
    raise RuntimeError(f"Phản hồi deploy không có processDefinition: {deploy_resp}")


def load_variables(json_path: Path) -> dict[str, Any]:
    """Đọc file JSON chứa biến khởi tạo cho một ca kiểm thử."""
    if not json_path.is_file():
        raise FileNotFoundError(f"Không tìm thấy file test case: {json_path}")
    return json.loads(json_path.read_text(encoding="utf-8"))


def create_instance(
    base_url: str,
    process_definition_key: str,
    variables: dict[str, Any],
) -> dict[str, Any]:
    """Tạo process instance mới bằng processDefinitionKey (dạng chuỗi), không dùng awaitCompletion."""
    payload = {
        "processDefinitionKey": str(process_definition_key),
        "variables": variables,
    }
    resp = request_json(base_url, "POST", "/v2/process-instances", payload)
    assert resp is not None
    return resp


def run_until_completed(
    base_url: str,
    label: str,
    process_instance_key: str,
    expected_end_event: str,
    assignee: str = "demo",
    timeout_seconds: float = 300.0,
) -> None:
    """Claim và complete đúng user task thuộc processInstanceKey này cho tới khi COMPLETED."""
    deadline = time.monotonic() + timeout_seconds
    instance_path = f"/v2/process-instances/{process_instance_key}"
    completed_task_keys: set[str] = set()
    wait_step = f"đọc instance (GET {instance_path})"
    print(f"\n=== {label} (processInstanceKey={process_instance_key}) ===")

    while (remaining := deadline - time.monotonic()) > 0:
        try:
            inst = request_json(base_url, "GET", instance_path, timeout=min(15.0, remaining))
        except CamundaHttpError as exc:
            if exc.status_code != 404:
                raise
            wait_step = f"đọc instance (GET {instance_path}, HTTP 404)"
            remaining = deadline - time.monotonic()
            if remaining > 0:
                time.sleep(min(0.3, remaining))
            continue
        except TimeoutError as exc:
            raise TimeoutError(
                f"{label} ({process_instance_key}) quá thời gian ở bước đọc instance (GET {instance_path})."
            ) from exc
        assert inst is not None
        if inst["state"] == "COMPLETED":
            break

        wait_step = "chờ trạng thái COMPLETED"
        tasks_resp = request_json(
            base_url,
            "POST",
            "/v2/user-tasks/search",
            {"filter": {"processInstanceKey": str(process_instance_key), "state": "CREATED"}},
        )
        items = (tasks_resp or {}).get("items", [])
        completed_this_poll = False
        for task in items:
            utk = task["userTaskKey"]
            if utk in completed_task_keys:
                continue
            print(
                f"  - Complete userTaskKey={utk} | {task['elementId']} | "
                f"{task['name']} (candidateGroups={task.get('candidateGroups')})"
            )
            request_json(base_url, "POST", f"/v2/user-tasks/{utk}/assignment", {"assignee": assignee})
            request_json(base_url, "POST", f"/v2/user-tasks/{utk}/completion", {})
            completed_task_keys.add(utk)
            completed_this_poll = True
            time.sleep(0.2)
        if not completed_this_poll:
            time.sleep(0.3)
    else:
        raise TimeoutError(f"{label} ({process_instance_key}) quá thời gian ở bước {wait_step}.")

    elems_resp = request_json(
        base_url,
        "POST",
        "/v2/element-instances/search",
        {"filter": {"processInstanceKey": str(process_instance_key)}, "page": {"limit": 200}},
    )
    end_events = [
        item["elementId"]
        for item in (elems_resp or {}).get("items", [])
        if item.get("type") == "END_EVENT"
    ]
    inc_resp = request_json(
        base_url,
        "POST",
        "/v2/incidents/search",
        {"filter": {"processInstanceKey": str(process_instance_key)}},
    )
    incident_count = (inc_resp or {}).get("page", {}).get("totalItems", 0)

    print(
        f"  Kết quả: state={inst['state']}, endEvents={end_events}, "
        f"hasIncident={inst['hasIncident']}, incidents={incident_count}"
    )

    if inst["state"] != "COMPLETED":
        raise AssertionError(f"{label} kỳ vọng COMPLETED nhưng nhận {inst['state']}")
    if expected_end_event not in end_events:
        raise AssertionError(f"{label} kỳ vọng end event {expected_end_event}, nhận {end_events}")
    if inst.get("hasIncident") or incident_count != 0:
        raise AssertionError(f"{label} phát sinh incident: {inc_resp}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Deploy C1 to-be BPMN và chạy hai ca kiểm thử rẽ nhánh trên Camunda 8."
    )
    parser.add_argument(
        "--base-url",
        default="http://localhost:8080",
        help="URL REST v2 của Camunda (mặc định: http://localhost:8080).",
    )
    parser.add_argument(
        "--bpmn",
        type=Path,
        default=DEFAULT_BPMN,
        help="Đường dẫn tới file BPMN C1 to-be gốc.",
    )
    parser.add_argument(
        "--assignee",
        default="demo",
        help="Tài khoản dùng để assign user task khi chạy qua API (mặc định: demo).",
    )
    parser.add_argument(
        "--no-complete",
        action="store_true",
        help="Chỉ deploy và khởi tạo Ca A / Ca B để tự thao tác tiếp trên Tasklist UI.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    topology = request_json(args.base_url, "GET", "/v2/topology")
    print(f"Camunda topology OK: gatewayVersion={(topology or {}).get('gatewayVersion')}")

    deploy_resp = deploy_bpmn(args.base_url, args.bpmn)
    proc = extract_process_definition(deploy_resp)
    proc_key = str(proc["processDefinitionKey"])
    print(
        "Deployed:",
        f"processDefinitionId={proc['processDefinitionId']}",
        f"version={proc['processDefinitionVersion']}",
        f"processDefinitionKey={proc_key}",
        f"deploymentKey={deploy_resp.get('deploymentKey')}",
    )

    cases = [
        ("Ca A (chuyenSau=false)", TEST_CASES_DIR / "ca-a.json", "End_RaVe"),
        ("Ca B (chuyenSau=true)", TEST_CASES_DIR / "ca-b.json", "End_KQSau"),
    ]

    started: list[tuple[str, str, str]] = []
    for label, json_path, expected_end in cases:
        vars_data = load_variables(json_path)
        inst = create_instance(args.base_url, proc_key, vars_data)
        pik = str(inst["processInstanceKey"])
        print(f"Created {label}: processInstanceKey={pik}")
        started.append((label, pik, expected_end))

    if args.no_complete:
        print("\nĐã dừng theo --no-complete. Hãy mở Tasklist/Operate để xử lý và kiểm tra.")
        return 0

    for label, pik, expected_end in started:
        run_until_completed(
            args.base_url,
            label,
            pik,
            expected_end_event=expected_end,
            assignee=args.assignee,
        )

    print("\nHoàn tất kiểm thử Ca A và Ca B: cả hai đều COMPLETED đúng nhánh, 0 incident.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (CamundaHttpError, FileNotFoundError, TimeoutError, AssertionError) as exc:
        print(f"[LỖI] {exc}", file=sys.stderr)
        raise SystemExit(1)
