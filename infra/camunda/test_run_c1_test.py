"""Kiểm thử hồi quy cho script kiểm thử C1 trên Camunda."""

import io
import unittest
from unittest.mock import call, patch
from urllib.error import HTTPError

import run_c1_test as runner


BASE_URL = "http://127.0.0.1:18081"
INSTANCE_KEY = "123"
INSTANCE_PATH = f"/v2/process-instances/{INSTANCE_KEY}"
INSTANCE_FILTER = {"processInstanceKey": INSTANCE_KEY}
COMPLETED = {"state": "COMPLETED", "hasIncident": False}
ELEMENTS = {"items": [{"type": "END_EVENT", "elementId": "End_RaVe"}]}
INCIDENTS = {"page": {"totalItems": 0}}


class RunC1Test(unittest.TestCase):
    def setUp(self):
        sleep_patch = patch.object(runner.time, "sleep")
        print_patch = patch("builtins.print")
        self.sleep = sleep_patch.start()
        self.addCleanup(sleep_patch.stop)
        print_patch.start()
        self.addCleanup(print_patch.stop)

    def run_case(self, **kwargs):
        runner.run_until_completed(BASE_URL, "Ca A", INSTANCE_KEY, "End_RaVe", **kwargs)

    def test_retries_instance_get_after_404(self):
        unavailable = runner.CamundaHttpError("Chưa thấy instance", status_code=404)
        with patch.object(runner, "request_json", side_effect=[
            unavailable, COMPLETED, ELEMENTS, INCIDENTS,
        ]) as request:
            self.run_case()

        self.assertEqual([entry.args[1:3] for entry in request.call_args_list], [
            ("GET", INSTANCE_PATH),
            ("GET", INSTANCE_PATH),
            ("POST", "/v2/element-instances/search"),
            ("POST", "/v2/incidents/search"),
        ])
        self.sleep.assert_called_once_with(0.3)

    def test_propagates_other_http_error_with_numeric_status(self):
        error = HTTPError(BASE_URL + INSTANCE_PATH, 503, "Unavailable", {}, io.BytesIO(b"404"))
        with patch.object(runner.urllib.request, "urlopen", side_effect=error) as urlopen:
            with self.assertRaises(runner.CamundaHttpError) as caught:
                self.run_case()

        self.assertEqual(caught.exception.status_code, 503)
        urlopen.assert_called_once()
        self.sleep.assert_not_called()

    def test_instance_get_404_expires_at_deadline(self):
        unavailable = runner.CamundaHttpError("Chưa thấy instance", status_code=404)
        with (
            patch.object(runner.time, "monotonic", side_effect=[0.0, 0.0, 0.0, 0.25]),
            patch.object(runner, "request_json", side_effect=unavailable) as request,
        ):
            with self.assertRaisesRegex(TimeoutError, r"Ca A.*123.*GET /v2/process-instances/123.*404"):
                self.run_case(timeout_seconds=0.25)

        request.assert_called_once_with(BASE_URL, "GET", INSTANCE_PATH, timeout=0.25)
        self.sleep.assert_called_once_with(0.25)

    def test_skips_completed_task_keys_and_continues_with_next_task(self):
        first = {"userTaskKey": "10", "elementId": "T_DocKQ", "name": "Đọc kết quả"}
        second = {"userTaskKey": "20", "elementId": "T_KetLuan", "name": "Kết luận"}
        active = {"state": "ACTIVE", "hasIncident": False}

        with patch.object(runner, "request_json", side_effect=[
            active, {"items": [first, first]}, None, None,
            active, {"items": [first]},
            active, {"items": [first, second]}, None, None,
            COMPLETED, ELEMENTS, INCIDENTS,
        ]) as request:
            self.run_case()

        task_calls = [
            entry for entry in request.call_args_list if entry.args[2].startswith("/v2/user-tasks/")
        ]
        search = call(BASE_URL, "POST", "/v2/user-tasks/search", {
            "filter": {**INSTANCE_FILTER, "state": "CREATED"},
        })
        self.assertEqual(task_calls, [
            search,
            call(BASE_URL, "POST", "/v2/user-tasks/10/assignment", {"assignee": "demo"}),
            call(BASE_URL, "POST", "/v2/user-tasks/10/completion", {}),
            search,
            search,
            call(BASE_URL, "POST", "/v2/user-tasks/20/assignment", {"assignee": "demo"}),
            call(BASE_URL, "POST", "/v2/user-tasks/20/completion", {}),
        ])
        self.assertEqual(self.sleep.call_args_list, [call(0.2), call(0.3), call(0.2)])

    def test_does_not_retry_a_post_404(self):
        missing_task = runner.CamundaHttpError("Không tìm thấy task", status_code=404)
        active = {"state": "ACTIVE", "hasIncident": False}
        task = {"userTaskKey": "10", "elementId": "T_DocKQ", "name": "Đọc kết quả"}

        with patch.object(runner, "request_json", side_effect=[
            active, {"items": [task]}, None, missing_task,
        ]) as request:
            with self.assertRaises(runner.CamundaHttpError) as caught:
                self.run_case()

        self.assertIs(caught.exception, missing_task)
        self.assertEqual(request.call_count, 4)
        self.assertEqual(request.call_args, call(BASE_URL, "POST", "/v2/user-tasks/10/completion", {}))
        self.sleep.assert_not_called()


if __name__ == "__main__":
    unittest.main()
