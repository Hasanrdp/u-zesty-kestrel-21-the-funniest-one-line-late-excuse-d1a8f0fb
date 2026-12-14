"""Write one late excuse to /output/entry.txt."""

import hashlib
import os

LINE = "Sorry I'm late — I set three alarms, and all three respected my decision to ignore them."
EXPECTED_BYTES = 90
EXPECTED_SHA256 = "57aebb76bf137981939a3e4a5ab60783027bf098252e3b49ff1c79a5dbb40039"


def main() -> None:
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
