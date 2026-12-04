# 모두의 AI 출시 당일(2026-12-15) 업데이트 절차

목표: 공식 안내가 뜬 뒤 30분 안에 /modu-ai/ 첫머리에 「출시 후 확인된 정보」 표를 띄운다. 확인 안 된 칸은 비워 둔다(「확인 중」으로 보임).

## 확인할 곳 (공식만)
1. 과기정통부 보도자료 · 대한민국 정책브리핑(korea.kr) — 「모두의 AI」 검색
2. 카카오 뉴스룸(kakaocorp.com) — 톡톡박사
3. SK텔레콤 뉴스룸(news.sktelecom.com) — 에이닷올
4. KT 뉴스룸(kt.com) — 이음큐브

## 채울 것 (tools/taaft.py 의 MODU_LIVE)
- checked: 확인한 시각(예: '12월 15일 오전 10시 20분')
- rows: 서비스마다 (이름, 시작 방법, 대상·나이, 무료 범위·한도, 공식 안내 URL)
- 기존 본문의 「출시 때 확인」 문장, FAQ의 출시 시각 답도 함께 고친다.
- 공식 안내에 없는 숫자·조건은 넣지 않는다. 기사만 있고 공식 안내가 없으면 출처를 기사로 밝힌다.

## 배포
1. `python3 tools/taaft.py` → `python3 /home/claude/qa2.py` (problems 늘면 고치고)
2. git commit (Co-Authored-By 두 줄) → pull --rebase → push
3. 1~2분 뒤 aimanleb.com/modu-ai/ 200 확인
4. IndexNow: /modu-ai/, /events/, /kanana-space/, / (aimanleb 탭에서 fetch no-cors, 키 1d14fefa3455845ad39631e57f655adf)
5. 회장님 문서 「출시·마감 당일 올릴 글 ②」를 확인된 내용으로 고쳐 두기(올리기는 회장님)

## 출시 뒤
- /events/ 의 12/15 항목은 지나면 자동으로 「지난 행사」로 간다. /changes/ 에 「출시」 한 줄 추가.
- 30일 뒤(2027-01-14) 검색 노출·내용 가치 검토 → 사용법 상시 페이지로 유지.
