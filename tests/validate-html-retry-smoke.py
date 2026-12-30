#!/usr/bin/env python3
"""Regression tests for online Nu HTML Checker failover."""
import importlib.util
import io
import urllib.error
from pathlib import Path

SCRIPT = Path(__file__).with_name("validate-html.py")
SPEC = importlib.util.spec_from_file_location("validate_html", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class FakeResponse:
    def __init__(self, body):
        self.body = body

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, traceback):
        return False

    def read(self):
        return self.body


def unavailable(request, code):
    return urllib.error.HTTPError(
        request.full_url, code, "Service Unavailable", {}, io.BytesIO(b"unavailable")
    )


def test_primary_rate_limit_falls_back_to_alternate():
    attempts = []

    def opener(request, timeout):
        attempts.append(request.full_url)
        if request.full_url.startswith(MODULE.ENDPOINT):
            raise urllib.error.HTTPError(
                request.full_url, 429, "Too Many Requests",
                {"Retry-After": "120"}, io.BytesIO(b"rate limited")
            )
        return FakeResponse(b'{"messages":[]}')

    result = MODULE.fetch_validator_result(SCRIPT, opener=opener)
    assert result == {"messages": []}
    assert attempts == [MODULE.ENDPOINT, MODULE.ALTERNATE_ENDPOINT], attempts


def test_primary_and_alternate_outage_falls_back_to_third_checker():
    attempts = []

    def opener(request, timeout):
        attempts.append(request.full_url)
        if request.full_url == MODULE.THIRD_ENDPOINT:
            return FakeResponse(b'{"messages":[]}')
        raise unavailable(request, 503)

    result = MODULE.fetch_validator_result(SCRIPT, opener=opener)
    assert result == {"messages": []}
    assert attempts == list(MODULE.VALIDATOR_ENDPOINTS), attempts


def test_all_online_outages_use_official_local_cli_fallback():
    import subprocess

    attempts = []
    cli_calls = []

    def opener(request, timeout):
        attempts.append(request.full_url)
        raise unavailable(request, 503)

    def cli_runner(command, **kwargs):
        cli_calls.append((command, kwargs))
        return subprocess.CompletedProcess(
            command,
            1,
            stdout='{"messages":[{"type":"error","lastLine":7,"message":"Invalid HTML"}]}',
            stderr="",
        )

    result = MODULE.fetch_validator_result(
        SCRIPT,
        opener=opener,
        offline_runner=cli_runner,
        binary_path="/tmp/vnu-runtime-image/bin/vnu",
    )
    assert len(attempts) == 3, attempts
    assert result["messages"][0]["message"] == "Invalid HTML", result
    assert cli_calls[0][0] == [
        "/tmp/vnu-runtime-image/bin/vnu", "--format", "json", "--stdout", str(SCRIPT)
    ], cli_calls
    assert cli_calls[0][1]["capture_output"] is True
    assert cli_calls[0][1]["timeout"] == 120


def test_local_cli_runtime_failure_is_not_treated_as_valid_html():
    import subprocess

    def runner(command, **kwargs):
        return subprocess.CompletedProcess(command, 2, stdout="", stderr="JVM failed")

    try:
        MODULE.run_offline_validator(SCRIPT, binary_path="/tmp/vnu", runner=runner)
    except RuntimeError as exc:
        assert "execution failed with exit 2" in str(exc), exc
    else:
        raise AssertionError("A broken local validator must not pass HTML validation")


def test_local_cli_timeout_is_not_treated_as_valid_html():
    import subprocess

    def runner(command, **kwargs):
        raise subprocess.TimeoutExpired(command, kwargs["timeout"])

    try:
        MODULE.run_offline_validator(SCRIPT, binary_path="/tmp/vnu", runner=runner)
    except RuntimeError as exc:
        assert "120-second timeout" in str(exc), exc
    else:
        raise AssertionError("A timed-out local validator must fail closed")


def test_local_cli_malformed_json_is_not_treated_as_valid_html():
    import subprocess

    def runner(command, **kwargs):
        return subprocess.CompletedProcess(command, 0, stdout="not-json", stderr="")

    try:
        MODULE.run_offline_validator(SCRIPT, binary_path="/tmp/vnu", runner=runner)
    except RuntimeError as exc:
        assert "invalid JSON" in str(exc), exc
    else:
        raise AssertionError("Malformed validator output must fail closed")


