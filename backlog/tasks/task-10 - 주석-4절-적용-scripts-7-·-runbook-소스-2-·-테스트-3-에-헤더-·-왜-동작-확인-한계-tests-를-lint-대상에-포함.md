---
id: TASK-10
title: >-
  주석 4절 적용: scripts 7 · runbook 소스 2 · 테스트 3 에 헤더 · [왜] [동작] [확인] [한계], tests/ 를
  lint 대상에 포함
status: In Progress
assignee: []
created_date: '2026-12-04T06:28:00Z'
updated_date: '2026-12-04T06:35:00Z'
labels:
  - docs
  - format
dependencies: []
documentation:
  - https://github.com/coralstay/source-header/blob/main/README.md
  - >-
    /Users/flynn_macpro/githubs/dev-tools/source-header/backlog/decisions/decision-1
    - 모든-소스-·-테스트-파일은-헤더-바로-아래에-왜-·-동작-·-확인-·-한계-4절을-둔다.md
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
## 배경
유저(2026-11-30 · 12-04): 모든 소스 · 테스트 파일에 네 가지(왜 · 동작 · 확인 · 한계)를 주석으로, 저장소마다 카드 한 장. 규칙: source-header decision-1 · TASK-44. 다섯 번째 저장소 upkeep.
2026-12-04 이 저장소 source-header lint: Q001 7(scripts/*.sh · identity/*.sh), H001 2(runbooks/secretive-short-read 의 secretive_short_read_repro.py · framing_demo.c — 헤더 자체가 없음). .source-header.json 이 scripts/** · runbooks/** 만 포함해 tests/test_*.py 3개는 lint 대상이 아니다 — decision-1 은 테스트도 대상이다.
source-header DRAFT-11(upkeep runbook 소스 헤더 · 표식)은 upkeep 파일이라 이 카드가 대신한다.

## 비즈니스 규칙
- B1 (AC #1) 4절은 근거가 있는 사실만. 근거가 없으면 '[확인] 미검증 — <이유>', '[한계] 알려진 한계 없음(날짜 기준)'
- B2 (AC #2) 주석 · 설정만 바꾼다 — 코드 줄은 그대로이고 테스트 결과가 같다

## 하지 않는 것
sh → py 전환(decision-26, 별도 카드), 동작 변경, md 파일
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 scripts 7 · runbook 소스 2(헤더 새로 넣음) · tests 3 · 새 검사 테스트가 모두 헤더 + 4절을 갖고, .source-header.json 이 tests/** 를 포함하며 'source-header lint --strict' 가 exit 0 이다(B1)
- [x] #2 주석 · 설정만 바뀌었다: py 는 ast.dump, sh · c 는 주석 · 빈 줄 뺀 줄이 기준 커밋과 같고 shellcheck · dash -n 통과, pytest 결과가 기준과 같다(B2)
- [x] #3 4절 적용을 검사하는 테스트가 tests/ 에 있다(scripts · runbooks · tests 파일의 헤더 · 4절, <ID>#n · #Bk 표식)
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 pytest 기준 · 변경 후 결과와 source-header lint --strict 출력을 Notes 에 첨부
- [x] #2 '미검증' · '알려진 한계 없음'으로 적은 파일 목록을 Notes 에 남긴다
<!-- DOD:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
### Subjective
유저: 모든 파일에 왜 · 동작 · 확인 · 한계 주석, 저장소마다 카드 한 장. 다섯 번째 저장소 upkeep.

### Objective
- lint: Q001 7(scripts), H001 2(runbook .py · .c), tests 3 은 lint 대상 밖(.source-header.json include 가 scripts · runbooks 뿐)
- testFirst: scripts/** 편집 전 다음 AC 표식이 tests/test_* 에 있어야 한다 — 검사 테스트를 먼저 둔다
- 테스트: pytest tests(30 passed, 2026-11-29 건강 점검)
- 근거: 각 스크립트 헤더 뒤 설명 · 카드(TASK-1~9 · 19 · 20, archive) · runbooks README · NOTES · troubleshooting-1

### Assessment
앞 저장소들과 같은 방식. runbook 두 파일은 헤더부터 넣는다(source-header init 이 git 에서 날짜 · 작성자 유도). .c 는 // 접두사.

### Plan
1. 기준 pytest 결과 저장.
2. 검사 테스트(tests/test_four_sections.py) 먼저 — 실패 확인.
3. .source-header.json 에 tests/** 포함, runbook 두 파일 헤더(init), 12개 파일 4절.
4. lint --strict · 코드 비교 · shellcheck · dash -n · pytest → 커밋 → Notes → Done → PR.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
구현: 132ce45(검사 테스트 먼저 — 3 failed 확인) → 'docs(TASK-10)' 커밋(12개 파일 헤더 · 4절, .source-header.json include 에 tests/**).
검증 2026-12-04:
- 코드 무변경: 기준 60c4dda 대비 주석 · 빈 줄 뺀 줄 비교(py 는 ast.dump) 12개 모두 같음
- shellcheck -s sh 경고 수 7개 스크립트 모두 불변, dash -n 통과, framing_demo.c cc -Wall -Wextra -O2 경고 없음
- pytest tests: 기준 30 passed / 변경 후 33 passed(새 검사 테스트 3개 포함, 이 기록을 쓰기 전엔 카드 확인 1개만 실패)
- source-header lint --strict(이 저장소) exit 0 — Q001 7 · H001 2 → 0
'[확인] 미검증'으로 적은 파일: scripts/archive-transfer.sh · identity/apply-identity.sh · identity/migrate-ai-keys.sh · identity/protect-vm-key.sh · reinit-preview.sh · reinit.sh(자동 테스트 없음, 실사용 근거 적음), runbooks/secretive-short-read/secretive_short_read_repro.py · framing_demo.c. '알려진 한계 없음': 없음.
source-header DRAFT-11(upkeep runbook 헤더 · 표식)은 이 카드가 대신했다 — source-header 쪽 draft 는 다음 source-header 카드 때 보관한다.

정정: 변경 후 pytest 는 34 passed(기존 30 + 새 검사 테스트 4개 — 커버리지 보충 1개 포함). 위 '33 passed' 는 이 기록을 쓰기 전 카드 확인 테스트 1개가 실패하던 때의 수.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
upkeep 의 스크립트 7개 · runbook 소스 2개(헤더부터 넣음) · 테스트 3개에 헤더 바로 아래 [왜] [동작] [확인] [한계] 4절을 달고, tests/ 를 source-header 대상에 넣었다. 자동 테스트가 없는 운영 스크립트와 runbook 은 '미검증'에 실사용 근거를 적었다. 4절 존재 · 순서는 tests/test_four_sections.py 로 고정했다. 코드 무변경, pytest 30 → 33(새 테스트 포함 전부 통과), lint --strict 0.
<!-- SECTION:FINAL_SUMMARY:END -->
