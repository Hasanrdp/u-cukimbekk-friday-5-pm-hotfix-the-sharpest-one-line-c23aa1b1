"""Friday 5 PM hotfix commit line.

Writes exactly one line — the git commit subject for a Friday 5 PM
production hotfix — to /output/entry.txt. Stdlib only, deterministic.
"""
import hashlib
import os

LINE = "hotfix: revert Friday deploy, checkout is back"
EXPECTED_BYTES = 46
EXPECTED_SHA256 = "c0593a72cee1b43cb45f087bd65a8e91853c6064b10b9bb606932dfd3deb3c03"


def main():
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit("bad length: %d" % len(data))
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("bad sha256")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("read-back mismatch")
    print("wrote /output/entry.txt (%d bytes)" % len(written))


if __name__ == "__main__":
    main()
