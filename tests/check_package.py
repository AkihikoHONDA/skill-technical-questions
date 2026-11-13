#!/usr/bin/env python3
"""Static checks only; this does not run Claude Code or evaluate model output."""
from __future__ import annotations

import re
import sys
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    skill = root / "technical-questions"
    required = [
        root / "README.md",
        root / "CHANGELOG.md",
        root / "Install.ps1",
        skill / "SKILL.md",
        skill / "references" / "review-rubric.md",
        skill / "references" / "goal-alignment.md",
        skill / "references" / "question-patterns.md",
        skill / "references" / "research-basis.md",
        skill / "assets" / "output-template.md",
        root / "tests" / "fixture-presentation.md",
        root / "tests" / "fixture-partial-transcript.md",
        root / "tests" / "fixture-complete-and-untrusted.md",
        root / "tests" / "acceptance-tests.md",
        root / "tests" / "expected-output-example.md",
        root / "tests" / "fixture-workshop.md",
        root / "tests" / "inference-audit-cases.md",
        root / "tests" / "expected-workshop-output.md",
        root / "tests" / "fixture-audience-priority.md",
        root / "tests" / "fixture-goal-alignment.md",
        root / "tests" / "expected-goal-output.md",
        root / "tests" / "goal-alignment-cases.md",
    ]
    errors: list[str] = []
    for path in required:
        if not path.is_file():
            errors.append(f"Missing: {path.relative_to(root)}")
        else:
            try:
                text = path.read_text(encoding="utf-8")
                if not text.strip():
                    errors.append(f"Empty: {path.relative_to(root)}")
                if "\ufffd" in text:
                    errors.append(f"Replacement character: {path.relative_to(root)}")
            except UnicodeError as exc:
                errors.append(f"Invalid UTF-8: {path.relative_to(root)}: {exc}")

    main_path = skill / "SKILL.md"
    if main_path.is_file():
        body = main_path.read_text(encoding="utf-8")
        front = re.match(r"\A---\n(.*?)\n---\n", body, flags=re.DOTALL)
        if front is None:
            errors.append("Missing YAML frontmatter delimiters")
        else:
            metadata = front.group(1)
            for field in ("name", "description", "argument-hint", "disable-model-invocation"):
                if not re.search(rf"^{re.escape(field)}:", metadata, flags=re.MULTILINE):
                    errors.append(f"Missing frontmatter field: {field}")
            if not re.search(r"^name: technical-questions$", metadata, flags=re.MULTILINE):
                errors.append("Skill name differs from directory")
            if not re.search(r"^disable-model-invocation: true$", metadata, flags=re.MULTILINE):
                errors.append("Manual invocation default changed")
            if re.search(r"^(allowed-tools|hooks):", metadata, flags=re.MULTILINE):
                errors.append("Unexpected tool pre-approval or hooks")
        if "version: '1.3.0'" not in body:
            errors.append("Expected skill version 1.3.0")
        for required_text in ("全体で1回", "聴衆への共有価値", "回答から分かること", "出力=標準", "最終目標", "残課題と飛躍", "目標への接続・判断への影響", "goal-alignment.md"): 
            if required_text not in body:
                errors.append(f"Missing v1.3.0 instruction: {required_text}")
        if body.count("$ARGUMENTS") != 1:
            errors.append("Expected exactly one $ARGUMENTS placeholder")
        if len(body.splitlines()) >= 500:
            errors.append("SKILL.md should stay below 500 lines")

    template = (skill / "assets" / "output-template.md").read_text(encoding="utf-8")
    for label in ("最初に添える一言", "分類：", "意図：", "全体テーマとの関係・優先理由：", "目標への接続・判断への影響：", "回答から分かること：", "根拠："):
        if label not in template:
            errors.append(f"Missing output field: {label}")
    for filename in ("expected-output-example.md", "expected-workshop-output.md", "expected-goal-output.md"):
        example = (root / "tests" / filename).read_text(encoding="utf-8")
        if example.count("## 最初に添える一言") != 1:
            errors.append(f"Expected one shared preface in {filename}")
        if example.count("**回答から分かること：**") != 2:
            errors.append(f"Expected two answer-meaning fields in {filename}")

    checked_links = 0
    for path in skill.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
            if re.match(r"^[a-zA-Z]+://", target) or target.startswith("#"):
                continue
            destination = (path.parent / target.split("#", 1)[0]).resolve()
            checked_links += 1
            if not destination.is_relative_to(skill.resolve()):
                errors.append(f"Link escapes skill package: {path.name}: {target}")
            elif not destination.is_file():
                errors.append(f"Broken local link: {path.name}: {target}")

    if errors:
        print("STATIC CHECK FAILED", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"STATIC CHECK PASSED: {len(required)} required files; "
          f"{checked_links} local links; UTF-8; basic frontmatter; "
          f"SKILL.md={len(main_path.read_text(encoding='utf-8').splitlines())} lines.")
    print("Claude Code inference and PowerShell execution were not tested by this script.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
