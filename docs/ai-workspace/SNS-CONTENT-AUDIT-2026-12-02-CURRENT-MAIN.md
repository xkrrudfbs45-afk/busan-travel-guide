# SNS 15일 전수점검 — 2026-12-02

- 점검 범위: 2026-12-02~12-16 (15일), Instagram 45 슬롯 / Threads 90 슬롯
- 우선순위: zh-TW → JA → EN
- 범위 밖: Instagram 캠페인은 12/2~12/21(20일)까지, Threads는 더 긴 예약 구간이 존재한다. 이번 점검은 요청된 12/2~12/16만 대상으로 하고 12/17 이후는 제외.
- 원칙: 예약 스케줄, publish-log, LIVE 설정, 외부 게시 및 재발행을 변경하지 않음. 이 문서는 수정 제안만 담는다.

## 1. 게시 상태와 예약 시간

### Instagram
- 12/2~12/16: 45/45 approved 및 verification=verified. 15일 × 3시장.
- 현재 범위 publish-log: 0건. 점검 시각 기준 12/2 슬롯도 아직 게시 예정 시간이 지나지 않았으므로 missed/failed로 분류하지 않는다.
- 12/2 UTC 슬롯: JP 03:00 UTC (12:00 JST), TW 04:00 UTC (12:00 Taipei), US 17:00 UTC. US 슬롯의 현지 timezone은 schedule.json에 명시되지 않아 09:00 Pacific / 12:00 Eastern 중 어느 기준인지 확정할 수 없다.
- publisher는 scheduled time보다 23분 뒤 cron 실행을 사용하고, late-window 안에서 처리하도록 설계돼 있다. 이 지연은 현재 범위의 missed가 아니다.
- 현재 log 누계: 46 published / 2 historical missed / 0 failed. 과거 missed는 403 `Application request limit reached` 기록이며 이번 범위와 분리한다.
- `INSTAGRAM_LIVE` repository variable은 확인하지 않았다. no-log를 실제 게시 또는 dry-run으로 추정하지 않는다.

### Threads
- 12/2~12/16: 90/90 approved. 63개 link-reply, 27개 linkless 대화형 게시.
- 현재 범위 log: 1 published, 89 no-log, 0 current missed, 0 current failed.
- 실제 확인: `d29-jp-1` published, 1회 시도, permalink: https://www.threads.com/@go2busan.jp/post/DgbHF8Xmw-7
- 89 no-log는 게시 시각 전 슬롯 또는 LIVE 설정 미확인 슬롯이다. missed/failed로 추정하지 않는다.
- 현재 log 누계: 135 published / 32 historical missed / 0 failed. 과거 missed 32건은 attempts=0이며 이번 범위와 분리한다.
- `THREADS_LIVE` repository variable은 확인하지 않았다.
- timezone metadata: JP 08:00/20:00 Asia/Tokyo, TW 08:00/20:00 Asia/Taipei, US 08:00/18:00 America/New_York. 12/2 JP 08:00 슬롯은 log에서 실제 게시 확인, TW 08:00 슬롯은 점검 시각 기준 아직 예정.

## 2. 링크, UTM, CTA

### Instagram
- 45/45 locale guide URL 및 `bio_link_url`에 post/date UTM 값이 들어 있다.
- `guide_url` 자체는 UTM이 없고 UTM은 `bio_link_url` 필드에만 있다. publisher script는 profile-link 변경을 수행하지 않으므로 실제 Instagram bio에 해당 UTM URL이 반영됐는지 확인되지 않는다. attribution을 보장하지 않는다.
- 제안: 계정별 bio-link route를 승인된 방식으로 고정하거나, 게시 시간에 맞춰 profile-link를 갱신하는 별도 절차를 마련한다. 이번 PR에서는 변경하지 않는다.

### Threads
- 63/90 link-reply URL은 locale path와 UTM을 갖는다. 27/90은 의도된 linkless 대화형 게시.
- link/UTM 오류는 발견하지 않았다.

## 3. 중복, 주제 편중, 현지화

