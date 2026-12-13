#!/usr/bin/env python3
"""把 skills/<name>/ 打包成可安装的 zip。

规则（对照主流宿主的安装校验）：
  - zip 根层只有一个目录，且该目录内有 SKILL.md
  - 目录名与 frontmatter name 一致
  - 不含点目录（.git / .claude-plugin 等）与临时文件
同时输出 SHA256SUMS.txt，便于校验下载完整性。

用法：
    python scripts/build_packages.py
产物：dist/<name>.zip、dist/psych-support.zip（与其他单技能包同名规则一致）
"""

import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def build(skill_dir: Path) -> Path:
    name = skill_dir.name
    zpath = DIST / f"{name}.zip"
    if zpath.exists():
        zpath.unlink()
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(skill_dir.rglob("*")):
            if not f.is_file():
                continue
            parts = f.relative_to(skill_dir).parts
            if any(p.startswith(".") for p in parts):
                continue
            if f.name in {"Thumbs.db", "desktop.ini"} or f.suffix == ".pyc":
                continue
            arc = f"{name}/{f.relative_to(skill_dir).as_posix()}"
            z.write(f, arc)
    return zpath


def main() -> int:
    if not SKILLS.is_dir():
        print("缺少 skills/ 目录")
        return 1
    DIST.mkdir(exist_ok=True)
    built = []
    for skill in sorted(p for p in SKILLS.iterdir() if p.is_dir() and (p / "SKILL.md").is_file()):
        z = build(skill)
        built.append(z)
        print(f"built {z.relative_to(ROOT)}  {z.stat().st_size} B")

    sums = DIST / "SHA256SUMS.txt"
    with sums.open("w", encoding="utf-8") as fh:
        for z in built:
            fh.write(f"{sha256(z)}  {z.name}\n")
    print(f"\n{len(built)} 个包已生成，校验和见 dist/SHA256SUMS.txt")

    manifest = {
        "name": "psych-support-skills",
        "version": json.loads((ROOT / "evals" / "evals.json").read_text(encoding="utf-8")).get("version"),
        "packages": [
            {"name": z.stem, "file": z.name, "bytes": z.stat().st_size, "sha256": sha256(z)}
            for z in built
        ],
    }
    (DIST / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
