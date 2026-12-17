import os

LINE = """I didn't vanish — I saw that sideways rain, remembered I'm basically a fancy napkin on a stick, and chose early retirement behind your couch."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
