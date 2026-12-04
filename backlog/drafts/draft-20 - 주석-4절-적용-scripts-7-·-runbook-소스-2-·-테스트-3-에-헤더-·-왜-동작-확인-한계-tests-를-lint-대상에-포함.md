---
id: DRAFT-20
title: >-
  주석 4절 적용: scripts 7 · runbook 소스 2 · 테스트 3 에 헤더 · [왜] [동작] [확인] [한계], tests/ 를
  lint 대상에 포함
status: Draft
assignee: []
created_date: '2026-12-04T06:28:00Z'
labels:
  - docs
  - format
dependencies: []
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
