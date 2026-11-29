---
id: DRAFT-19
title: Antigravity 전역 규칙에 sh/py 경계 한 줄 — 처음 진입점만 sh, 나머지는 py(decision-26)
status: Draft
assignee: []
created_date: '2026-11-29T09:47:00Z'
labels:
  - agents
  - antigravity
dependencies: []
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
## 배경
2026-11-29 유저 결정: 모든 저장소는 원격으로 받아 처음 실행하는 진입점만 sh, 나머지는 py("안티그래비티도 적용"). dev-toolchain decision-26.
Antigravity 는 매 세션 ~/.gemini/config/rules/coralstay-repo-ownership.md(원본 agents/antigravity-repo-ownership.md, TASK-9)를 받는다. 여기에 이 경계를 알려, Antigravity 담당 저장소의 전환은 Antigravity 가 자기 카드로 하게 한다.

## 범위(안)
- agents/antigravity-repo-ownership.md 에 한 줄: 처음 진입점(install.sh 등)만 sh, 셸이 source 하는 설정 조각은 셸, 생성물(gradlew)은 제외, 나머지 실행 파일은 py(시스템 python3 3.9 · 표준 라이브러리). 자세한 기준은 dev-toolchain decision-26
- 파일 이름을 담당 규칙 전용에서 coralstay 공통 규칙으로 넓힐지, 규칙 파일을 하나 더 둘지는 계획 단계에서 정한다
- 테스트(tests/test_install_antigravity_rules.py)에 문구 검사 추가, 유저가 설치 스크립트를 --force 로 다시 실행

## 하지 않는 것
Antigravity 담당 저장소의 파일을 직접 옮기기(decision-25)
<!-- SECTION:DESCRIPTION:END -->
