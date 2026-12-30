import json, re

src = "sunrise1_500.tmj"
dst = "sunrise1_500_2.tmj"

with open(src, "r", encoding="utf-8") as f:
    tmj = json.load(f)

layer = tmj["layers"][0]
old_w = layer["width"]
new_w = 650
data = layer["data"]

rows = [data[i:i + old_w] for i in range(0, len(data), old_w)]
new_data = [val for row in rows for val in (row * (new_w // old_w + 1))[:new_w]]

layer["data"] = new_data
layer["width"] = new_w
tmj["width"] = new_w

text = json.dumps(tmj, indent=1)
formatted_rows = ",\n".join(
    "  " + ", ".join(map(str, new_data[i:i + new_w]))
    for i in range(0, len(new_data), new_w)
)
text = re.sub(r'("data"\s*:\s*\[)[^\]]*(\])', rf'\1\n{formatted_rows}\n \2', text, count=1)

with open(dst, "w", encoding="utf-8") as f:
    f.write(text)