def test_non_retryable_http_error_fails_without_fallback():
    attempts = []

    def opener(request, timeout):
        attempts.append(request.full_url)
        raise urllib.error.HTTPError(
            request.full_url, 400, "Bad Request", {}, io.BytesIO(b"invalid request")
        )

    try:
        MODULE.fetch_validator_result(SCRIPT, opener=opener)
    except urllib.error.HTTPError as exc:
        assert exc.code == 400, exc.code
    else:
        raise AssertionError("HTTP 400 must fail without accepting a fallback result")
    assert attempts == [MODULE.ENDPOINT], attempts


def test_removed_preferred_source_marker_is_reported_as_an_html_error():
    google_marker = {
        "type": "error",
        "message": "Attribute “google-add-preferred-source-btn” not allowed on element “div” at this point."
    }
    unrelated_error = {
        "type": "error",
        "message": "Attribute “unexpected-custom-attribute” not allowed on element “div” at this point."
    }
    warning = {"type": "info", "subType": "warning", "message": "A warning"}
    assert MODULE.html_errors([google_marker, unrelated_error, warning]) == [
        google_marker, unrelated_error
    ]




def test_main_reports_validator_outage_as_infrastructure_status(tmp_path=None):
    from contextlib import redirect_stdout
    from pathlib import Path
    import tempfile

    with tempfile.TemporaryDirectory() as directory:
        html_file = Path(directory) / "index.html"
        html_file.write_text("<!doctype html><html><head></head><body></body></html>", encoding="utf-8")
        original_files = MODULE.FILES
        original_fetch = MODULE.fetch_validator_result
        original_sleep = MODULE.time.sleep
        try:
            MODULE.FILES = [html_file]
            MODULE.fetch_validator_result = lambda path: (_ for _ in ()).throw(
                RuntimeError("all online validator instances unavailable")
            )
            MODULE.time.sleep = lambda seconds: None
            output = io.StringIO()
            with redirect_stdout(output):
                status = MODULE.main()
            assert status == 2, output.getvalue()
            assert "INFRASTRUCTURE UNAVAILABLE" in output.getvalue(), output.getvalue()
        finally:
            MODULE.FILES = original_files
            MODULE.fetch_validator_result = original_fetch
            MODULE.time.sleep = original_sleep


def test_main_keeps_real_html_errors_fatal():
    from contextlib import redirect_stdout
    from pathlib import Path
    import tempfile

    with tempfile.TemporaryDirectory() as directory:
        html_file = Path(directory) / "index.html"
        html_file.write_text("<!doctype html><html><head></head><body></body></html>", encoding="utf-8")
        original_files = MODULE.FILES
        original_fetch = MODULE.fetch_validator_result
        original_sleep = MODULE.time.sleep
        try:
            MODULE.FILES = [html_file]
            MODULE.fetch_validator_result = lambda path: {
                "messages": [{"type": "error", "message": "Invalid HTML"}]
            }
            MODULE.time.sleep = lambda seconds: None
            output = io.StringIO()
            with redirect_stdout(output):
                status = MODULE.main()
            assert status == 1, output.getvalue()
            assert "HTML VALIDATION FAIL" in output.getvalue(), output.getvalue()
        finally:
            MODULE.FILES = original_files
            MODULE.fetch_validator_result = original_fetch
            MODULE.time.sleep = original_sleep


if __name__ == "__main__":
    test_primary_rate_limit_falls_back_to_alternate()
    test_primary_and_alternate_outage_falls_back_to_third_checker()
    test_all_online_outages_use_official_local_cli_fallback()
    test_local_cli_runtime_failure_is_not_treated_as_valid_html()
    test_local_cli_malformed_json_is_not_treated_as_valid_html()
    test_local_cli_timeout_is_not_treated_as_valid_html()
    test_non_retryable_http_error_fails_without_fallback()
    test_removed_preferred_source_marker_is_reported_as_an_html_error()
    test_main_reports_validator_outage_as_infrastructure_status()
    test_main_keeps_real_html_errors_fatal()
    print("Nu HTML Checker online failover regression: PASS")
