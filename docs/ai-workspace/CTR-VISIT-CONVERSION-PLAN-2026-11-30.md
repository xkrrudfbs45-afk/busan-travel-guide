# Go2Busan CTR·방문·전환 개선 실행안 — 2026-11-30

## 입력 지표 (사용자 제공, 독립 재검증 전)
- 최근 28일 Google Search 노출 7,520 / 클릭 145 / CTR 1.9% / 평균 순위 14
- 예약 버튼 노출 38 / 해외 클릭 0
- 상어 관련 글: 노출 37 / 클릭 10 (CTR 27%, 표본 작음)
- 부산 사투리 글: 노출 202 / 클릭 4
- 일본어 빛축제 글: 노출 124
- SNS Threads 게시 124건, 유입 attribution 불명
- Klook: 30일 클릭 26 vs GA4 8 기록
- 사이트 미색인/색인 미흡 후보 46개 페이지

## 실행 순서와 acceptance criteria

### P0 — Gwangalli Drone Show Taiwan page
페이지 첫 화면, 제목 아래 간결한 FAQ/답변 블록: 당일 공연 여부(확인일과 공식 출처), 계절별 공연 시간, 무료 여부·시간·관람 장소, 날씨 취소 가능성을 분리 표시. 당일 확정할 수 없으면 불확실성을 명시하고 공식 확인 링크를 제공한다. Taiwan Traditional Chinese 자연 현지화. 모바일(320/360/390/430px)에서 핵심 답이 첫 화면에 보이게 한다. SEO title/meta는 ‘廣安里 無人機秀 時間 / 今天有嗎’ 의도에 맞추되 keyword stuffing 금지.

### P1 — related content module
드론쇼 가이드에 광안리 식당·카페, neighborhood guide, 검증된 요트/야간 체험, 귀가 교통 안내 등 3~5개의 contextual link. ‘After the drone show’ 및 현지화. 각 링크는 다음 질문을 해결하는 짧은 설명 포함.

### P2 — shark-page pattern
사용자 제공 데이터(37 impressions/10 clicks)는 표본이 작으므로 기회 신호로만 취급. 기간·시점 민감 명소/행사에 ‘지금도 볼 수 있나?’를 제목/첫 문단에서 답하는 구조 적용. status/last verified/official source 구분, 종료 시 archive 또는 대안 안내. 후보는 현재 상태를 검증할 수 있는 페이지로 한정.

### P3 — Busan dialect search intent
query ‘busan dialect phrases’에 맞춰 title/meta/H1/intro 개선. 실제 표현, 의미, 상황, 표준어 대응, 발음 설명을 구조화. 문화적 맥락과 예문을 제공하되 고정관념 금지.

### P4 — Haeundae Light Festival Japanese page
첫 화면에 당일 점등 시간·행사 기간·장소 compact answer block. 공식 출처·확인일, 행사 중 변경·날씨 caveat. 일본어 title/meta/H1에 ‘点灯時間 / 今日 / 期間’ 검색 의도 자연스럽게 반영. 종료 후 stale page 방지.

### P5 — 46-page indexation audit
페이지를 Keep/update, Consolidate, Thin-but-salvageable, Archive/noindex 후보로 분류. 검색 성과, backlink, internal links, unique intent, crawl/index 상태, 현재 유용성을 검토. 단순 숫자만으로 삭제/noindex 금지. 합칠 경우 source-to-destination 매핑, redirect chain 방지.

### P6 — SNS attribution
social outbound link에 일관된 UTM: utm_source=platform, utm_medium=social, utm_campaign=market/campaign, utm_content=unique post slug/date-topic. 개인 정보 금지. GA4 acquisition/campaign report와 landing page 확인, 테스트.

### P7 — community engagement
대만·일본 커뮤니티 답변 draft 준비. 자동 게시하지 않고 실제 게시 전 커뮤니티 규칙, disclosure, relevance, 링크 정책을 확인. 홍보를 강요하지 않고 답변 자체의 효용 우선.

### P8 — CTA/outbound click
‘Learn more’ 같은 일반 문구를 구체적이고 정직한 상품/경험 안내로 개선. 예: ‘See Gwangalli yacht cruise options’. 특정 상품이 드론쇼 관람을 보장한다고 표현하지 않는다. 상품/판매자/포함 내용/확인일 표시, 버튼 view와 click을 별도 계측, 중복 event QA.

### P9 — GA4 data quality
계정 설정 변경은 사용자 승인 없이 하지 않고 checklist 작성: internal traffic 정의/IP filter, 짧은 세션을 단순 지역·duration만으로 제외하지 않기, Klook 클릭과 GA4 event 차이(redirect, consent, browser, event naming, date range) 검토. 플랫폼 click과 GA4 session은 반드시 동일할 필요가 없음을 기록.

## Priority
1. Taiwan drone-show answer block + title/meta
2. related-content module/internal links
3. shark-style question-led pattern for 2-3 eligible seasonal pages
4. dialect CTR refresh
5. Japanese light-festival answer block
6. 46-page indexation triage
7. SNS UTM and GA4 QA
8. CTA specificity and outbound click tracking
9. GA4 data-quality checklist

## Guardrails
Metrics are user-provided and not independently verified. Do not invent live status, schedules, operations, merchant details, availability or affiliate inclusions. Freshness-sensitive claims need source and date. Maintain localization, accessibility, mobile UX and performance. Batch changes in PRs; no merge/deploy without review.

## Status
Execution criteria documented. Public-page edits, analytics account changes, SNS posting, merge and deployment are not claimed.