- Threads 90개 exact text duplicate: 0.
- 45 market/date pair 중 42쌍은 동일 theme label을 공유하지만 오전·저녁의 질문/정보 역할이 달라 문장 중복은 아니다.
- 시장별 주제 차이: 12/7 JP는 Busan Station walk, EN/TW는 North Port shark story. 12/13 JP는 travel-mistakes, EN/TW는 dialect. 의도적 현지화 차이로 유지할 수 있으나 campaign parity가 다른 점은 기록.
- 주제는 겨울 이벤트, 이동, 음식, 웰니스, eSIM, 지역 문화·주민 배려로 분산되어 큰 편중은 없다.
- zh-TW 12/4 돼지국밥 caption의 `蝦醬`은 shrimp paste로 읽힐 수 있다. Korean 새우젓은 `韓式鹽漬蝦` 또는 `醃蝦`로 표현 권고.
- 12/2 Taiwan card 2의 `Secrets of the Deep`은 영어 단독. `深海的秘密 (Secrets of the Deep)`처럼 bilingual title 권고.

## 4. P1 사실 확인·수정 제안

### P1 — 12/3 광복로 Street Festa / Balcony Music 시간
대상 Instagram `ig-dec20-1203-us/jp/tw` 및 해당 Threads winter-event posts.

- schedule: Street Festa 16:00–22:00, Balcony Music 18:00–21:00.
- 최신 Visit Busan 상세 일정: Street Festa 15:00–22:00, Balcony Music 12/12·12/19 17:00–20:00.
- 문화체육관광부 축제 listing은 Street Festa 16:00–21:00로 달리 표기해 Street Festa 시작/종료 시간이 공식 출처끼리 충돌한다.
- 제안: Balcony Music은 17:00–20:00로 수정 제안. Street Festa의 정확한 시간은 주최 확인 전 카드에서 확정 표현을 보류하거나 Visit Busan 상세 페이지와 출처 conflict를 함께 기록한다. 승인된 schedule 변경 없음.

### P1 — 12/7 Bukangi barrier status
대상 Instagram `ig-dec20-1207-us/tw`.

- 현재 copy: barrier removal planned Dec 1, last confirmed sighting Oct 27, whereabouts unknown, may have moved south.
- 12/1 KNN 보도 영상 및 11/28 기사에 따르면 재진입 방지 barrier는 12/1 제거됨. 공식 city release는 이번 점검에서 찾지 못했으므로 news source로 귀속.
- 제안: `Barrier removed on Dec 1. No confirmed sightings since Oct 27; whereabouts unknown. This is not a live sighting report—do not make a special trip.`
- `may have moved south`는 근거가 확인되지 않은 추측이므로 삭제. 카드 5의 “don't visit expecting a sighting”은 유지.

### P1 — 12/8 Christmas Village closed day
대상 Instagram `ig-dec20-1208-us/jp/tw`, Threads `d35-jp-1`, `d35-us-1`, `d34-tw-1`.

- 12/8(화)은 운영일이 아니다. Busan City 안내: 11/26~12/20 목~일, 12/21~25 매일. 일반 평일 16:00–22:00, 주말 11:00–22:00, 24·25일 11:00–22:00.
- card copy `Weekdays 4–10 PM`은 월~수도 운영하는 것처럼 읽힐 수 있다.
- 제안: `Dec 8 is closed; next open Dec 10. Through Dec 20: Thu–Fri 16:00–22:00, Sat–Sun 11:00–22:00; Dec 21–25 daily.` (24·25일 11:00–22:00)
- 당일 방문 권유로 읽히지 않도록 12/8 post를 hold/수정 제안. 예약 변경은 승인 전 금지.

### P1 — 12/10 Taejongdae Danubi visual mismatch
대상 Instagram `ig-dec20-1210-us/jp/tw`.

- copy는 Danubi train suspension을 설명하지만 raw AI art 4·5에는 train이 운행 중인 장면이 들어 있다. 시각적으로 suspension과 충돌.
- 최신 공식 운영 notice는 이번 점검에서 확인하지 못했다. 12/9 publish-preflight에 operator latest notice 재확인.
- 제안: train이 보이는 art 4·5를 shuttle, coastal path, cliff/landscape 중심 이미지로 교체. 현행 운휴 확인 전 “latest”로 단정하지 않고 확인일을 caption에 기록.

### P1 — 12/12 Hamilton expired card
대상 Instagram `ig-dec20-1212-us/jp/tw`.

- card 5 `Nutcracker · Dec 4`는 게시일 12/12에 이미 지난 일정.
- Dream Theatre 공식 notice: Hamilton 부산 공연 12/17~2027/1/16.
- 제안: card 5를 `Hamilton opens Dec 17`로 교체. 다른 공연 일정은 재확인하지 않은 채 추가하지 않는다.

