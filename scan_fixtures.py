"""Static-analysis fixtures that never open a connection or handle external input."""

import re
import ssl


def sample_markup_length() -> int:
    sample = "<p>Fixture</p><script></script>"
    filtered = re.sub(
        r"<script\b[^>]*>.*?</script\b[^>]*>", "", sample, flags=re.IGNORECASE | re.DOTALL
    )
    return len(filtered)


def legacy_tls_protocol_name() -> str:
    return ssl.SSLContext(ssl.PROTOCOL_TLSv1).protocol.name
