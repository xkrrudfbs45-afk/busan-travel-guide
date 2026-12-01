# SNS 15일 전수점검 — 2026-12-01

- 점검 범위: 2026-12-01~12-15, 각 계정 현지 날짜·시간
- 우선순위: zh-TW → JA → EN
- 기준 main: `1c077d55b407c25faaa8a3e8447f867bfb11c3de`
- 원칙: 활성 예약·승인 게시물·publish-log·계정 LIVE 설정·외부 게시를 변경하지 않음. 아래 수정은 Draft 제안.

## 1) 스케줄과 실제 게시 상태

### Instagram
- 15일 목표: 45 슬롯 (3개 시장 × 15일)
- schedule.json: 42개 approved, verification=verified, 12/2~12/15에 3개 시장별 1개씩.
- 12/1: 3개 시장 슬롯이 없음. 아직 발행시간이 지나지 않은 슬롯의 Missed로 분류하지 않음.
- 현재 범위의 publish-log: 0건. 모두 미래 예약.
- 과거 로그: 46 published / 2 missed / 0 failed. 과거 missed는 403 `Application request limit reached` 기록.
- LIVE: repository variable `INSTAGRAM_LIVE`는 확인하지 않음. schedule.json에 명시된 `INSTAGRAM_LIVE=true` 조건이 충족됐다고 추정하지 않음.

### Threads
- 15일 목표: 90 슬롯 (3개 시장 × 15일 × 2)
- 90개 모두 approved.
- 12/1 현지 게시 확인 2건:
  - `d28-jp-1`: https://www.threads.com/@go2busan.jp/post/DgYiTmSoNl2
  - `d27-tw-1`: https://www.threads.com/@go2busan.tw/post/DgYpKoeoyD6
- 88개는 미래 예약이며 publish-log에 아직 없음. 현재 범위 missed/failed 0.
- 누적 log: 130 published / 32 missed / 0 failed. 기존 missed 32건은 attempts=0 기록이며 현재 범위와 분리.

## 2) 링크·UTM·CTA

### Instagram
- 42개 모두 국가별 guide URL을 갖고 있고 캡션은 link-in-bio CTA.
- 42개 URL 모두 UTM이 없음. bio-link/GA4에서 게시물 단위 attribution을 확인할 수 있는 구조인지 검증되지 않음.
- Draft 제안: profile-link route 또는 post-specific link에 `utm_source=instagram&utm_medium=social&utm_campaign=winter26_tw|jp|us&utm_content=20261202_tw|jp|us` 형태의 고유 content 값을 부여. 실제 URL/프로필 링크 변경은 승인 전 금지.

### Threads
- 58/90 link-reply, 32/90 linkless (대화형 슬롯).
- 58개 링크 모두 locale path, `utm_source=threads`, `utm_medium=social`, `utm_content` 확인.
- 캠페인 55개 `threads30_*`, 3개 `winter26_*` (12/2 겨울빛 roundup). 유효; campaign naming만 구분 기록.
- 링크 오류 0.

## 3) 반복·현지화

- Threads 90개 텍스트 exact duplicate: 0.
- 45개 시장-날짜별 2슬롯 중 42쌍은 같은 theme. 문장 중복은 없지만 오전/저녁 역할을 더 명확히 분리할 여지가 있음.
- 시장별 주제 차이: 12/7 JP는 Busan Station walk, EN/TW는 Bukangi shark story. 12/13 JP는 travel-mistakes, EN/TW는 dialect. 의도적 시장별 차별화로 유지할 수 있으나 동일 캠페인의 현지화 대응물로는 topic parity가 다름.
- zh-TW 돼지국밥 카드(12/4): `蝦醬`은 대만에서 shrimp paste로 읽힐 수 있음. Korean `새우젓`은 `醃蝦`/salted shrimp 의미를 명확히 하는 표현으로 바꾸는 Draft 권고.

## 4) 사실 확인 — 수정/보류 우선순위

### P1 — 광복로 Street Festa / Balcony Music Show 시간 오류
대상 Instagram:
- `ig-dec20-1203-us`
- `ig-dec20-1203-jp`
- `ig-dec20-1203-tw`

대상 Threads:
- `d31-us-2`, `d32-jp-2`, `d31-tw-1`
- `d38-us-2`, `d39-jp-2`, `d38-tw-1`, `d38-tw-2`, `d39-us-2`

현재 카피는 Street Festa 16:00–22:00, Balcony Music 18:00–21:00으로 기재. 최신 Visit Busan 행사 페이지는 Street Festa 15:00–22:00, 12/12·12/19 Balcony Music 17:00–20:00로 안내. 광복로 겨울빛 트리축제 17:30–22:30은 별도 행사로 정확.
- Draft 수정: Street Festa 15:00–22:00 / Balcony Music 17:00–20:00.
- 승인된 schedule은 변경하지 않음.

### P1 — Christmas Village 운영일과 12/8(화) 게시
대상 Instagram:
- `ig-dec20-1208-us`
- `ig-dec20-1208-jp`
- `ig-dec20-1208-tw`

