#!/usr/bin/env python3
"""Regression tests for deterministic offline Nu HTML Checker CLI validation."""
import importlib.util
import io
import subprocess
from contextlib import redirect_stdout
from pathlib import Path

SCRIPT = Path(__file__).with_name("validate-html.py")
SPEC = importlib.util.spec_from_file_location("validate_html", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_local_cli_success_returns_json():
    calls = []

    def runner(command, **kwargs):
        calls.append((command, kwargs))
        return subprocess.CompletedProcess(command, 0, stdout='{"messages":[]}', stderr="")

    result = MODULE.run_offline_validator(SCRIPT, binary_path="/tmp/vnu/bin/vnu", runner=runner)
    assert result == {"messages": []}, result
    assert calls[0][0] == ["/tmp/vnu/bin/vnu", "--format", "json", "--stdout", str(SCRIPT)]
    assert calls[0][1]["timeout"] == 120


def test_local_cli_document_errors_are_preserved_on_exit_one():
    error = {"type": "error", "lastLine": 7, "message": "Invalid HTML"}

    def runner(command, **kwargs):
        return subprocess.CompletedProcess(
            command, 1, stdout='{"messages":[{"type":"error","lastLine":7,"message":"Invalid HTML"}]}', stderr=""
        )

    result = MODULE.run_offline_validator(SCRIPT, binary_path="/tmp/vnu", runner=runner)
    assert MODULE.html_errors(result["messages"]) == [error], result


def test_local_cli_unexpected_exit_code_fails_closed():
    def runner(command, **kwargs):
        return subprocess.CompletedProcess(command, 2, stdout="", stderr="JVM failed")

    try:
        MODULE.run_offline_validator(SCRIPT, binary_path="/tmp/vnu", runner=runner)
    except RuntimeError as exc:
        assert "execution failed with exit 2" in str(exc), exc
    else:
        raise AssertionError("A broken local validator must not pass HTML validation")


def test_local_cli_malformed_json_fails_closed():
    def runner(command, **kwargs):
        return subprocess.CompletedProcess(command, 0, stdout="not-json", stderr="")

    try:
        MODULE.run_offline_validator(SCRIPT, binary_path="/tmp/vnu", runner=runner)
    except RuntimeError as exc:
        assert "invalid JSON" in str(exc), exc
    else:
        raise AssertionError("Malformed validator output must fail closed")


def test_local_cli_unexpected_json_shape_fails_closed():
    def runner(command, **kwargs):
        return subprocess.CompletedProcess(command, 0, stdout='{"messages":null}', stderr="")

    try:
        MODULE.run_offline_validator(SCRIPT, binary_path="/tmp/vnu", runner=runner)
    except RuntimeError as exc:
        assert "unexpected JSON structure" in str(exc), exc
    else:
        raise AssertionError("Unexpected validator JSON must fail closed")


def test_local_cli_timeout_fails_closed():
    def runner(command, **kwargs):
        raise subprocess.TimeoutExpired(command, kwargs["timeout"])

    try:
        MODULE.run_offline_validator(SCRIPT, binary_path="/tmp/vnu", runner=runner)
    except RuntimeError as exc:
        assert "120-second timeout" in str(exc), exc
    else:
        raise AssertionError("A timed-out local validator must fail closed")


def test_missing_binary_fails_closed():
    original_binary = MODULE.VNU_BINARY
    try:
        MODULE.VNU_BINARY = None
        try:
            MODULE.run_offline_validator(SCRIPT, binary_path=None, runner=lambda *a, **k: None)
        except RuntimeError as exc:
            assert "VNU_BINARY is not configured" in str(exc), exc
        else:
            raise AssertionError("Missing local validator must not pass HTML validation")
    finally:
        MODULE.VNU_BINARY = original_binary


def test_html_errors_excludes_warnings():
    error = {"type": "error", "message": "Invalid HTML"}
    fatal = {"type": "fatal", "message": "Fatal parse error"}
    warning = {"type": "info", "subType": "warning", "message": "A warning"}
    assert MODULE.html_errors([error, fatal, warning]) == [error, fatal]


def test_main_keeps_real_html_errors_fatal():
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as directory:
        html_file = Path(directory) / "index.html"
        html_file.write_text("<!doctype html><html><head></head><body></body></html>", encoding="utf-8")
        original_files = MODULE.FILES
        original_validate = MODULE.run_offline_validator
        try:
            MODULE.FILES = [html_file]
            MODULE.run_offline_validator = lambda path: {
                "messages": [{"type": "error", "message": "Invalid HTML"}]
            }
            output = io.StringIO()
            with redirect_stdout(output):
                status = MODULE.main()
            assert status == 1, output.getvalue()
            assert "HTML VALIDATION FAIL" in output.getvalue(), output.getvalue()
        finally:
            MODULE.FILES = original_files
            MODULE.run_offline_validator = original_validate


def test_main_fails_when_local_cli_unavailable():
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as directory:
        html_file = Path(directory) / "index.html"
        html_file.write_text("<!doctype html><html><head></head><body></body></html>", encoding="utf-8")
        original_files = MODULE.FILES
        original_validate = MODULE.run_offline_validator
        try:
            MODULE.FILES = [html_file]
            MODULE.run_offline_validator = lambda path: (_ for _ in ()).throw(
                RuntimeError("local CLI unavailable")
            )
            output = io.StringIO()
            with redirect_stdout(output):
                status = MODULE.main()
            assert status == 2, output.getvalue()
            assert "UNAVAILABLE" in output.getvalue(), output.getvalue()
        finally:
            MODULE.FILES = original_files
            MODULE.run_offline_validator = original_validate


if __name__ == "__main__":
    test_local_cli_success_returns_json()
    test_local_cli_document_errors_are_preserved_on_exit_one()
    test_local_cli_unexpected_exit_code_fails_closed()
    test_local_cli_malformed_json_fails_closed()
    test_local_cli_unexpected_json_shape_fails_closed()
    test_local_cli_timeout_fails_closed()
    test_missing_binary_fails_closed()
    test_html_errors_excludes_warnings()
    test_main_keeps_real_html_errors_fatal()
    test_main_fails_when_local_cli_unavailable()
    print("Nu HTML Checker offline CLI regression: PASS")
