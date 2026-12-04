# ---
# title: test_four_sections
# description: scripts · runbooks · tests 의 py · sh · c 파일이 헤더 바로 아래 [왜] [동작] [확인] [한계] 4절을 갖는지 검증하는 테스트
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# task: TASK-10
# created_date: '2026-12-04'
# updated_date: '2026-12-04'
# ---
# [왜] 파일을 열어도 왜 만들었고 어디까지 확인됐는지 몰라 카드 · 커밋을 뒤져야 했다(2026-11-30 유저 결정,
#   source-header decision-1). lint Q001 은 기본 경고라, 이 저장소에서 빠지면 바로 드러나게 고정한다.
# [동작] 준비: git ls-files 로 scripts · runbooks · tests 의 py · sh · c 목록 → 실행: 닫는 헤더 줄 다음에 이어지는
#   `<접두사> [이름]` 절을 읽음 → 단언: 4절이 이 순서로 있다. 카드 Notes 의 검증 기록도 본다
# [확인] 이 파일 자체. TASK-10 에서 처음 실패를 본 뒤 4절을 달고 통과(카드 Notes).
# [한계] 4절이 있는지 · 순서만 본다. 코드 줄이 그대로인지는 TASK-10 때 한 번 비교했고(카드 Notes) 고정하지
#   않는다 — 이후의 정상 코드 변경을 막지 않으려고. 내용이 사실인지는 사람이 카드 근거로 확인한다.
# TASK-10: 주석 4절 적용 — scripts · runbook 소스 · 테스트에 [왜] [동작] [확인] [한계]
import glob
import os
import re
import subprocess

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAGS = ["왜", "동작", "확인", "한계"]


def tracked():
    out = subprocess.run(["git", "-C", REPO, "ls-files", "scripts", "runbooks", "tests"],
                         capture_output=True, text=True, check=True).stdout.split()
    return [p for p in out if p.endswith((".py", ".sh", ".c"))]


def prefix_of(path):
    return "//" if path.endswith(".c") else "#"


def sections_after_header(text, prefix):
    """닫는 헤더 줄 다음에 이어지는 `<접두사> [이름]` 절 이름들. 헤더가 없으면 []."""
    lines = text.split("\n")
    start = 1 if lines and lines[0].startswith("#!") else 0
    fence = f"{prefix} ---"
    if start >= len(lines) or lines[start] != fence or fence not in lines[start + 1:]:
        return []
    end = lines.index(fence, start + 1)
    head = re.compile(rf"^{re.escape(prefix)} \[([^\]]+)\]")
    tags = []
    for line in lines[end + 1:]:
        m = head.match(line)
        if m:
            tags.append(m.group(1))
        elif not (tags and line.startswith(prefix + "   ")):
            break
    return tags


def read(rel):
    with open(os.path.join(REPO, rel), encoding="utf-8") as f:
        return f.read()


# == AC/DoD ==


def test_every_file_has_header_and_four_sections():
    """TASK-10#1 TASK-10#B1 TASK-10#3 scripts · runbooks · tests 의 py · sh · c 파일은 헤더 바로 아래 4절을 이 순서로 갖는다."""
    missing = [rel for rel in tracked() if sections_after_header(read(rel), prefix_of(rel))[:4] != TAGS]
    assert missing == []


def test_source_header_config_includes_tests():
    """TASK-10#1 .source-header.json 이 tests/** 를 lint 대상에 넣는다."""
    assert '"tests/**"' in read(".source-header.json")


def test_card_records_the_checks():
    """TASK-10#2 TASK-10#B2 TASK-10#D1 TASK-10#D2 카드 Notes 에 코드 무변경 비교 · pytest · lint 결과와 '미검증' 목록이 있다."""
    card = read(os.path.relpath(glob.glob(os.path.join(REPO, "backlog/tasks/task-10 - *.md"))[0], REPO))
    for phrase in ("코드 무변경", "passed", "lint --strict", "미검증"):
        assert phrase in card, phrase


# == Coverage ==


def test_sections_after_header_edges():
    sh = "#!/bin/sh\n# ---\n# title: x\n# ---\n# [왜] a\n#   b\n# [동작] c\nx=1\n"
    assert sections_after_header(sh, "#") == ["왜", "동작"]
    assert sections_after_header("int main(void) { return 0; }\n", "//") == []
    assert sections_after_header("// ---\n// title: x\n", "//") == []
    assert prefix_of("a.c") == "//" and prefix_of("a.py") == "#"
