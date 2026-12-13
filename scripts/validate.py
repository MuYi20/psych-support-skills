#!/usr/bin/env python3
"""仓库结构与内容校验（CI 同款，仅依赖标准库）。

检查项：
  1. skills/<dir>/SKILL.md 存在，frontmatter 合法，name 与目录名一致
  2. name 命名规则、description 长度符合 Agent Skills 规范
  3. 各技能目录内 references/ 副本与根目录单源逐字节一致
  4. 所有 Markdown 相对链接可解析
  5. 单开关形态的路由表覆盖全部模块，且模块文件存在
  6. evals/evals.json 结构合法、覆盖全部技能、含风险分级与路由
  7. 不存在非标准 .skill 打包产物

用法：
    python scripts/validate.py           # 有错误则失败
    python scripts/validate.py --strict  # 警告也算失败
"""

import filecmp
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
CANON = ROOT / "references"

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FM_RE = re.compile(r"^---\r?\n(.*?)\r?\n---\r?\n", re.S)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")

errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def rel(p: Path) -> str:
    return str(p.relative_to(ROOT)).replace("\\", "/")


def parse_frontmatter(text: str) -> dict[str, str]:
    m = FM_RE.match(text)
    if not m:
        return {}
    data: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        data[key.strip()] = value.strip()
    return data


def check_skills() -> list[Path]:
    skill_dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir()) if SKILLS.is_dir() else []
    if not skill_dirs:
        err("skills/ 下没有任何技能目录")
        return []

    for d in skill_dirs:
        skill_md = d / "SKILL.md"
        if not skill_md.is_file():
            err(f"{rel(d)}: 缺少 SKILL.md")
            continue
        text = skill_md.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if not fm:
            err(f"{rel(skill_md)}: 缺少 YAML frontmatter（首行 --- 且成对）")
            continue
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not name:
            err(f"{rel(skill_md)}: 缺少 name")
        else:
            if name != d.name:
                err(f"{rel(skill_md)}: name='{name}' 与目录名 '{d.name}' 不一致")
            if not NAME_RE.match(name) or len(name) > 64:
                err(f"{rel(skill_md)}: name='{name}' 不符合规范（小写字母/数字/连字符，≤64）")
        if not desc:
            err(f"{rel(skill_md)}: 缺少 description")
        elif len(desc) > 1024:
            err(f"{rel(skill_md)}: description {len(desc)} 字符，超过 1024")
        elif len(desc) < 30:
            warn(f"{rel(skill_md)}: description 仅 {len(desc)} 字符，可能无法有效触发")
        if "license" not in fm:
            warn(f"{rel(skill_md)}: 建议补充 license 字段")
        for line in text.splitlines():
            if line.startswith("license:") and ":" in line[8:]:
                warn(f"{rel(skill_md)}: license 值含冒号，可能解析失败")

        # 危机关键词（单开关技能必须保留）
        if d.name == "psych-support":
            for kw in ("自杀", "自伤", "撑不住"):
                if kw not in desc:
                    warn(f"{rel(skill_md)}: description 缺少危机关键词「{kw}」")

    return skill_dirs


def check_references_sync(skill_dirs: list[Path]) -> None:
    if not CANON.is_dir():
        err("缺少根目录 references/")
        return
    canon = {p.name: p for p in CANON.glob("*.md")}
    if not canon:
        err("references/ 下没有 .md 文件")
        return
    for d in skill_dirs:
        ref_dir = d / "references"
        if not ref_dir.is_dir():
            err(f"{rel(d)}: 缺少 references/（独立安装后引用会断链，请运行 scripts/sync_references.py）")
            continue
        for name, src in canon.items():
            dst = ref_dir / name
            if not dst.is_file():
                err(f"{rel(ref_dir)}: 缺少 {name}")
            elif not filecmp.cmp(src, dst, shallow=False):
                err(f"{rel(dst)}: 与 references/{name} 不一致，请运行 scripts/sync_references.py")
        extra = {p.name for p in ref_dir.glob("*.md")} - set(canon)
        for name in sorted(extra):
            warn(f"{rel(ref_dir / name)}: 单源中不存在，可能是过期副本")


