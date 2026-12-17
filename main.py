import os

ENTRY = "I didn't keep you asleep; I was negotiating with your alarm, and it accepted three snoozes and a puddle of drool."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
