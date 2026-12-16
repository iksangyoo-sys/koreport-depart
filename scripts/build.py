#!/usr/bin/env python3
"""공통 규칙 복사 + 스킬 점검 + 스킬 하나만 올릴 때 쓰는 로컬 zip 생성.

    python scripts/build.py           # 복사·점검·zip(zips/)
    python scripts/build.py --check   # 사본이 원본과 같은지, 점검만 (파일을 바꾸지 않음)

zips/*.zip 은 커밋하지 않는다. 저장소 zip(koreport-depart-main.zip) 안에
들어가면 claude.ai 플러그인 업로드가 중첩 zip으로 거절된다.
스킬 전체를 한 번에 올릴 때는 저장소 zip을 플러그인으로 올린다.
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMON = ROOT / "shared" / "common-rules.md"
SKILLS = ROOT / "skills"
DIST = ROOT / "zips"

TAIL = "보고서 문안 교정은 koreport-revise, 회사 양식 장표는 koreport-skill."
# 공통 규칙 10: 다른 스킬 몫의 작동 문구
FORBIDDEN = ["교정", "첨삭", "고쳐 줘", "다듬어 줘", "리뷰해 줘",
             "PPT로 만들어 줘", "회사 양식으로 작성해 줘"]
# 실습 파일 전용 값이 스킬에 박히지 않게 (공통 규칙 4)
TRAINING_MARKERS = [r"\d\d_(기획|자재|재고|물류|무역|영업|소싱|품질|인사|재무|안전|환경|생산|분석|기술|기계|전기|행정|비서|마케팅|보안|IT)_", r"한누리", r"\[③", r"\[①", r"\[②"]


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fm = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        fm[k.strip()] = v.strip()
    return fm


def check_skill(d: Path, errors: list):
    md = d / "SKILL.md"
    if not md.exists():
        errors.append(f"{d.name}: SKILL.md 없음"); return
    text = md.read_text(encoding="utf-8")
    fm = frontmatter(text)
    if not fm:
        errors.append(f"{d.name}: frontmatter 없음"); return
    if fm.get("name") != d.name:
        errors.append(f"{d.name}: name({fm.get('name')})이 폴더 이름과 다름")
    desc = fm.get("description", "")
    if not desc or len(desc) > 1024:
        errors.append(f"{d.name}: description 비었거나 1024자 초과({len(desc)})")
    if not desc.endswith(TAIL):
        errors.append(f"{d.name}: description 끝 한 줄('{TAIL}') 없음")
    body_desc = desc[: -len(TAIL)] if desc.endswith(TAIL) else desc
    for w in FORBIDDEN:
        if w in body_desc:
            errors.append(f"{d.name}: description에 다른 스킬 작동 문구 '{w}'")
    for pat in TRAINING_MARKERS:
        if re.search(pat, text):
            errors.append(f"{d.name}: 실습 파일 전용 표기 발견 /{pat}/")
    if "references/common-rules.md" not in text:
        errors.append(f"{d.name}: 본문에서 references/common-rules.md를 부르지 않음")


def main():
    check_only = "--check" in sys.argv
    common = COMMON.read_text(encoding="utf-8")
    skills = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    errors = []
    for d in skills:
        check_skill(d, errors)
        dst = d / "references" / "common-rules.md"
        if check_only:
            if not dst.exists() or dst.read_text(encoding="utf-8") != common:
                errors.append(f"{d.name}: references/common-rules.md가 원본과 다름 (build.py 실행 필요)")
        else:
            dst.parent.mkdir(exist_ok=True)
            dst.write_text(common, encoding="utf-8")
    if errors:
        print("\n".join("✗ " + e for e in errors)); sys.exit(1)
    if not check_only:
        DIST.mkdir(exist_ok=True)
        for d in skills:
            z = DIST / f"{d.name}.zip"
            with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
                for f in sorted(d.rglob("*")):
                    if f.is_file():
                        # 고정 시각: 내용이 같으면 zip도 같게 (불필요한 변경 방지)
                        info = zipfile.ZipInfo(f"{d.name}/{f.relative_to(d).as_posix()}", (2026, 1, 1, 0, 0, 0))
                        info.compress_type = zipfile.ZIP_DEFLATED
                        zf.writestr(info, f.read_bytes())
        print(f"zip {len(skills)}개 → {DIST}")
    print(f"✓ 스킬 {len(skills)}개 점검 통과")


if __name__ == "__main__":
    main()
