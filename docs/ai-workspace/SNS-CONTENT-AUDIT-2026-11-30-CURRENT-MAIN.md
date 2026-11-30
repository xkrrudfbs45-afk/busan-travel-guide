# Go2Busan SNS 전수 점검 — 2026-11-30 (current main)

- 점검 시각: 2026-11-30 08:22 KST
- 기준 main SHA: `a22f4367559af1d27d97806f83f0dd8a93d78ea4`
- 대상 기간: 2026-11-30~2026-12-14, 각 계정 현지 날짜 기준 15일
- 우선순위: zh-TW → ja → en/US
- 대상: 활성 Instagram/Threads schedule, `instagram-state` / `threads-state` publish-log, 예약 실행, UTM/locale path, CTA, 시각 QA 기록
- 보호: 활성 schedule, 승인 문안, publish-log, state branch, 이미지, 계정 LIVE 설정, 외부 계정은 변경하지 않음. 게시·재발행·예약 변경 없음.

## 1. 편성 현황

| 플랫폼 | 15일 기대 | 등록 | 누락 | 비고 |
|---|---:|---:|---:|---|
| Instagram (3시장 × 1/day) | 45 | 0 | 45 | 11/30~12/14 활성 schedule 없음 |
| Threads (3시장 × 2/day) | 90 | 26 | 64 | TW 10, JP 8, US 8 |
| **합계** | **135** | **26** | **109** | Instagram 전 슬롯 공백 |

Threads 26개 편성은 11/30~12/3의 TW·JP·US 각 2개씩 24개와 12/4 TW 2개다. 12/4 JP·US 4개 슬롯, 12/5~12/14 60개 슬롯은 비어 있다. 11/30 JP 오전 1개가 published이고 나머지 25개는 게시 시각 전 대기 상태다.

| 현지 날짜 | TW | JP | US | 상태 |
|---|---:|---:|---:|---|
| 11/30 | 2 | 2 | 2 | JP 오전 1개 published, 나머지 예정 |
| 12/1 | 2 | 2 | 2 | 예정 |
| 12/2 | 2 | 2 | 2 | 예정 |
| 12/3 | 2 | 2 | 2 | 예정 |
| 12/4 | 2 | 0 | 0 | JP·US 4슬롯 공백 |
| 12/5~12/14 | 0 | 0 | 0 | 60슬롯 공백 |

## 2. 실제 발행 대조

### 현재 15일 범위
- Threads: **1 published / 25 예정 / 0 missed / 0 failed**
  - `d27-jp-1`, 11/30 08:00 JST
  - permalink: https://www.threads.com/@go2busan.jp/post/DgV9f1VmJV_
- Instagram: **0 published / 0 missed / 0 failed**. 대상 날짜에 schedule 항목 자체가 없다.
- 누락/실패는 예정 시간이 지나지 않은 log 부재로 판정하지 않았다.

### 누적 state-branch 로그
- Instagram: **46 published, 2 missed, 0 main-post failed**. missed는 `ig-fresh15-1118-us`, `ig-fresh15-1119-us`; 각각 1회 시도 후 HTTP 403 `Application request limit reached`. 대상 기간 밖이며 재발행하지 않는다.
- Threads: **123 published, 32 missed, 0 main-post failed**. 32 missed는 `attempts=0`, permalink/API 오류 없음. workflow skipped 기록만으로 정확한 원인을 확정할 수 없다.
- Threads link-reply 실패는 **4건**으로 별도 집계: `d18-tw-2`, `d21-jp-2`, `d23-jp-1`, `d26-us-1`. 모두 본문 게시 `published`, reply만 `400: Fatal`. 현재 15일 범위 밖. 본문 실패나 재발행 대상으로 처리하지 않는다.

## 3. 최근 workflow 실행과 실제 상태 구분

