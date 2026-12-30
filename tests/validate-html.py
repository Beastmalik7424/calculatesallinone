import json
import os
import subprocess
import sys
from pathlib import Path

FILES = [
    Path("public/index.html"),
    Path("public/404.html"),
    Path("public/ar/index.html"),
    Path("public/es/index.html"),
    Path("public/fr/index.html"),
    Path("public/about/index.html"),
    Path("public/contact/index.html"),
    Path("public/discount-calculator/index.html"),
    Path("public/editorial-policy/index.html"),
    Path("public/health/index.html"),
    Path("public/calorie-calculator/index.html"),
    Path("public/percentage-difference-calculator/index.html"),
    Path("public/ratio-calculator/index.html"),
]
ENDPOINT = "https://validator.w3.org/nu/?out=json"
ALTERNATE_ENDPOINT = "https://html5.validator.nu/?out=json"
THIRD_ENDPOINT = "https://validator.unl.edu/?out=json"
VALIDATOR_ENDPOINTS = (ENDPOINT, ALTERNATE_ENDPOINT, THIRD_ENDPOINT)
REQUEST_TIMEOUT_SECONDS = 15
REQUEST_INTERVAL_SECONDS = 5
RETRYABLE_HTTP_CODES = {307, 308, 429, 500, 502, 503, 504}
VNU_BINARY = os.environ.get("VNU_BINARY")


def fetch_validator_result(path, opener=None, offline_runner=None, binary_path=None):
    """Try three independent online Nu checker instances, failing over on transient outages."""
    open_url = opener or urllib.request.urlopen
    last_error = None
    for index, endpoint in enumerate(VALIDATOR_ENDPOINTS):
        request = urllib.request.Request(
            endpoint,
            data=path.read_bytes(),
            headers={
                "Content-Type": "text/html; charset=utf-8",
                "User-Agent": "CalculateAllInOne-SEO-Validation/1.0",
            },
            method="POST",
        )
        try:
            with open_url(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            if exc.code not in RETRYABLE_HTTP_CODES:
                raise
            last_error = exc
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            last_error = exc
        if index < len(VALIDATOR_ENDPOINTS) - 1:
            print(
                f"HTML VALIDATION FALLBACK {path}: {endpoint} returned {last_error}; "
                f"trying independent checker {VALIDATOR_ENDPOINTS[index + 1]}"
            )
    print(
        f"HTML VALIDATION OFFLINE FALLBACK {path}: all online Nu HTML Checker "
        f"instances failed ({last_error}); using the pinned local Nu CLI"
    )
    return run_offline_validator(path, binary_path=binary_path or VNU_BINARY, runner=offline_runner)


def run_offline_validator(path, binary_path=None, runner=None):
    """Run the pinned official Nu CLI and parse its JSON even when document errors exit 1."""
    executable = binary_path or VNU_BINARY
    if not executable:
        raise RuntimeError("VNU_BINARY is not configured; offline Nu HTML Checker is unavailable")
    run = runner or subprocess.run
    command = [str(executable), "--format", "json", "--stdout", str(path)]
    try:
        completed = run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
            timeout=120,
        )
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError("pinned Nu HTML Checker CLI exceeded the 120-second timeout") from exc
    except OSError as exc:
        raise RuntimeError(f"could not execute pinned Nu HTML Checker CLI: {exc}") from exc

    if completed.returncode not in (0, 1):
        detail = (completed.stderr or completed.stdout or "").strip()
        raise RuntimeError(
            f"pinned Nu HTML Checker CLI execution failed with exit "
            f"{completed.returncode}: {detail[:1000]}"
        )
    try:
        result = json.loads(completed.stdout)
    except (TypeError, json.JSONDecodeError) as exc:
        detail = (completed.stderr or completed.stdout or "").strip()
        raise RuntimeError(
            f"pinned Nu HTML Checker CLI returned invalid JSON: {detail[:1000]}"
        ) from exc
    if not isinstance(result, dict) or not isinstance(result.get("messages"), list):
        raise RuntimeError("pinned Nu HTML Checker CLI returned an unexpected JSON structure")
    if completed.returncode == 1 and not html_errors(result["messages"]):
        raise RuntimeError(
            "pinned Nu HTML Checker CLI exited 1 without reporting an HTML error"
        )
    return result