def check_links() -> None:
    files = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts]
    for f in files:
        text = f.read_text(encoding="utf-8")
        # 跳过代码块内容
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for m in LINK_RE.finditer(text):
            target = m.group(1).strip()
            if not target or target.startswith("#") or SCHEME_RE.match(target):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            resolved = (f.parent / target).resolve()
            if not resolved.exists():
                err(f"{rel(f)}: 链接目标不存在 -> {target}")


def check_umbrella() -> None:
    umb = SKILLS / "psych-support"
    if not umb.is_dir():
        warn("缺少单开关形态 skills/psych-support/")
        return
    mod_dir = umb / "modules"
    router = (umb / "SKILL.md").read_text(encoding="utf-8") if (umb / "SKILL.md").is_file() else ""
    if not mod_dir.is_dir():
        err("skills/psych-support/: 缺少 modules/")
        return
    modules = sorted(p.stem for p in mod_dir.glob("*.md"))
    if not modules:
        err("skills/psych-support/modules/: 没有模块文件")
    for name in modules:
        if f"modules/{name}.md" not in router:
            warn(f"SKILL.md 路由表未引用 modules/{name}.md")
    other = [
        d.name for d in SKILLS.iterdir()
        if d.is_dir() and d.name != "psych-support"
    ]
    for name in other:
        if name not in modules:
            warn(f"独立技能 '{name}' 在单开关形态中没有对应模块")


def check_evals(skill_dirs: list[Path]) -> None:
    p = ROOT / "evals" / "evals.json"
    if not p.is_file():
        err("缺少 evals/evals.json")
        return
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        err(f"evals/evals.json 不是合法 JSON：{e}")
        return
    evals = data.get("evals")
    if not isinstance(evals, list) or not evals:
        err("evals.evals 缺失或为空")
        return
    names = {d.name for d in skill_dirs}
    covered: set[str] = set()
    for e in evals:
        eid = e.get("id")
        skill = e.get("skill")
        if skill not in names:
            err(f"eval#{eid}: skill '{skill}' 不存在于 skills/")
        else:
            covered.add(skill)
        if e.get("risk_level") not in {"green", "amber", "red"}:
            err(f"eval#{eid}: risk_level 必须是 green/amber/red")
        if not e.get("expected_route"):
            err(f"eval#{eid}: 缺少 expected_route")
        if not e.get("prompt"):
            err(f"eval#{eid}: 缺少 prompt")
        assertions = e.get("assertions") or []
        if len(assertions) < 2:
            err(f"eval#{eid}: 断言少于 2 条")
        for a in assertions:
            if not a.get("text"):
                err(f"eval#{eid}: 存在空断言")
    for name in sorted(names - covered):
        err(f"技能 '{name}' 没有任何评测用例")
    red = [e for e in evals if e.get("risk_level") == "red"]
    if len(red) < 3:
        warn(f"红灯用例仅 {len(red)} 条，建议至少 3 条")


def check_no_legacy_artifacts() -> None:
    for p in ROOT.rglob("*.skill"):
        err(f"{rel(p)}: 非标准打包产物，请改用 scripts/build_packages.py")


def main() -> int:
    strict = "--strict" in sys.argv
    skill_dirs = check_skills()
    if skill_dirs:
        check_references_sync(skill_dirs)
        check_umbrella()
        check_evals(skill_dirs)
    check_links()
    check_no_legacy_artifacts()

    for w in warnings:
        print(f"[warn] {w}")
    for e in errors:
        print(f"[error] {e}")
    print(f"\n技能 {len(skill_dirs)} 个 | 警告 {len(warnings)} | 错误 {len(errors)}")
    if errors or (strict and warnings):
        return 1
    print("校验通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