- Threads run #46320893395: `workflow_dispatch`, 2026-11-29 23:00 UTC 시작, 성공. publish-log에 `d27-jp-1` permalink가 있어 실제 게시 증거는 log로 확인한다.
- Instagram run #46322076505 및 #46319366630: scheduled 실행 성공. token-check(수동 실행 전용), 이미지 생성, 렌더, 카드 push 단계는 skip. 대상 날짜의 활성 Instagram 예약이 없고 publish-log에도 게시 기록이 없다.
- 실행 성공은 계정 LIVE 설정이나 게시 성공을 의미하지 않는다. LIVE 변수/토큰 설정은 검사하거나 추정하지 않았다.

## 4. 현지화·중복·CTA·링크

- Threads 현재 범위 26개 exact-text duplicate: **0**.
- 다만 동일 시장의 하루 두 슬롯이 같은 주제를 반복하는 **10개 market-day pair (20 posts)**가 확인된다. TW 4일(11/30, 12/1, 12/3, 12/4), JP 3일(11/30, 12/1, 12/3), US 3일(11/30, 12/1, 12/3). 주제/CTA가 두 슬롯에서 유사해 피드 체감 중복 위험이 있다. 첫 슬롯은 practical tip, 두 번째는 다른 질문·경험 공유 또는 선택적 guide link로 역할을 분리한다.
- 26개 중 **3개 link-reply** (`d28-tw-2`, `d29-jp-2`, `d29-us-1`)가 겨울빛 가이드로 연결. 3/3 locale path 및 UTM 구조 정상: `utm_source=threads`, `utm_medium=social`, market campaign (`winter26_tw/jp/us`), content ID.
- 나머지 23개는 linkless. 질문/커뮤니티형 CTA는 유지하되 정보형 게시물 일부에만 가이드 링크를 선택적으로 추가한다. 모든 게시물에 링크를 붙이지 않는다.
- 겨울빛 3개 verified 항목은 2026-11-29 공식 페이지 확인 기록을 포함한다. 날짜·시간·무료 여부는 게시 직전 다시 확인할 volatile fact로 관리한다.

## 5. 이미지/카드 QA

- 현재 15일 Instagram schedule에 게시 후보나 카드가 없으므로 새 카드의 시각 검수는 불가.
- 11/28 Gwangbok-ro Balcony Music Show 3개 Draft set (TW/JP/US), 15/15 카드의 장소/시간 맥락 mismatch가 이전 QA에서 확인됐다: 해안·광안대교·마린시티 장면이 남포동/광복로 보행거리와 발코니 공연을 묘사하는 카피에 부적합. 해당 set은 hold, 재사용·재발행하지 않는다.
- 11/25 일본어 카드 5의 가로 넘침, 11/26 Taejongdae 15장의 stale render/legacy QA metadata도 이전 QA에서 확인된 hold 항목이다.
- 신규 Instagram 소재는 주제에 맞는 시장·교통·음식·거리 사진 또는 명확히 AI-generated로 표시한 삽화를 사용한다. 출처/상업 사용권/귀속 표시 확인 전 승인하지 않는다. 4:5 크롭과 320/360/390px 모바일 가독성은 실제 렌더 검수 필요.

## 6. 15일 Draft 콘텐츠 방향 (활성 schedule 변경 아님)

### Instagram — 45개 슬롯 (하루 1개 × 3시장, 각 언어 별도 현지화)
| 날짜 | 공통 소재 방향 | 검증/현지화 주의 |
|---|---|---|
| 11/30 | 교통카드·결제·현금 대안 | 현재 결제 가능 범위 공식 확인 |
| 12/1 | 숙소 주소/목적지 오프라인 저장 | 번체·일본어·영어 문구 자연스러움 |
| 12/2 | 겨울빛 행사, 한 지역씩 저녁 동선 | 공식 날짜/시간, route guide |
| 12/3 | 공항 도착 후 last-mile 선택 | 막차·요금은 확인일 기록 |
| 12/4 | 광복로 12/5 행사 사전 안내 | 공식 16:00~22:00 확인, 시간대별 copy |
| 12/5 | 남포·광복로 걷기/행사 후 주변 동선 | US posting time은 Busan 행사 종료 이후일 수 있어 당일 CTA 금지 |
| 12/6 | 해산물 시장 가격·중량·상차림 확인 | 현장 가격 일반화 금지 |
| 12/7 | 부산역 짐 보관 대안 | 영업시간/요금/수용량 확인 |
| 12/8 | 남포동 도보 코스 | 실제 장소 사진과 지도 동선 일치 |
| 12/9 | 비·추위에 대비한 실내 대안 | 운영시간·휴관일 확인 |
| 12/10 | Christmas Village Busan 방문 준비 | 개장/시간/티켓·해외결제 조건 확인 |
| 12/11 | Busan MoCA 재개관·전시 | 공식 전시/입장 조건 확인 후 게시 |
| 12/12 | 광안리 Drone Show 겨울 시간표 | 공식 19:00/21:00 및 취소 조건 확인 |
| 12/13 | 박물관·전시 방문 계획 | 마지막 날/시간 민감 문안은 US 게시시간 고려 |
| 12/14 | 월요일 휴관·야외 겨울빛 대안 | 기관별 휴관과 야외 행사 구분 |