대상 Threads:
- `d35-jp-1`, `d35-us-1`, `d34-tw-1`

공식 Busan City 안내: 11/26~12/20 목~일 운영, 12/21~25 매일 운영. 평일 16:00–22:00, 주말 11:00–22:00, 24·25일 11:00–22:00. 12/8(화)는 운영일이 아님.
- Draft 수정: 운영일을 명시하고 12/8 게시물이 당일 방문 권유처럼 읽히지 않도록 “오늘은 휴무; 날짜별 운영일 확인” 문구를 추가하거나 게시 날짜 재검토.
- 예약 변경은 승인 전 금지.

### P1 — Bukangi shark story, 12/7 게시 전에 최신화 필요
대상:
- `ig-dec20-1207-us`
- `ig-dec20-1207-tw`

현재 카드: last confirmed sighting Oct 27, barrier removal planned Dec 1, location unknown. 12/7 게시 시 barrier removal date는 과거. 현재 위치는 확인되지 않았으며 live-sighting post로 오인시키면 안 됨.
- Draft 보류: 12/6에 barrier removal 및 최신 sighting 여부를 재확인. 확인되지 않으면 shark story를 비활성/evergreen North Port guide로 대체 제안.
- 외부 게시/예약 변경 없음.

### P1 — Hamilton 카드의 과거 행사
대상:
- `ig-dec20-1212-us`
- `ig-dec20-1212-jp`
- `ig-dec20-1212-tw`

카드 5 “Nutcracker · Dec 4”는 12/12 게시 시 과거 일정.
- Draft 교체: “Hamilton opens Dec 17” 또는 현재 진행 중인 다른 공연 정보; 재확인 후 선택.
- 게시 schedule 변경 없음.

### P2 — Taejongdae Danubi train 상태 재확인
대상 Threads:
- `d37-jp-1`, `d37-us-1`, `d36-tw-1`

대상 Instagram:
- `ig-dec20-1210-us`, `ig-dec20-1210-jp`, `ig-dec20-1210-tw`

최근 자료(11/15)는 Danubi train suspension 지속과 임시 shuttle 정보를 설명하지만 schedule copy는 July 10 notice를 “latest”로 표현. 12/10 게시 전 12/9에 운영자 최신 공지 확인. 정확한 운행일/시간을 최신 확인 전 카드에 추가하지 않음.

### P2 — 현재 확인된 주요 사실
- 12/2 광안리 드론쇼: 12월 guide는 11/30 갱신, Dec 5 19:00·21:00 “Secrets of the Deep” + laser. 날씨/운영 변동 가능, 출발 직전 공식 공지 재확인.
- 12/5 Haeundae Light Festival: 11/28~1/10, 18:00~23:00 공식 Busan City/Visit Busan 확인.
- 12/6 Spa Land: Shinsegae 공식 페이지 09:00~22:00 (last entry 21:00), adult ₩26,000, 4시간, 대형 luggage storage ₩3,000/5h 확인.
- 12/10 Taejongdae: 위 P2 재확인 필요.
- 12/11 eSIM, 12/13 dialect, 12/14 eomuk, 12/15 winter preparation: 일반 조언 중심, volatile claims 없음.

## 5) 이미지·카드 QA

- 42 Instagram post entries 모두 AI illustration prompt/credit로 표시.
- prompt-level review: 주제와 장면은 대체로 일치; 이미지에 읽을 수 있는 텍스트/로고를 생성하지 않도록 지시.
- 실제 렌더된 이미지 파일은 main tree에서 발견되지 않음. 따라서 5-card image crop, text-over-image contrast, 320/360/390px readability, 실제 생성 이미지와 prompt 일치 QA는 완료하지 못함.
- 이미지 source/license는 AI credit가 있는 prompt 수준에서 확인; 렌더본이 없는 상태에서 최종 visual approval은 보류.

## 6) Draft 수정 목록

1. 광복로 12/5·12/12·12/19 시간 수정: Street Festa 15–22 / Balcony 17–20 (EN/JA/zh-TW).
2. Christmas Village 운영일을 명시하고 12/8(화) closed-day copy 보강.
3. Bukangi 12/7 게시 hold; Dec1 barrier removal 여부 및 최신 sightings 확인 후 결정.
4. Hamilton 12/12 card5 “Nutcracker Dec4” 삭제/교체.
5. Taejongdae shuttle/tr train status 12/9 recheck; July notice를 latest로 표기하지 않음.
6. zh-TW `새우젓` 표현을 `醃蝦`/salted shrimp로 정교화.
7. Instagram UTM attribution draft; profile-link changes only after approval.
8. 12/1 Instagram 3 slots gap은 Draft로만 제안.

## 7) 변경 상태

- schedule.json: 변경 없음
- Threads schedule: 변경 없음
- publish-log: 변경 없음
- 계정 LIVE 설정: 확인하지 않음
- 외부 게시/재발행: 없음
- Production deployment: 없음
- 이 PR은 audit report 및 copy corrections proposal만 포함.
