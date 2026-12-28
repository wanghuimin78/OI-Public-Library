"""Build the USACO directory index from filenames, without opening test files."""
import argparse
from pathlib import Path
import re
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
DATA = Path("USACO/USACO全部测试数据")
INDEX = ROOT / "USACO-INDEX.md"


def inspect_names(files):
    inputs, outputs = set(), set()
    for name in files:
        txt = re.fullmatch(r"(input|output)([0-9]+)\.txt", name)
        old = re.fullmatch(r"(.+)\.(in|ou)([0-9]+)", name)
        if txt:
            side, number = txt.groups()
            pair = (f"input{number}.txt", f"output{number}.txt")
        elif old:
            prefix, side, number = old.groups()
            pair = (f"{prefix}.in{number}", f"{prefix}.ou{number}")
        else:
            continue
        (inputs if side in ("input", "in") else outputs).add(pair)

    missing = [out for _, out in inputs - outputs] + [inp for inp, _ in outputs - inputs]
    missing.sort(key=lambda s: (int(re.findall(r"[0-9]+", s)[-1]), s))
    formats = []
    if any(a.endswith(".txt") for a, _ in inputs | outputs):
        formats.append("TXT")
    if any(not a.endswith(".txt") for a, _ in inputs | outputs):
        formats.append("旧式")
    return len(inputs & outputs), " + ".join(formats) or "其他", missing


def render(folders):
    if not folders:
        raise ValueError("No problem directories found")
    rows, total, ready, complete_pairs = [], 0, 0, 0
    for name, files in sorted(folders.items()):
        count, style, missing = inspect_names(files)
        total += count
        if missing:
            state = "缺 " + "、".join(f"`{s}`" for s in missing)
        elif count:
            ready += 1
            complete_pairs += count
            state = "已配对"
        else:
            state = "未识别"
        path = quote((DATA / name).as_posix())
        rows.append(f"| [{name}]({path}/) | {style} | {count} | {state} |")
    intro = f"""[资料库首页](README.md) · [原始目录]({quote(DATA.as_posix())}/)

# USACO 训练数据索引

**{len(rows)} 个题目目录 · {total} 对同编号文件**。其中 {ready} 个目录的已识别文件全部配对，共 {complete_pairs} 组。其余目录见表中标注，仍可单独使用已配对的文件。

用浏览器查找题名。历史目录可能有重复题号，请以题名为准。这里只检查文件名，不校验答案内容和数据范围，也不展开压缩包。部分题目还需要词典等附加文件。

## 选一题在本地自测

1. 打开题目目录，将该题的输入和答案保存到本地 `cases` 文件夹。请保留原文件名。
2. 下载 [sample-lab](https://github.com/wanghuimin78/sample-lab#readme)，进入该工具根目录，将 `cases` 放在这里，准备好你自己用标准输入输出编写的解法。
3. 在文件已配对时执行下面的命令。只运行可信的本地程序，不必运行目录中的旧脚本。

```bash
g++ -std=c++17 -O2 solution.cpp -o solution.exe
python -B sample_lab.py --usaco cases -- ./solution.exe
```

**TXT** 使用 `input1.txt` 与 `output1.txt`，**旧式** 使用 `gift1.in1` 与 `gift1.ou1` 这样的同前缀文件。遇到缺配时，改用单组命令，例如 `python -B sample_lab.py cases/input1.txt cases/output1.txt -- ./solution.exe`。

## 按原始目录查找

| 题目目录 | 格式 | 已配对 | 文件名检查 |
| --- | --- | ---: | --- |
"""
    return intro + "\n".join(rows) + "\n\n由 [索引脚本](tools/usaco_index.py) 生成。恢复完整目录后，在仓库根目录运行 `python tools/usaco_index.py` 更新。\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check without writing")
    args = parser.parse_args()
    folders = {p.name: [f.name for f in p.iterdir() if f.is_file()]
               for p in (ROOT / DATA).iterdir() if p.is_dir()}
    result = render(folders)
    if args.check:
        if not INDEX.exists() or result != INDEX.read_text(encoding="utf8"):
            raise SystemExit("USACO-INDEX.md is out of date")
    else:
        INDEX.write_text(result, encoding="utf8", newline="\n")


if __name__ == "__main__":
    main()