### Threads — 64개 누락 슬롯 (Draft fill plan)
- 12/4: JP·US 4슬롯 — 광복로 행사 사전 동선/시간과 교통 tip, 별도 evening question. TW의 기존 2슬롯은 그대로 둔다.
- 12/5~12/14: 10일 × 3시장 × 2슬롯 = 60개. 시장별 현지화, 아침 practical tip/저녁 engagement 또는 선택적 링크로 역할 분리.

| 날짜 | 오전 slot 주제 | 저녁 slot 주제 |
|---|---|---|
| 12/5 | 겨울빛 구역별 동선/시간 | 어느 구역을 선택할지 경험 질문 |
| 12/6 | 수산시장 가격·중량·추가 비용 | 주문 전 확인할 항목 공유 질문 |
| 12/7 | 부산역 짐 보관 대안 | 여행 중 짐 처리 경험 질문 |
| 12/8 | 교통카드/결제수단 체크 | 교통 계획·환승 경험 질문 |
| 12/9 | 비·추위 실내 대안 | 비 오는 날 선호 코스 질문 |
| 12/10 | Christmas Village 방문 준비 | 예약/시간 확인 체크 질문 |
| 12/11 | MoCA 전시·재개관 정보 | 문화시설 방문 팁/접근성 질문 |
| 12/12 | 광안리 드론쇼 시간·관람 준비 | 귀가/혼잡 회피 경험 질문 |
| 12/13 | 전시 종료·휴관일 계획 방법 | 다음 여행에서 보고 싶은 전시 질문 |
| 12/14 | 월요일 휴관과 야외 대안 | 유연한 일정 구성 질문 |

### Queue approval gate
- 위 주제는 Draft 계획만. 활성 schedule, approved copy, 예약 시각, 외부 계정은 변경하지 않는다.
- volatile fact는 게시 직전 공식 출처와 확인일을 기록. 확인 전 `needs_check` 유지.
- 기존 URL 우선; locale path와 UTM을 market별로 검사. 새 URL은 중복 검토 후에만.
- 이미지 source/license/attribution과 AI illustration label, 4:5 crop, mobile text QA를 통과해야 승인 후보.
- expired event, past-dated post, historical missed slot은 재발행 금지.

## 7. 다음 수정 작업

1. 10개 same-theme market-day pair의 두 번째 슬롯을 다른 CTA/format으로 바꾸는 Draft copy proposal.
2. 12/4 JP·US 4-slot Draft와 12/5~12/14 Threads 60-slot Draft batch.
3. Instagram 45-slot Draft batch를 Taiwan-first로 만들고 EN/JA를 별도 현지화; active schedule에 넣지 않음.
4. 11/28 Gwangbok-ro held artwork의 장소 일치 set를 새 초안으로 재생성하고 license/credit 및 mobile crop QA 후 검수.
5. current schedule와 publish-log를 게시 직후 다시 대조. missed/failed와 link-reply 실패는 분리 기록.

## 8. 변경 범위

이 PR은 audit report와 Draft queue plan만 추가한다. 활성 schedule, 승인 문안, publish-log, state branch, image asset, LIVE 변수, 계정, 예약, 외부 게시, merge, production deploy는 변경하지 않는다.