### P1 — 12/16 Gamcheon image mismatch
대상 Instagram `ig-dec20-1216-us/jp/tw`.

- raw AI art set은 bridge, coastal skyline, waterfront village를 강조해 Gamcheon Culture Village의 좁은 계단, 밀집한 언덕 주택, mural alley와 맞지 않는다.
- 제안: licensed actual photos (source/license/attribution recorded) 또는 AI illustration으로 dense hillside painted houses, narrow stairs, mural alley를 정확히 묘사. Gwangan Bridge/큰 waterfront skyline은 제외. AI illustration label 유지.

## 5. P2 현지화 개선

- 12/2 JP/TW drone-show card 2: official English theme name을 bilingual로 표기 (`深海の秘密 / 深海的秘密 — Secrets of the Deep`).
- 12/4 zh-TW `蝦醬` → `韓式鹽漬蝦` 또는 `醃蝦`.
- 12/7 shark story는 barrier removal date를 12/1 완료로 업데이트하고, location unknown/ no special trip를 유지.
- 12/8 Christmas Village의 운영일을 card/caption에 명확히 표시.
- 12/12 Hamilton card 5 expired date 삭제.
- 12/10 Danubi art 4·5 교체, 12/9 latest official notice recheck.
- 12/16 Gamcheon art set 교체.

## 6. 이미지·카드 QA

- 12/2 JP/TW rendered cards: 각각 5장, qa.json `ok=true`, spec_hash/.hash 일치. 직접 시각 검수 결과 1080×1350, 텍스트 대비/CTA/footer AI credit가 읽히고 logo 재현 없음. Taiwan card 2 title만 영어 단독 개선.
- 12/2 US card directory는 현재 없는 상태. art source set은 존재하며 slot은 아직 게시 예정; failed/missed로 분류하지 않는다.
- raw art sample review: 12/3 winter event, 12/4 gukbap, 12/7 shark, 12/8 Christmas Village, 12/10 Danubi, 12/12 Hamilton, 12/16 Gamcheon. 모두 stylized AI illustrations; actual photos가 아님.
- raw art semantic review: 12/10 train-in-service imagery와 12/16 Gamcheon waterfront/bridge imagery가 copy/location과 충돌.
- future post final card render는 36-hour render horizon 때문에 아직 unavailable. 따라서 12/2 JP/TW 외 final text-overlay, crop, 320/360/390px readability를 전수 완료했다고 주장하지 않는다. Source/license는 Go2Busan AI illustration/credit로 표시되는 소재이며 third-party photo licensing은 해당 sample에서 사용하지 않았다.

## 7. Source links

- Visit Busan — December Street Festa & Balcony Music Show: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6482&menuCd=DOM_000000204012000000
- MCST — Balcony Music Show & Street Festa (conflicting Street Festa hours): https://www.mcst.go.kr/site/s_culture/festival/festivalView.jsp?pRo=10&pSeq=13470
- Visit Busan — December Balcony Music Show: https://visitbusan.net/schedule/view.do?boardId=BBS_0000010&dataSid=6518&menuCd=DOM_000000304010000000
- Busan City — Christmas Village 2026 operating days/hours: https://www.busan.go.kr/eng/bsevents/1762667
- Visit Busan — Christmas Village 2026: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6506&menuCd=DOM_000000204012000000
- Visit Busan — Haeundae Light Festival: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6503&menuCd=DOM_000000204012000000
- Visit Busan — Millak Luce Festa: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6508&menuCd=DOM_000000204012000000
- Visit Busan — Seomyeon Light Festival: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6507&menuCd=DOM_000000204012000000
- Visit Busan — Gwangbok-ro Winter Light Tree Festival: https://www.visitbusan.net/schedule/view.do?boardId=BBS_0000009&dataSid=6505&menuCd=DOM_000000204012000000
- Dream Theatre — Hamilton notice: https://www.dreamtheater.co.kr/Info/Notice/NoticeDetail?num=360
- KNN — North Port barrier removed Dec 1: https://www.youtube.com/watch?v=m4ORhJBDCOg
- Herald Business — barrier removal/last sighting background: https://biz.heraldcorp.com/article/10952568

## 8. 변경 상태

- Instagram schedule.json: 변경 없음
- Threads schedule.json: 변경 없음
- publish-log: 변경 없음
- LIVE flags: 확인하지 않음
- 외부 게시/재발행: 없음
- production deployment: 없음
- 이 branch/PR은 audit report 및 copy/image correction proposal만 포함한다.
