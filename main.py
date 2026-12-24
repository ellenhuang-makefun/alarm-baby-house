import os

parts = []
parts.append("Sorry, the baby finally ")
parts.append("fell asleep at 5:50. ")
parts.append("At 6:30, we both knew ")
parts.append("who runs this house.")

entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