def html_errors(messages):
    """Return every Nu Checker error or fatal diagnostic without vendor-specific exceptions."""
    return [message for message in messages if message.get("type") in ("error", "fatal")]


def run_offline_validator(path, binary_path=None, runner=None):
    """Run the pinned official Nu CLI and parse its JSON even when document errors exit 1."""
    executable = binary_path or VNU_BINARY
    if not executable:
        raise RuntimeError("VNU_BINARY is not configured; offline Nu HTML Checker is unavailable")
    run = runner or subprocess.run
    command = [str(executable), "--format", "json", "--stdout", str(path)]
    try:
        completed = run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
            timeout=120,
        )
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError("pinned Nu HTML Checker CLI exceeded the 120-second timeout") from exc
    except OSError as exc:
        raise RuntimeError(f"could not execute pinned Nu HTML Checker CLI: {exc}") from exc

    if completed.returncode not in (0, 1):
        detail = (completed.stderr or completed.stdout or "").strip()
        raise RuntimeError(
            f"pinned Nu HTML Checker CLI execution failed with exit "
            f"{completed.returncode}: {detail[:1000]}"
        )
    try:
        result = json.loads(completed.stdout)
    except (TypeError, json.JSONDecodeError) as exc:
        detail = (completed.stderr or completed.stdout or "").strip()
        raise RuntimeError(
            f"pinned Nu HTML Checker CLI returned invalid JSON: {detail[:1000]}"
        ) from exc
    if not isinstance(result, dict) or not isinstance(result.get("messages"), list):
        raise RuntimeError("pinned Nu HTML Checker CLI returned an unexpected JSON structure")
    if completed.returncode == 1 and not html_errors(result["messages"]):
        raise RuntimeError(
            "pinned Nu HTML Checker CLI exited 1 without reporting an HTML error"
        )
    return result


def html_errors(messages):
    """Return every Nu Checker error or fatal diagnostic without vendor-specific exceptions."""
    return [message for message in messages if message.get("type") in ("error", "fatal")]


def main():
    failed = False
    infrastructure_unavailable = False
    for path in FILES:
        if not path.is_file():
            print(f"HTML VALIDATION FAIL {path}: file missing")
            failed = True
            continue
        try:
            result = run_offline_validator(path)
        except RuntimeError as exc:
            print(f"HTML VALIDATION INFRASTRUCTURE UNAVAILABLE {path}: {exc}")
            infrastructure_unavailable = True
            continue

        messages = result["messages"]
        errors = html_errors(messages)
        warnings = [
            message for message in messages
            if message.get("type") == "info" and message.get("subType") == "warning"
        ]
        if errors:
            print(
                f"HTML VALIDATION FAIL {path}: "
                f"{len(errors)} errors, {len(warnings)} warnings"
            )
            for item in errors:
                line = item.get("lastLine", item.get("firstLine", "?"))
                col = item.get("lastColumn", item.get("firstColumn", "?"))
                print(
                    f"  line {line}, col {col}: "
                    f"{item.get('message', 'Unspecified HTML error')}"
                )
            failed = True
        else:
            print(
                f"HTML VALIDATION PASS {path}: "
                f"0 errors, {len(warnings)} warnings"
            )

    if failed:
        print("Nu HTML Checker: FAIL (HTML validation errors or missing files)")
        return 1
    if infrastructure_unavailable:
        print("Nu HTML Checker: UNAVAILABLE (local CLI execution or output failed)")
        return 2
    print(f"Nu HTML Checker: PASS ({len(FILES)} files, zero errors)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
