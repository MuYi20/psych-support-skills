#!/usr/bin/env python3
"""把根目录 references/ 的单源文件同步到各技能目录。

Agent Skills 的安装单位是目录，目录外的东西不会随安装带走；
因此每个技能目录内都需要一份 references/ 副本。
本脚本负责同步，validate.py 负责校验副本与单源一致。

用法：
    python scripts/sync_references.py
"""

import filecmp
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CANON = ROOT / "references"
SKILLS = ROOT / "skills"


def main() -> int:
    if not CANON.is_dir():
        print(f"缺少单源目录：{CANON}")
        return 1

    canon_files = sorted(p for p in CANON.glob("*.md"))
    if not canon_files:
        print("references/ 下没有 .md 文件")
        return 1

    targets = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    copied = 0
    removed = 0
    for skill in targets:
        dst_dir = skill / "references"
        dst_dir.mkdir(exist_ok=True)
        # 复制/更新
        for f in canon_files:
            dst = dst_dir / f.name
            if dst.exists() and filecmp.cmp(f, dst, shallow=False):
                continue
            shutil.copy2(f, dst)
            copied += 1
        # 删除单源中已不存在的旧副本
        keep = {f.name for f in canon_files}
        for dst in dst_dir.glob("*.md"):
            if dst.name not in keep:
                dst.unlink()
                removed += 1

    print(f"同步完成：{len(targets)} 个技能目录，更新 {copied} 个文件，清理 {removed} 个过期副本")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
