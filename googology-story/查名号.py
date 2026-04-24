# -*- coding: utf-8 -*-
"""查询《大数对决》书中名号对应的描述。

新结构：每个名号对应一个 dict，含 "口传"（师父白话）和 "旁白"（作者补白）两段。

用法：
    python 查名号.py <名号>                  打印两段
    python 查名号.py <名号> --口传           只打印口传
    python 查名号.py <名号> --旁白           只打印旁白
    python 查名号.py --list                  列出所有名号
    python 查名号.py --search <关键字>       在两段描述中模糊搜索

示例：
    python 查名号.py 罔川镜折
    python 查名号.py 罔川镜折 --口传
    python 查名号.py --search 折术
"""

import json
import sys
from pathlib import Path
from typing import Optional

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

DATA_FILE = Path(__file__).parent / "名号描述.json"


def load() -> dict:
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)


def fmt(name: str, entry, mode: Optional[str] = None) -> str:
    if isinstance(entry, str):
        return f"【{name}】\n{entry}"
    parts = [f"【{name}】"]
    if mode in (None, "口传") and "口传" in entry:
        parts.append("〔口传〕\n" + entry["口传"])
    if mode in (None, "旁白") and "旁白" in entry:
        parts.append("〔旁白〕\n" + entry["旁白"])
    return "\n\n".join(parts)


def entry_text(entry) -> str:
    if isinstance(entry, str):
        return entry
    return " ".join(str(v) for v in entry.values())


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1

    data = load()
    args = sys.argv[1:]

    if args[0] in ("--list", "-l"):
        for name in data:
            print(name)
        return 0

    if args[0] in ("--search", "-s"):
        if len(args) < 2:
            print("用法：python 查名号.py --search <关键字>", file=sys.stderr)
            return 1
        kw = args[1].lower()
        hits = [
            (name, entry)
            for name, entry in data.items()
            if kw in name.lower() or kw in entry_text(entry).lower()
        ]
        if not hits:
            print(f"未找到含 '{args[1]}' 的条目。", file=sys.stderr)
            return 1
        for name, entry in hits:
            print(fmt(name, entry))
            print()
        return 0

    name = args[0]
    mode = None
    for flag in args[1:]:
        if flag in ("--口传", "--kouchuan"):
            mode = "口传"
        elif flag in ("--旁白", "--pangbai"):
            mode = "旁白"

    if name in data:
        print(fmt(name, data[name], mode))
        return 0

    candidates = [n for n in data if name in n or n in name]
    if candidates:
        print(f"未找到精确匹配 '{name}'，相近候选：", file=sys.stderr)
        for n in candidates:
            print(f"  - {n}", file=sys.stderr)
    else:
        print(f"未找到名号 '{name}'。用 --list 查看全部。", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
