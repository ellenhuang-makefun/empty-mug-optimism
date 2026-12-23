import os
parts = []
parts.append("3pm. ")
parts.append("You've lifted me ")
parts.append("four times ")
parts.append("hoping I'd ")
parts.append("refilled myself. ")
parts.append("I admire ")
parts.append("the optimism. ")
parts.append("Kitchen. Now.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
