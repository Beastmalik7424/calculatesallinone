#!/usr/bin/env python3
"""Validate generated HTML with the checksum-pinned official Nu HTML Checker CLI."""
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
VNU_BINARY = os.environ.get("VNU_BINARY")


def html_errors(messages):
    """Return every Nu Checker error or fatal diagnostic."""
    return [message for message in messages if message.get("type") in ("error", "fatal")]


def run_offline_validator(path, binary_path=None, runner=None):
    """Run the pinned official Nu CLI and parse JSON even when document errors exit 1."""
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
