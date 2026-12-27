"""Night Shift, Cocoa in Flipper

One wordless image: a penguin in nightcap and scarf on night shift at a tiny lighthouse, cocoa in flipper, lamp beam guiding two sleepy boats.
Gate: /output/entry.png whole PNG, 1024x1024, at most 1 MiB.
"""
import os, struct
here = os.path.dirname(os.path.abspath(__file__))
data = open(os.path.join(here, "entry.png"), "rb").read()
assert data[:8] == b"\x89PNG\r\n\x1a\n", "not PNG"
width, height = struct.unpack(">II", data[16:24])
assert (width, height) == (1024, 1024), (width, height)
assert len(data) <= 1048576, len(data)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.png"), "wb") as f:
    f.write(data)
print("entry.png", len(data), "bytes")
