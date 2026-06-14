from pathlib import Path
import json, re
from bs4 import BeautifulSoup

# 输入：当前脚本同级目录下的文件（直接写文件名即可）
input_path = Path("q")
text = input_path.read_text(encoding="utf-8")

objs = re.findall(r'\{.*?"qNo":null\}', text, re.DOTALL)
letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def clean_html(raw):
    if not raw:
        return ""
    soup = BeautifulSoup(raw, "html.parser")
    return soup.get_text(" ", strip=True)

md_lines = ["# 第六章\n"]

for idx, obj_str in enumerate(objs, 1):
    try:
        q = json.loads(obj_str)
    except Exception:
        continue

    q_type = q.get("type", "")
    stem = clean_html(q.get("stem", ""))
    options = q.get("options", [])
    answer = q.get("answer", [])

    md_lines.append(f"## 第{idx}题")
    md_lines.append(f"**题目：** {stem}\n")

    if options:
        md_lines.append("**选项：**")
        for i, opt in enumerate(options):
            md_lines.append(f"- {letters[i]}. {clean_html(opt)}")
        md_lines.append("")

    ans_text = ""
    if q_type in ["1", "2"] and isinstance(answer, list):
        ans_text = ", ".join(letters[a] for a in answer if isinstance(a, int))
    elif q_type == "4" and isinstance(answer, list) and answer:
        ans_text = "正确" if answer[0] == 1 else "错误"
    elif q_type == "7" and isinstance(answer, list) and answer:
        ans_text = "；".join(map(str, answer[0])) if isinstance(answer[0], list) else str(answer[0])
    else:
        ans_text = str(answer)

    md_lines.append(f"**答案：** {ans_text}\n")
    md_lines.append("---\n")

# 输出：当前脚本同级目录下的第六章.md
output_path = Path("第七章.md")
output_path.write_text("\n".join(md_lines), encoding="utf-8")

print(f"已生成文件: {output_path}")