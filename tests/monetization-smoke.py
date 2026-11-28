import os
import tempfile
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build

original_out = build.OUT
original_client = build.ADSENSE_CLIENT
original_slot = build.ADSENSE_SLOT
original_consent_ready = build.ADSENSE_CONSENT_READY
original_cmp_verified = build.ADSENSE_CMP_VERIFIED
old_env_client = os.environ.get("ADSENSE_CLIENT")
try:
    with tempfile.TemporaryDirectory() as temp:
        build.OUT = temp
        ads_file = Path(temp) / "ads.txt"

        os.environ["ADSENSE_CLIENT"] = "ca-pub-1234567890123456"
        assert build.write_ads_txt() is True
        content = ads_file.read_text(encoding="utf-8")
        assert content == "google.com, pub-1234567890123456, DIRECT, f08c47fec0942fa0\n"
        assert not content.endswith("\\n"), "ads.txt contains literal backslash-n instead of a line break"

        build.ADSENSE_CLIENT = "ca-pub-1234567890123456"
        build.ADSENSE_SLOT = "1234567890"
        build.ADSENSE_CONSENT_READY = True
        build.ADSENSE_CMP_VERIFIED = True
        assert build.ADSENSE_CMP_INTEGRATION_ACTIVE is False
        assert build.ad_slot() == "", "Ad slots must remain disabled until a real certified CMP/TCF runtime is integrated"
        page_head = build.head("Test", "Description", "/", [], lang="en")
        assert "adsbygoogle.js" not in page_head, "The ad library must not be emitted before a real CMP integration."
        assert "ca-adsense-client" not in page_head
        assert "ca-adsense-slot" not in page_head
        assert "ca-adsense-consent-ready" not in page_head
        assert '<meta name="google-adsense-account" content="ca-pub-1234567890123456">' in page_head

        # Environment variables alone must not activate ads without the code-level CMP integration.
        build.ADSENSE_CMP_INTEGRATION_ACTIVE = False
        assert build.ad_slot() == ""
        build.ADSENSE_SLOT = ""
        assert build.ad_slot() == "", "Ads must stay disabled when no real ad-unit slot is configured"
        build.ADSENSE_SLOT = "1234567890"
        build.ADSENSE_CONSENT_READY = False
        assert build.ad_slot() == "", "Ads must stay disabled until account-side consent setup is confirmed"
        build.ADSENSE_CONSENT_READY = True
        build.ADSENSE_CMP_VERIFIED = False
        assert build.ad_slot() == "", "Ads must stay disabled until the CMP verification gate is confirmed"
        page_head_without_cmp = build.head("Test", "Description", "/", [], lang="en")
        assert "ca-adsense-client" not in page_head_without_cmp

        # Reject malformed, shortened, overlong, or incorrectly prefixed publisher IDs.
        for invalid_client in ("ca-pub-123", "ca-pub-" + "1" * 17, "pub-" + "1" * 16):
            ads_file.unlink(missing_ok=True)
            os.environ["ADSENSE_CLIENT"] = invalid_client
            try:
                build.write_ads_txt()
            except SystemExit:
                pass
            else:
                raise AssertionError("Malformed AdSense publisher ID was accepted: " + invalid_client)
            assert not ads_file.exists(), "Invalid publisher ID must never create ads.txt"

        os.environ.pop("ADSENSE_CLIENT", None)
        build.ADSENSE_CLIENT = ""
        assert build.write_ads_txt() is False
        assert not ads_file.exists(), "ads.txt should not be published without a real publisher ID"
finally:
    build.OUT = original_out
    build.ADSENSE_CLIENT = original_client
    build.ADSENSE_SLOT = original_slot
    build.ADSENSE_CONSENT_READY = original_consent_ready
    build.ADSENSE_CMP_VERIFIED = original_cmp_verified
    if old_env_client is None:
        os.environ.pop("ADSENSE_CLIENT", None)
    else:
        os.environ["ADSENSE_CLIENT"] = old_env_client

print("PASS: AdSense ID/slot gating, ads.txt line format, and disabled-by-default behavior.")
