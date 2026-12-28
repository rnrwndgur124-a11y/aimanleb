# 꼬마 검객 키우기 공식 사이트 작업 규칙
- 2026-12-23 회장님 지시로 AI만렙에서 게임 공식 사이트로 바꿈. 예전 내용은 aimanleb-archive 브랜치.
- 지우거나 바꾸면 안 되는 것: /kkoma/privacy/ (구글 플레이 심사용 주소), app-ads.txt, ads.txt, CNAME.
- 페이지는 _src/build.py 에서 만든다: python3 _src/build.py . <통계 토큰>. 그림은 /img/.
- 출시되면 build.py 의 STORE 에 구글 플레이 주소를 넣고 소식·자주 묻는 질문의 심사 문구를 고친다.
- 게임에서 확인된 내용만 쓴다. 가짜 순위·다운로드 수·후기·사전예약 수를 쓰지 않는다.
- /play/ 는 게임 웹판(cheoksal 저장소 gh-pages)을 옮긴 것이다. 손으로 고치지 말고 게임이 바뀌면 `python3 _src/play_sync.py <gh-pages 폴더> .` 로 다시 옮긴다. 안내·내려받기 페이지는 /download/.
