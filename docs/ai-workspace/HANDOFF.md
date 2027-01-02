## 2027-01-02 18:00 KST — 피클: 광안리 드론쇼 Klook CTA 교체(Yacht Holic 드론쇼 투어) + 초량갈비 보강 PR [#1046](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1046)

- 기준: `main` `b2141c25`(라이브, 사이트맵 435 URL — #1043·#1044·#1045 머지 완료). **main 머지·배포는 하지 않았다.** 열린 PR: 이번 회차 1건(비Draft, base main) + Draft #1020·#1008·#996·#960·#948·#946 그대로.
- **18:00 실측 (Go2Busan, GA4 `a414338597p561839877`)**:
  - **오늘(1/2 18:0x 부분값)**: 이벤트 **409** · 총 사용자 **79** · `page_view` 97(79명) · `session_start` 79 · `first_visit` 74 · `user_engagement` 49(38명) · `guide_scroll` 44(25명) · **`affiliate_cta_view` 37 (klook 21(17명)·agoda 16(15명))** · `in_page_nav_click` 7(7명) · `click` 6(3명) · `outbound_click` 6(3명) · `scroll` 6 · `lang_suggest_click` 3 · `map_click` 1 · **`affiliate_click` 0 · `map_place_select` 0 · `reader_feedback_click` 0 · `partner_inquiry_click` 0**. (15:0x 52명/264 → 18:0x 79명/409.)
  - **어제(1/1 종일)·7일(12/26~1/1)·28일(12/5~1/1)**: 15:00 실측과 동일 — 어제 743·153명·cta 89·click 0 / 7일 5,093·939명·cta 599·**`affiliate_click` 4(klook 4)** / 28일 11,072·2,115명·cta 1,068·**`affiliate_click` 12**.
  - **★ GA4 탐색으로 `affiliate_click` 페이지별 귀속 확인 완료(28일, 이벤트 이름×페이지 경로 필터)**:
    - **`affiliate_click` 12건(10쪽)**: `/guides/busan-new-year-countdown-2027/` 2 · `/guides/christmas-village-busan-2026/` 2 · `/guides/busan-spa-land-guide/` 1 · `/guides/zimcarry-busan-station/` 1 · `/ja/guides/airport-to-seomyeon/` 1 · `/ja/guides/busan-spa-land-guide/` 1 · `/ja/guides/christmas-village-busan-2026/` 1 · `/zh-tw/` 1 · `/zh-tw/guides/christmas-village-busan-2026/` 1 · **`/zh-tw/guides/gwangalli-drone-show-viewing-tips/` 1**.
    - **`affiliate_cta_view` 1,068회(615명, 123쪽) 상위**: `/guides/busan-new-year-countdown-2027/` 198(131명)→클릭 2(1.0%) · **`/zh-tw/guides/gwangalli-drone-show-viewing-tips/` 93(45명)→1(1.1%)** · `/` 60(14)→0 · **`/ja/guides/gwangalli-drone-show-viewing-tips/` 58(29)→0** · `/zh-tw/guides/busan-winter-lights-christmas-2026/` 38(17)→0 · `/ja/guides/busan-winter-lights-christmas-2026/` 34(16)→0 · `/ja/guides/busan-spa-land-guide/` 30(19)→1(3.3%) · `/zh-tw/guides/busan-seollal-2027/` 29(15)→0 · `/guides/christmas-village-busan-2026/` 26(16)→2(7.7%) · `/zh-tw/guides/taejongdae/` 22(11)→0 · `/guides/busan-winter-lights-christmas-2026/` 21(8)→0 · `/zh-tw/guides/christmas-village-busan-2026/` 21(8)→1(4.8%) · `/zh-tw/guides/busan-cash-card-payment-guide/` 19(16)→0 · `/zh-tw/` 16(7)→1(6.3%) · `/zh-tw/guides/busan-new-year-countdown-2027/` 16(10)→0 · **`/guides/gwangalli-drone-show-viewing-tips/` 12(7)→0** · `/guides/haeundae-food-guide/` 11(6)→0 · `/ja/` 10(5)→0 · `/ja/guides/busan-seollal-2027/` 10(5)→0 · `/zh-tw/guides/korea-grand-sale-2027/` 10(6)→0.
    - **해석**: 드론쇼 3개 언어 페이지가 28일 CTA 노출 163회로 최대 클러스터(다음 후보: 신년 카운트다운 214회는 행사 종료로 시즌 아웃, 윈터라이트 3개 언어 93회는 1/10 종료, 설날 3개 언어 39회는 2월 시즌). 드론쇼 페이지는 1월 내내 주간 시즌 + 오늘 밤 공연.
  - **★ Klook 1차 확인 (2 Jan 2027, 브라우저)**:
    - 기존 CTA 목적지 **`/en-US/activity/223315-…`(Yachtpia, 해운대 수영만 출발, 3.7/5·44리뷰·4K+ booked)** — 18:1x 기준 예약 위젯이 **"Currently unavailable(예약 불가)"**. 페이지 본문에는 “On Saturdays, the 7:30 PM and 9:30 PM cruises are timed for the Gwangalli M Drone Light Show”라고 적혀 있으나 예약 불가 상태. 기존 우리 CTA 문구는 “드론쇼 관람 스팟과 다르다, 운항사가 쇼를 언급하는지 확인하라”며 오히려 예약을 막는 문구였음.
    - **교체 목적지 `/en-US/activity/43419-busan-luxury-yacht-experience/` (Yacht Holic, 광안리 출발)** — 정상 예약 가능. **4.7/5 (387리뷰) · 20K+ booked · 50분 · 광안리 해양레저스포츠센터(수영구 광안해변로54번길 222) · 운영 14:30–22:30**. 패키지 4종 중 **「[Drone Show Tour] Premium Yacht Tour」** 존재. 2027-01-02 기준 그 패키지 예약 가능일은 **1월 토요일 9·16·23·30일, 성인 US$33.09** (1/2는 당일이라 미노출). 최소 6명 · 48시간 전 무료취소(해당 패키지) · 24시간 내 확정 · 간식·음료·영어/한국어 스태프 포함. JA(`/ja/activity/43419-…`)·zh-TW(`/zh-TW/activity/43419-…`) 페이지 모두 존재 확인(「ドローンショー ツアー」/「無人機秀之旅」).
  - **Search Console(`sc-domain:go2busan.com`)**: 7일(12/25~31) **608클릭**·23,558노출·2.6%·7.5위 / 28일(12/4~31) **1,141**·46,873·2.4%·9.5위 — **1/1 데이터는 18:1x 기준 아직 미반영**(15:00과 동일, 차트 끝이 12/31).
  - **메일(go2busan.travel@gmail.com, `newer_than:2d`) 6건**: 짐캐리(`threadId 1a2d0203a80fcaf7`, SENT 1) **답장 없음** · 새 협업·제휴·광고·독자 문의 **0** · Klook Affiliates 뉴스레터(1/1 15:00)·Involve Asia 뉴스레터(12/31)뿐. **임시보관함 3건(더베이101·다이아몬드베이·굿럭컴퍼니) 건드리지 않았다.** 발송·수정 없음.
  - **광안리 드론·공지(18:19 라이브 curl)**: 공식 공지판 최신은 12/22 「2027 카운트다운 도시철도 연장」 그대로 — **오늘 1/2 19:00·21:00 취소·지연 공지 없음, 1월 프로그램 게시 없음**. (수영구 12/29 발표 기준 1/2 「소원 특급 배송」+레이저.)
  - **좋은날 운세 `/admin/` (18:2x, 30일)**: 오늘 **19명·PV 20·0원** / 어제 11명·PV 12·0원 / **30일 743(고유 717)·4,200원·1건**(`intl_en_sin27`·구글) / **누적 1,791명·22,000원·12건**. AI 정상 1.3초 · 30일 손님 AI 호출 12건(해외 무료 6·해외 유료 6) 실패 0. 30일 깔때기: **타로 36→확인창 0 · 신년 5→0 · 이름·작명 1→0**. 신년 단계: /2027 열람 23·띠 누름 1·결과 5·결제 0. 30일 유입: 바로 693·구글 110·스레드(대만) 13·기타 12·광고 2.
- **이번 회차 Go2Busan PR [#1046](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1046)** — 브랜치 `content/klook-drone-cta-choryang-galbi-20270102`, base main (`b2141c25`). **CI 2/2 SUCCESS · CLEAN(머지 대기).**
  - **① 광안리 드론쇼 가이드 Klook CTA 교체·문구 개선 (EN·JA·zh-TW)** — `guides/gwangalli-drone-show-viewing-tips/index.html`(EN 인라인) · `content/affiliate/ja-cta.json` · `content/affiliate/zh-tw-cta.json`(`cta-drone-yacht` id·위치 유지, `en_counterpart` 체크 통과).
    - 목적지 `223315(Yachtpia)` → **`43419(Yacht Holic, 광안리 출발)`**. 문구: EN “See the Saturday drone show from the water” / JA 「土曜のドローンショーを海の上から見る」 / zh-TW「從海上欣賞週六的廣安里無人機秀」. 본문에 확인값만: `[Drone Show Tour]` 패키지 · 1월 토요일(9·16·23·30) US$33.09(2 Jan 2027 확인) · 광안리 해양레저스포츠센터 · 약 50분 · 4.7/5(387리뷰) · 출항시간이 19:00·21:00 공연과 맞는지 확인 · 최소 6명 · 취소 조건 · 악천후 시 공연·크루즈 모두 취소 가능. 버튼 47px(≥44px) · 390px 넘침 0.
    - 배경: 기존 상품 예약 불가 + 기존 문구가 “드론쇼 관람 장소와 다른 상품”이라고 안내 → 실제로는 드론쇼 전용 패키지를 가진 광안리 출발 상품으로 교체.
  - **② 초량갈비 → `busan-station-local-walk` EN·JA·zh-TW** — 새 `h2#choryang-galbi` (섹션 2 草梁 뒤, 섹션 3 南浦 앞). Busan.net(TourAPI 공공데이터, 1/2 확인): 동구 초량로 17-7 · 12:00–22:30(LO 21:00) · **매달 둘째 화요일 휴무** · 양념돼지갈비·생갈비·생삼겹살. 제3자 공개정보(2026-10): 051-467-9276 · 초량역 약 371m·부산역 약 384m(도보 ~7분) · 양념돼지갈비·생갈비·생삼겹살 12,000원·생갈매기살 13,000원·된장찌개 3,000·된장국수 5,000 (‘공식 아님’ 명시) · 1984년 인허가 · 단체석. 공개 후기 요약(문장 복사 0·1인칭 0): 얇은 생갈비가炭火에 빨리 익음, 달짝지근한 양념, 백김치·파장아찌 등 반찬, 된장찌개·된장국수 마무리, 기름 튐(앞치마), 평일 저녁 붐빔, 같은 골목 여러 갈비집 → 간판 확인. 출처 목록에 Busan.net 동구 음식점 목록 링크 추가. **주차·기자명·기사명 미표기.**
  - 검증: build 0 · public-quality **440쪽 0 findings** · seo-audit ERROR 0(기준선 WARN 16) · sitemap-hreflang WARN 3(기준선) · image-credit --strict 0 errors · language-switch 1494/0 · guide-directory pass · inject-affiliate-cta --check OK(214) · Playwright 390×844: 6쪽 200·가로 넘침 0·JS 오류 0.
  - 스크린샷(`/workspace/downloads/`): `go2busan-drone-klook-cta-en-390-20270102.png`·`-ja-`·`-tw-`, `go2busan-choryang-galbi-en-390-20270102.png`·`-ja-`·`-tw-`.
- **AdSense**: ‘검토 요청’ 미클릭 유지. **SNS**: 승인·발행 없음(18:05 개인 스레드 예약 게시는 별도 루틴).
- **좋은날 운세 PR [#241](https://github.com/xkrrudfbs45-afk/joeunnal/pull/241)** — 브랜치 `content/ja-2027-hatsumode-adultday-dondo-20270102`, base main (`edde9cf`). `public/ja/2027/hatsumode/index.html`에 成人の日(2027-01-11 1月第2月曜)·どんど焼き/左義長(小正月 1月15日ごろ, 지역·신사별 차이) 캘린더 2줄 + 새 섹션 + FAQ 1문항(보이는 FAQ·FAQPage JSON-LD 동기화) + 히어로 설명문 한 구절. `あなた`·`당신`·`您` 0건, `api/`·가격·결제·sitemap 무수정. `npm test` **256 pass·0 fail**(신규 `tests/ja-2027-hatsumode-koshogatsu.test.js` 3건). Playwright 390×844 200·넘침 0·JS 오류 0. 스크린샷 `downloads/gooddayunse-hatsumode-ja-390-20270102.png`·`-mid-`·`-faq-`.

### Claude 남은 일
1. **이번 회차 PR 리뷰·머지** — 광안리 드론쇼 CTA 3개 언어(Klook 상품 43419 교체)와 초량갈비 3개 언어 섹션 렌더 확인.
2. **후속 후보**: 윈터라이트 3개 언어 CTA(노출 93·클릭 0) — 1/10 종료 전 문구·상품 점검 · 설날 3개 언어 CTA(39·0) · 신년 카운트다운 페이지(노출 198·클릭 2, 행사 종료) 시즌 아웃 정리 여부 · GA4 `affiliate_cta_view` 페이지별 상위에서 CTA 위치 실험 · `this-week-in-busan` 차기 호(1/7~1/17) · 부산올랭 QR 메뉴 가이드 · threads 로컬 맛집 백로그 추가 검증.
3. **18:00 확인 포인트 후속**: GSC 1/1 데이터 반영 여부(18:1x 미반영), 1/2 19:00·21:00 광안리 드론쇼 실제 진행 여부(공식 공지), 좋은날 저녁 수치.

## 2027-01-02 15:00 KST — 피클: 깡통골목 원조 비빔당면·도날드·WAYDE 짐배송 보강 PR [#1045](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1045)

- 기준: `main` `844ee3a3`(라이브, 사이트맵 435 URL — #1043·#1044 머지 완료). **main 머지·배포는 하지 않았다.** 열린 PR: 이번 회차 **#1045**(비Draft, base main) + Draft #1020·#1008·#996·#960·#948·#946 그대로. (Draft #1042는 닫혀 있음.)
- **15:00 실측 (Go2Busan, GA4 `a414338597p561839877`)**:
  - **오늘(1/2 15:0x 부분값)**: 이벤트 **264** · 총 사용자 **52** · `page_view` 65(52명) · `session_start` 52 · `first_visit` 47 · `user_engagement` 31(23명) · `guide_scroll` 26(15명) · **`affiliate_cta_view` 21 (klook 13(10명)·agoda 8(7명))** · `click` 5(2명) · `outbound_click` 5(2명) · `scroll` 5 · `in_page_nav_click` 4(4명) · `lang_suggest_click` 2 · `map_click` 1 · **`affiliate_click` 0 · `map_place_select` 0 · `reader_feedback_click` 0 · `partner_inquiry_click` 0**. (11:0x 22명/112 → 15:0x 52명/264.)
  - **어제(1/1 종일)**: 이벤트 **743** · 총 사용자 **153** · `page_view` 174(151명) · `session_start` 162(152명) · `first_visit` 132 · `user_engagement` 77(69명) · `guide_scroll` 66(37명) · **`affiliate_cta_view` 89 (klook 52(46명)·agoda 33(32명)·tripcom 4(2명))** · `scroll` 13 · `in_page_nav_click` 11(10명) · `outbound_click` 8(7명) · `click` 4 · `lang_suggest_click` 3 · `map_place_select` 3(2명) · `related_guide_click` 1 · **`affiliate_click` 0 · `reader_feedback_click` 0**.
  - **최근 7일(12/26~1/1)**: 이벤트 **5,093** · 사용자 **939** · `affiliate_cta_view` **599 (klook 383(316명)·agoda 192(170명)·tripcom 24(15명))** · **`affiliate_click` 4 (klook 4명)** · 7일 CTA→클릭 = klook 4/383(1.0%)·agoda 0/192·tripcom 0/24. `click` 52(38명) · `map_click` 4 · `map_place_select` 3(2명) · `lang_suggest_click` 13(12명) · `related_guide_click` 5 · `search_open` 3 · `reader_feedback_click` 0 · `partner_inquiry_click` 0.
  - **28일(12/5~1/1)**: 이벤트 **11,072** · 사용자 **2,115** · `affiliate_cta_view` **1,068 (klook 511(409명)·(not set) 284(176명)·agoda 246(224명)·tripcom 27(17명))** · **`affiliate_click` 11+ (klook 7(7명)·(not set) 4(4명); 11:00 실측 28일 총 12=tripcom 1 포함)** · `click` 123(94명) · `in_page_nav_click` 120(102명) · `outbound_click` 137(104명) · `map_click` 13 · `related_guide_click` 13 · `lang_suggest_click` 33(31명) · `search` 4 · `map_place_select` 3(2명).
  - **병목 메모**: 7일 CTA 노출 599 대비 클릭 4(0.67%). 파트너별로는 klook 1.0%·agoda 0%·tripcom 0%. 이번 세션에서는 표준 이벤트 보고서(파트너 분해)까지만 확인했고 **페이지별 클릭 귀속(어느 페이지의 어느 CTA가 클릭됐는지)은 탐색 분석을 열지 않아 미확인** — 다음 회차에 GA4 탐색(페이지 경로 × 이벤트 이름, 필터 `affiliate_click`)으로 확인 필요.
  - **Search Console(`sc-domain:go2busan.com`)**: 7일(12/25~31) 클릭 **608**·노출 **23,558**·CTR **2.6%**·평균 **7.5위** / 28일(12/4~31) **1,141**·**46,873**·**2.4%**·**9.5위** — **1/1 데이터는 15:0x 기준 아직 미반영**(11:00와 동일).
  - **메일(go2busan.travel@gmail.com, `newer_than:2d`) 6건**: 짐캐리(`threadId 1a2d0203a80fcaf7`, SENT) **답장 없음** · 새 협업·제휴·광고·독자 문의 **0** · Klook Affiliates 뉴스레터(1/1 15:00)·Involve Asia 뉴스레터(12/31) 그대로. **임시보관함 3건(더베이101·다이아몬드베이·굿럭컴퍼니) 수정·발송하지 않았다.**
  - **광안리 드론·기상**: 공식 공지판(`gwangallimdrone.co.kr/notice`) 최신은 12/22 「2027 카운트다운 도시철도 연장」 그대로 — **1/2 취소·지연 공지 없음, 1월 프로그램 게시 없음**(15:0x 확인). Apple Weather 광안리: 19:00 0℃·맑음, 바람 22km/h(18~25), 강수 0% — 특보 API는 `alerts_available=false`로 특보 유무 미확인(오전 리서치: 부산 육상·앞바다 특보 전부 해제 유지).
  - **좋은날 운세 `/admin/` (15:0x, 30일)**: 오늘 **5명·PV 6·0원** / 어제(1/1) 11명·PV 12·0원 / 14일 299(고유 289)·0원 / **30일 729(고유 703)·4,200원·1건**(`intl_en_sin27`·구글) / **누적 1,776명·22,000원·12건**. AI 정상 1.3초 · 30일 손님 AI 호출 12건(해외 무료 6·해외 유료 6) 실패 0. 30일 깔때기: **타로 36→확인창 0 · 신년 5→0 · 이름·작명 1→0**. 신년 단계: /2027 열람 23·띠 누름 1·결과 5·결제 버튼 0. 30일 유입: 바로 679·구글 110·스레드(대만) 13·기타 12·광고 2.
- **PR [#1045](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1045)** — 브랜치 `content/jan2-local-food-luggage-20270102`, base main. **CI 2/2 SUCCESS · CLEAN(머지 대기).**
  - **① 깡통골목 원조 비빔당면 → `guides/kkangtong-market-food-guide/` EN·zh-TW**: 중구청 「맛있DAY」 `dataSid=248734`(2026-11-25 최종수정, 1/2 재확인) 기준 — 중구로 47번길 29 1층 · 051-254-4240 · 09:30–20:00 · 연중무휴 · 비빔당면/콩국수 · 원조·69년째. 새 `h3#wonjo-bibim-dangmyeon`을 `More local food stops` 맨 위에 추가, **할매유부전골(부평3길 29)과 다른 집** 한 줄 구분, 시간 09:30–20:00 ↔ 제3자 10:00–20:30·전화 0507-1451-4240 충돌 병기, 공개 방문 글(2021~2024) 요약(굵고 쫄깃한 당면, 매콤·짭짤한 양념, 따뜻하게 제공·멸치 육수 동반, 양 적음, 7,000~8,000원대). zh-TW `dateModified` 2027-01-02. **JA는 `kkangtong-market-food-guide` 페이지 자체가 없어(jagalchi-market·kkangtong-market-bath-shopping만 있음) 제외.**
  - **② 도날드 → `huinnyeoul-culture-village` EN·JA·zh-TW**: 새 `h2#where-to-eat`(마을에서 약 800m·도보 10~15분). Visit Busan `uc_seq=1133`(1/2 재확인) — 영도구 꿈나무길 267 1층 · 051-413-9990 · 11:00–19:30(LO 19:00) · 2인 세트 11,000원/3인 15,000원 · 35년·해물육수·뻥크림. **휴무 출처 충돌(Visit Busan 수·목·일 ↔ 2024~2026 방문 글 일요일만 ↔ 옛 시 자료) → `call 051-413-9990`**, 공개 후기 요약(2인 기본 양 적음·사리 선주문 필요, 달달한 소스·맵지 않음, 쫄면·뻥크림 호평, 주말 웨이팅), 옆 세진카서비스(꿈나무길 257) 30분 약 1,500원. 3개 언어 경고 콜아웃·Sources·`dateModified`(2026-12-24→2027-01-02) 갱신.
  - **③ WAYDE(Freehands) → `busan-luggage-storage` EN·`ja/guides/luggage-storage`·`zh-tw/guides/luggage-storage`**: Visit Busan 공식 `uc_seq=3083`(1/2 재확인) — 호텔↔김해공항·부산역·부산항 국제여객터미널 당일 배송·보관, 도착 ₩26,000부터/출발 ₩30,000부터(첫 짐), 최대 4개, **2개째부터 추가 요금 금액 미공개 → ‘예약 시 확인’**, 보관 무료, WhatsApp +82 10-8411-9729·wayde@waydeofficial.com·Instagram freehands_busan, 예약기간 2026-12-16~2027-12-31, 지연 추가요금 없음·최대 30분 대기. 3개 언어 공식 출처 추가(세 페이지 JSON-LD에 `dateModified` 필드 없음 → 날짜 무수정).
  - 검증: build 0 · public-quality **440쪽 0 findings** · seo-audit ERROR 0·WARN 16(기준선) · sitemap-hreflang WARN 3 · image-credit 0 errors · language-switch 1494 findings 0 · search-index OK(412/409) · sitemap_lastmod OK · Playwright 390×844: 8쪽 200·가로 넘침 0·JS 오류 0.
- **AdSense**: ‘검토 요청’ 미클릭 유지. **SNS**: 승인·발행 없음. **메일**: 발송·수정 없음.

### Claude 남은 일
1. **#1045 리뷰·머지** — 원조 비빔당면(EN·zh-TW), 도날드(흰여울 3개 언어), WAYDE(짐 가이드 3개 언어).
2. **후속 후보**: `this-week-in-busan` 차기 호(1/7~1/17), 부산올랭 QR 메뉴 가이드, JA 시장 가이드 신설 시 원조 비빔당면 편입, 초량갈비(TourAPI)·Klook 야경 투어 상품 개별 페이지 확인, GA4 탐색으로 `affiliate_click` 페이지별 귀속 확인.
3. **18:00 확인 포인트**: 광안리 1/2 드론쇼 19:00·21:00 진행·취소 공지(공식 공지판), GSC 1/1 반영, 좋은날 `/admin/` 저녁 수치.

## 2027-01-02 11:00 KST — 피클: 지도 생성기 기반 개미집 문화 항목 정정·광안리 1월 드론·모네 확인일 PR [#1043](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1043) + 내호냉면(우암동) 신규 가이드 PR [#1044](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1044)

- 기준: `main` `bbc68f87`(라이브, 사이트맵 432 URL). **main 머지·배포는 하지 않았다.** 열린 PR: 이번 회차 **#1043**(비Draft, CI 2/2 SUCCESS, CLEAN) · **#1044**(비Draft) + Draft **#1042**(이 PR로 대체 가능) · #1020·#1008·#996·#960·#948·#946 그대로.
- **11:00 실측 (Go2Busan, GA4 `a414338597p561839877`)**:
  - **오늘(1/2 11:0x 부분값)**: 이벤트 **112** · 총 사용자 **22** · `page_view` 26(22명) · `session_start` 22 · `first_visit` 20 · `guide_scroll` 15(8명) · `user_engagement` 11(9명) · **`affiliate_cta_view` 12 (klook 8(5명)·agoda 4(3명))** · `scroll` 3 · `click` 1 · `in_page_nav_click` 1 · `outbound_click` 1 · **`affiliate_click` 0 · `map_place_select` 0 · `reader_feedback_click` 0 · `partner_inquiry_click` 0**.
  - **어제(1/1 종일)**: 이벤트 **743** · 총 사용자 **153** · `page_view` 174(151명) · `session_start` 162(152명) · `first_visit` 132 · `user_engagement` 77(69명) · `guide_scroll` 66(37명) · **`affiliate_cta_view` 89 (klook 52(46명)·agoda 33(32명)·tripcom 4(2명))** · `scroll` 13 · `in_page_nav_click` 11(10명) · `outbound_click` 8(7명) · `click` 4 · `lang_suggest_click` 3 · `map_place_select` 3(2명) · `related_guide_click` 1 · **`affiliate_click` 0 · `reader_feedback_click` 0**.
  - **최근 7일(12/26~1/1)**: 이벤트 **5,093** · 사용자 **939** · `affiliate_cta_view` **599 (klook 383·agoda 192·tripcom 24)** · **`affiliate_click` 4 (klook 4)** · `map_click` 4 · `map_place_select` 3(2명) · `lang_suggest_click` 13 · `related_guide_click` 5 · `search_open` 3 · `search` 1 · `reader_feedback_click` 0.
  - **28일(12/5~1/1)**: 이벤트 **11,072** · 사용자 **2,115** · `affiliate_cta_view` **1,068 (klook 511·(not set) 284·agoda 246·tripcom 27)** · **`affiliate_click` 12 (klook 7·(not set) 4·tripcom 1)** · `map_click` 13 · `map_place_select` 3 · `related_guide_click` 13 · `reader_feedback_click` 0.
  - **Search Console(`sc-domain:go2busan.com`) — 12/31 반영됨**: 7일(12/25~31) 클릭 **608** · 노출 **23,558** · CTR **2.6%** · 평균 **7.5위**(전 회차 480·20,287·2.4%·8.0위 → 12/31 하루 +128클릭) / 28일(12/4~31) 클릭 **1,141** · 노출 **46,873** · CTR **2.4%** · 평균 **9.5위**(전 회차 980·42,387·2.3%·10위).
  - **메일(go2busan.travel@gmail.com, `newer_than:4d`) 6건**: 짐캐리(`threadId 1a2d0203a80fcaf7`) **답장 없음(SENT 1건)** · 새 협업·제휴·광고·Klook 제휴 문의 **0** · Klook Affiliates 뉴스레터(1/1 15:00, 1월 연장 투어 최대 15% 커미션 상향·유럽 20% 쿠폰 `27KLKEUTOUR20%` ~1/31·USJ 1+1) 1건 · Involve Asia 뉴스레터(12/31) 1건. **임시보관함 3건(더베이101·다이아몬드베이·굿럭컴퍼니) 수정·발송하지 않았다.**
  - **좋은날 운세 `/admin/` (11:1x, 세션 유지)**: **오늘 5명·PV 6·0원** / 어제(1/1) 11명·PV 12·0원. **최근 14일 299(고유 289)·0원** / **최근 30일 729(고유 703)·4,200원/1건**(`intl_en_sin27`·구글) / **누적 1,776명·22,000원·12건**. AI 정상 1.3초 · 30일 손님 AI 호출 12건(해외 무료 6·해외 유료 6) 실패 0. 30일 깔때기: **타로 36→확인창 0 · 신년 5→0 · 이름·작명 1→0**. 신년 단계: /2027 열람 23 · 띠 누름 1 · 결과 5 · 결제 버튼 0. 30일 유입: 바로 접속 679 · 구글 110 · 스레드(대만) 13 · 기타 12 · 광고 2.
- **PR [#1043](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1043)** — 브랜치 `fix/map-generator-beomil-jan-drone-20270102`, 커밋 `d62d61fa`, base main. **CI 2/2 SUCCESS · CLEAN.** (#1042 대체)
  - **① 지도 생성기**: `scripts/generate-busan-map.py`에 `CULTURE` 사전을 두고 place-19를 4개 언어 문화 항목으로 생성(EN “Beomil-dong nakgopsae food culture”·JA “凡一洞のナッコプセ文化”·zh-TW “凡一洞 낙곱새 飲食文化”·KO “범일동 조방낙지 음식문화”, 뱃지 “Branch not verified/支店未確認/分店尚未確認/지점 미확인”, 검색·길찾기·지도 표시 버튼 제거, 음식문화 가이드로 연결, KO는 영문 가이드에 `hreflang="en" lang="en"`). CI 카드 검사(카드마다 링크 3개 이상·마지막 링크=가이드 링크=JSON-LD URL)를 맞추려고 중립적 지도 링크 2개(범일동 열기·부산 낙곱새 검색)를 남겼다. `scripts/generate-busan-map-i18n.py`도 같은 `CULTURE`를 읽고 KO 동네 목록 라벨도 갱신. 4개 언어 지도 재생성, 같은 스크립트 두 번 실행 시 바이트 동일(CI `git diff --exit-code` 통과). `guides/busan-local-food-picks/index.html`은 `#gaemijip` → `#beomil-nakgopsae-context`로 바꾸고 TOC(`#gaemijip` 링크)도 함께 고침(잔존 0).
  - **② 광안리 드론 1월 프로그램 (EN·JA·zh-TW)**: `gwangalli-drone-show-viewing-tips` 제목·설명·H1·deck·표를 2027년 1월(1/2 소원 특급배송+레이저·1/9 안녕, 광안리·1/16 푸른 심해의 비밀+레이저·1/23 너의 꿈을 그려봐·1/30 계절의 틈, 19:00·21:00·1,100대·무료·수영구 12/29 발표·공식 공지판 1/2 미게시 확인)으로 교체. `gwangalli-neighborhood-guide` 3개 언어 `#winter-drone-times`에 1월 한 줄 추가.
  - **③ 모네와 인상파**: 확인일만 24 Dec 2026 → 2 Jan 2027(3개 언어 meta·JSON-LD·출처·편집 메모), `dateModified` 2027-01-02, `sitemap.xml` lastmod 3 URL 2027-01-02.
  - **EN 지도 30곳 vs 62곳**: 소스 원인 없음. 1/2 11:2x 라이브 확인 결과 EN `/guides/busan-map/`(쿼리 없음·있음 모두) 62카드·“62 places”, JA·zh-TW·KO도 62카드·핀 61·JSON-LD 62로 동일. 생성기 `P` 62개이며 커밋된 EN 지도가 생성기 출력과 일치. 옛 커밋 `c9919c86`(30곳 시절)의 캐시/오래된 사본을 본 것으로 보임.
  - 검증: build 0 · public-quality 437쪽 0 findings · seo-audit ERROR 0·WARN 16(기준선) · sitemap-hreflang WARN 3(기준선) · image-credit 0 errors · language-switch 0 · 지도 CI 파이썬 검사 4개 언어 통과.
- **PR [#1044](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1044)** — 브랜치 `content/naeho-naengmyeon-uamdong-20270102`, 커밋 `33228b33`(+HANDOFF), base main.
  - **신규 `guides/naeho-naengmyeon-uamdong/` EN·JA·zh-TW** (우암동 첫 가이드): Visit Busan `uc_seq=2428`·남구청 공식 블로그(2026-03-28) 기준. 주소 우암번영로26번길 17(우암시장 골목) · 051-646-6195 · 10:30–19:00(LO 18:30)·연중무휴(Google Maps는 18:30 마감 표기 병기) · 냉면 소 11,000/대 13,000 · 밀면 8,000/9,000 · 비빔밀면 8,500/9,500 · 양념가오리회 13,000 · 만두 6,000(일부 2026 방문글은 더 높은 가격 → 태블릿 확인 안내). 1919 흥남 내호리 ‘동춘면옥’ → 1952 우암동 → 4대째(Visit Busan 헤더 ‘1953’ ↔ 본문·남구 1919/1952 차이 명시). 냉면/밀면 차이(같은 육수·고명, 면 배합 7:3), 한우 사골 7시간·이틀마다 육수. 방문객 공개 후기(2024~2026) 요약: 온육수·슴슴한 냉육수(식초·겨자)·쫄면 같은 면·비빔밀면 인기·양념가오리회 호불호·만두·CatchTable 대기·작은 매장 2곳·주차 3~4대 협소·노포 내부. **기자 이름·1인칭 시식·리뷰 문장 복사 없음.**
  - **교통(2 Jan 2027 `maps` 확인)**: 부산역에서 26번(감만동 방향) 17분·10정거장 → Nambu Jungang KFCC 하차 후 도보 3분, 총 32분·₩1,550(Google Maps) · 택시 12분·4.2km(TMAP) · 도보 74분·4.8km(Kakao). 카카오맵 `place.map.kakao.com/11023144`·Google Maps 링크. 사하구 괴정동 동명 ‘내호냉면’ 주의 문구.
  - 이미지: Wikimedia `Busan_Milmyeon_20200522_001/002.jpg`(Mobius6, CC BY-SA 4.0, 기등록·요리 예시 표기). `busan-milmyeon-history` 3개 언어에 새 가이드 링크, `guides/index.html` 3개 언어 목록, `sitemap.xml` 3 URL(hreflang EN/JA/zh-TW·lastmod 2027-01-02), `search-index.json` 3건(409→412).
  - 검증: build 0 · public-quality **440쪽 0 findings** · seo-audit ERROR 0·WARN 16(새 쪽 경고 0) · search-index coverage OK · sitemap_lastmod OK · image-credit 0 · language-switch 0 · guide-directory pass.
- **AdSense**: ‘검토 요청’ 미클릭 유지. **SNS**: 승인·발행 없음. **메일**: 발송·수정 없음. **좋은날**: 이번 회차 별도 PR로 진행. Klook 1월 캠페인 쿠폰 `27KLKEUTOUR20%`(유럽 투어 20% 최대 1만원, ~1/31)는 **제휴 파트너 메일 원문으로 확인됨**(1/1 15:00 메일).

### Claude 남은 일
1. **#1043 리뷰·머지** — 지도 생성기 수정(place-19 문화 항목)과 4개 언어 지도 재생성분 확인. 머지되면 **Draft #1042는 닫아도 됨**(같은 내용을 생성기로 처리·CI 통과).
2. **#1044 리뷰·머지** — 내호냉면 신규 가이드 3개 언어, `busan-milmyeon-history` 링크, sitemap/search-index 추가 확인. 렌더 시 CJK 제목·표 넘침 확인.
3. **후속**: `this-week-in-busan` 차기 호(1/7~1/17), 부산올랭 QR 메뉴 가이드, 깡통골목 원조 비빔당면(오늘 미착수), 도날드(영도), Klook 야경 투어 상품 확인.
4. **18:00 확인 포인트**: 광안리 1/2 드론쇼 정상 진행·취소 공지(공식 공지판), GSC 1/1 반영, 좋은날 `/admin/` 저녁.

## 2027-01-01 18:00 KST — 피클: 담미옥 2025 빕구르망 정정 + 빠른 보너스 2곳 승격 PR [#1039](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1039) (춘하추동밀면 JA·zh-TW, 해풍횟집 EN·JA)

- 기준: `main` `d2f3989a`(라이브, 사이트맵 432 URL). **main 머지·배포는 하지 않았다.** 열린 PR: 이번 회차 PR 1건(base main) + Draft #1020·#1008·#996·#960·#948·#946 그대로. AdSense '검토 요청' 미클릭, SNS 초안 미발행.
- **18:00 실측 (Go2Busan, GA4 `a414338597p561839877`)**:
  - **오늘(1/1 18:0x 부분값)**: 이벤트 **438** · 총 사용자 **95** · `page_view` 107(94명) · `session_start` 101(94명) · `first_visit` 75 · `user_engagement` 41(36명) · `guide_scroll` 40(20명) · **`affiliate_cta_view` 47 (klook 29(26명)·agoda 18(17명))** · `in_page_nav_click` 8(7명) · `outbound_click` 7(6명) · `scroll` 6(6명) · `map_place_select` 3(2명) · `click` 2 · `lang_suggest_click` 1 · **`affiliate_click` 0 · `reader_feedback_click` 0 · `partner_inquiry_click` 0(이벤트 목록에 없음)**. (11:0x 47명/218 → 15:1x 76명/354 → 18:0x **95명/438**.)
  - **어제(12/31 종일)**: 15:00 실측과 동일 — 이벤트 **1,241** · 사용자 **228** · `affiliate_cta_view` 179(klook 122·agoda 52·tripcom 5) · `affiliate_click` 0.
  - **최근 7일(12/25~31)·28일(12/4~31)**: 15:00 실측과 동일 — 7일 **4,880이벤트·890명·cta 579·affiliate_click 7(klook 6·tripcom 1)**, 28일 **10,511이벤트·2,015명·cta 990·affiliate_click 12(klook 7·(not set) 4·tripcom 1)**.
  - **Search Console(`sc-domain:go2busan.com`)**: 7일(12/24~30) 클릭 **480** · 노출 **20,287** · CTR **2.4%** · 평균 **8위** / 28일(12/3~30) **980** · **42,387** · **2.3%** · **10위** — **12/31 데이터는 18:0x 기준 아직 미반영**(15:00과 동일).
  - **메일(go2busan.travel@gmail.com, `newer_than:2d` 6건 — 협업·문의·애드센스 0)**: **짐캐리(`business@zimcarry.net`, thread `1a2d0203a80fcaf7`) 답장 없음**(16:22 발송 메일 1통 그대로). Klook Affiliates(15:00) 「신년 캠페인 — 유럽 투어 커미션 5→15%·전세계 투어 5→7.5% 상향(1/31까지), 유니버설 스튜디오 재팬 1+1, 신년 쿠폰」 프로모션과 Involve Asia 뉴스레터(12/31)뿐. **임시보관함 초안 3건(더베이101·다이아몬드베이·굿럭컴퍼니) 그대로 — 건드리지 않음.**
  - **기상청 18:00 특보**: **강풍주의보 부산(동부·중부·서부) 1/1 17:00 해제**(연합 16:59). **풍랑주의보 남해동부앞바다(부산앞바다) 유지 — 해제예고 2일 새벽(03~06시)**. 풍랑경보 남해동부먼바다(중간) 해제예고 3일 낮(12~15시), 바깥먼바다 3일 늦은 오후(15~18시). 한파주의보 부산 없음(1/1 10:00 해제 유지). 18시 부산 -3℃·체감 -9℃, 1/2 -4~2℃.
  - **공지**: **광안리 M 드론×레이저쇼 1월 프로그램 공개(수영구 발표, 12/29~1/1 보도)** — 1/2 「소원 특급 배송」·1/9 「안녕, 광안리」·1/16 「푸른 심해의 비밀」·1/23 「너의 꿈을 그려봐」·1/30 「계절의 틈」, 동절기 19:00·21:00. **공식 홈페이지 공지 목록은 아직 12/22가 최신**(새 공지 없음). e-Arrival 공식 페이지 변동 없음(`'26.12.14 ~ '27.1.25`, 변동 가능 문구 유지 — 1/25 정정 유효). 모네와 인상파 가이드(1/2 개막·월 휴관·2/7·2/10·3/2 휴관) 정정 필요 없음(1/4는 월요일 휴관).
  - **좋은날 운세 `/admin/` (18:1x, 30일)**: **오늘 10명·PV 10·0원** / 어제 190·PV 203·0원. **14일 303(고유 294)·0원** / **30일 772(고유 747)·4,200원/1건**(`intl_en_sin27`·구글) / **누적 1,772명·22,000원·12건**. AI 정상 1.2초 · 30일 손님 AI 호출 12건(해외 무료 6·해외 유료 6) 실패 0. 30일 깔때기: **타로 37→확인창 0 · 신년 5→0 · 이름·작명 1→0**. 신년 단계: /2027 열람 26·띠 누름 1·결과 5·결제 버튼 0.
- **이번 회차 Go2Busan PR [#1039](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1039) — 담미옥 2025 빕구르망 정정 + 빠른 보너스 2곳 승격** (브랜치 `fix/dammiok-2025-quick-bonus-20270101`, 커밋 `811d1778`, base main). **머지 대기.**
  - **① 담미옥 미쉐린 정정(EN·JA·zh-TW `busan-pyeongyang-naengmyeon`)**: 2025년 부산 빕구르망 **19곳** 명단(2025-02-20 발표, 미쉐린 2025 발표 기사 + 복수 보도 대조)에 담미옥이 **포함**돼 있음을 재확인 → "2024 선정, 2026 명단 없음"을 **"2024·2025 선정, 2026 명단 없음"**으로 본문·Before you go·출처 3개 언어 모두 정정(출처에 2025년 발표 링크 추가).
  - **② 춘하추동밀면 서면본점 → JA·zh-TW `seomyeon-neighborhood-guide`** 밀면 문단 뒤 문단 추가. Visit Busan `uc_seq=108`(2027-01-01 확인): 부산진구 서면문화로 48-1 · 051-809-8659 · 10:00–22:00 · 대표 밀면·만두. 2026 방문글은 10:00–21:30(겨울 21:00)로 달라 **충돌 병기**. 공개 메뉴(2026, 공식 아님): 밀면·비빔밀면 ₩9,000·특 ₩11,000·만두 ₩7,000. 서면역 9번 출구 도보 약 4분. `dateModified` 2027-01-01.
  - **③ 해풍횟집 → EN·JA `sujeong-market-pork-head-suyuk` `#haepung-hoetjip` 추가**, H2를 "Three more Sujeong-dong stops: Jinyeok Milmyeon, Sumi Sikdang and Haepung Hoetjip" / 「水晶洞でもう3軒…」로 변경. 부산 동구 진성로9번길 62(수정동 153, 1층) · 051-464-2231 · DiningCode 10:00–22:30(공개 목록, 전화 미확인) · 공개 스냅샷 메뉴 물회 ₩12,000·지리탕 ₩15,000·회덮밥 ₩8,000(공식 아님) · 구주소 수정동 139-3 주의 · 부산진역 약 160m · 2026-02 지면 소개(수정동 25년, 여름 물회·겨울 우럭탕) 요약. **기자명·기사 제목·책 제목 없음, 미방문 1인칭 없음.**
  - `sitemap.xml` lastmod 4 URL(seomyeon JA·ZH, sujeong EN·JA) 2027-01-01. `research/park-jongho-food-backlog.md`(워크스페이스) 상태·검증 로그 갱신. **신발원(JA·zh-TW 누락)·남타이 누들(JA 누락)은 붙일 JA·zh-TW 섹션을 정하지 못해 다음 회차 후보로 유지.**
  - 검증: build exit 0 · public-quality-audit **437쪽 0 findings** · seo-audit ERROR 0·WARN 기준선 · sitemap-hreflang WARN 3(기존) · image-credit --strict 0 errors · language-switch 0(1,488) · sitemap_lastmod ok · Playwright 수정 7쪽 1280/390 가로 넘침 0·JS 오류 0·HTTP 200.

### Claude 남은 일
1. **이번 회차 PR 리뷰·머지** — 담미옥 2025 빕구르망 문구(3개 언어)와 춘하추동밀면(JA·ZH 서면 가이드)·해풍횟집(EN·JA 수정동 가이드) 렌더 확인.
2. **18:00 확인 포인트**: 풍랑주의보 부산앞바다 해제(2일 새벽 03~06 예고) 여부, 1/2 모네와 인상파 개막, 광안리 1월 드론 프로그램 반영(현재 사이트 `gwangalli-drone-show-viewing-tips`·`this-week-in-busan`에 1월 주제 미반영 — 다음 회차 승격 후보), GSC 12/31 반영 여부, 좋은날 1/1 저녁.
3. 다음 회차 후보: 신발원·남타이 누들 언어 확장 · 광안리 1월 드론 프로그램(수영구 발표) 반영 · Go2Busan P2 모바일(G6~G11) · `this-week-in-busan` 차기 호(1/7~1/17) · AdSense '검토 요청'은 스미스님 승인 전 미클릭.

## 2027-01-01 15:00 KST — 피클: 평양냉면 가이드에 담미옥·기장첫냉면 보강 PR [#1036](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1036) + 수정동·해운대 EN·JA 승격 PR [#1037](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1037)

- 기준: `main` `2b127bdd`(라이브, 사이트맵 429 URL — #1034 `/ko/` 맛집 지도·보강 머지). **main 머지·배포는 하지 않았다.** 열린 PR: 오늘 새 PR 2건(#1036·#1037, 둘 다 base main) + **#1035** (`feat/ko-food-quality-polish-20270101`, 스미스님 승인 대기, `/ko/` 맛집 퀄리티 보강) + Draft #1020·#1008·#996·#960·#948·#946. **#1035와 충돌하는 `ko/guides/*` 파일은 건드리지 않았다.**
- **15:00 실측 (Go2Busan, GA4 `a414338597p561839877`)**:
  - **오늘(1/1 15:1x 부분값)**: 이벤트 **354** · 총 사용자 **76** · `page_view` 85(75명) · `session_start` 80(75명) · `first_visit` 59 · `user_engagement` 32(28명) · `guide_scroll` 31(16명) · **`affiliate_cta_view` 43 (klook 27(24명)·agoda 16(15명))** · `in_page_nav_click` 8(7명) · `outbound_click` 6(5명) · `scroll` 5 · `click` 2(2명) · **`map_place_select` 2(1명)**(Leaflet 지도 첫 상호작용) · `lang_suggest_click` 1 · **`affiliate_click` 0 · `reader_feedback_click` 0**. (11:0x 47명/218 → 15:1x 76명/354.)
  - **어제(12/31 종일)**: 11:00 실측과 동일 — 이벤트 **1,241** · 사용자 **228** · `affiliate_cta_view` **179 (klook 122·agoda 52·tripcom 5)** · `affiliate_click` 0.
  - **최근 7일(12/25~31)·28일(12/4~31)**: 11:00 실측과 동일 — 7일 **4,880이벤트·890명·cta 579·affiliate_click 7(klook 6·tripcom 1)**, 28일 **10,511이벤트·2,015명·cta 990·affiliate_click 12(klook 7·(not set) 4·tripcom 1)**.
  - **Search Console(`sc-domain:go2busan.com`)**: 7일(12/24~30) 클릭 **480** · 노출 **20,287** · CTR **2.4%** · 평균 **8위** — **12/31 데이터는 15:04 기준 아직 미반영**(11:00와 동일). 28일 980·42,387·2.3%·10위.
  - **메일(go2busan.travel@gmail.com, `newer_than:2d`) 2건 — 모두 프로모션 뉴스레터, 협업·문의·애드센스 0**: ① Klook Affiliates(1/1 15:00) 「신년 캠페인·투어 커미션 최대 15% 상향·유니버설 스튜디오 재팬 1+1」 ② Involve Asia(12/31 20:41) KKday 프로모션.
  - **기상청 15:04 특보**: **한파주의보 부산 없음(1/1 10:00 해제 유지)**. **강풍주의보 부산(동부·중부·서부) 유지** — 발표 12/31 23:00·발효 1/1 01:00·해제예고 **2일 새벽 03~06시**. **풍랑주의보 남해동부앞바다(부산앞바다) 유지** — 해제예고 2일 새벽 03~06시. 풍랑경보 남해동부먼바다(중간·바깥) 유지. (특보 표에 추가 변동 없음.)
  - **공지(15:05~15:10)**: 광안리 M 드론×레이저쇼 최신 공지 12/22·12/17 그대로 — **1월 공연 프로그램 아직 미게시, 취소·지연 없음**. 해운대블루라인 최신 94 그대로. 송도해상케이블카 페이지 "현재 케이블카 운영중"(실시간 운영시간 수치는 스크립트 로딩). **e-Arrival 공식 페이지 그대로: `'26. 12. 14. ~ '27. 1. 25.(Mon)`, 변동 가능 문구 유지 — 정정 유효.**
  - **좋은날 운세 `/admin/` (15:0x, 세션 유지·30일)**: **오늘 8명·PV 8·0원** / 어제 190·PV 203·0원. **최근 14일 301(고유 292)·0원** / **최근 30일 770(고유 746)·4,200원/1건**(`intl_en_sin27`·구글) / **누적 1,771명·22,000원·12건**. AI 정상 1.3초 · 30일 손님 AI 호출 12건(해외 무료 6·해외 유료 6) 실패 0. 30일 깔때기: **타로 37→확인창 0 · 신년 5→0 · 이름·작명 1→0**. 신년 단계: /2027 열람 25·띠 누름 1·결과 5·결제 버튼 0.
- **이번 회차 Go2Busan PR [#1036](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1036) — 평양냉면 가이드에 담미옥·기장첫냉면 추가 (EN·JA·zh-TW)** — 브랜치 `content/pyeongyang-naengmyeon-dammiok-gijang-20270101`, 커밋 `bfc91cca`, base main. **머지 대기(CI 확인 필요).**
  - **범위 변경**: 페이지 제목·H1·브레드크럼·Article JSON-LD·hero meta를 **"Haeundae, Suyeong & Nampo"**로 확장(EN title 64자, JA 42자, ZH 38자 — SEO 경고 없음). `dateModified` 2027-01-01, hero meta "OFFICIAL LISTINGS CHECKED 1 JAN 2027".
  - **① 담미옥(중구 중앙동) `#dammiok`**: 중구청 공식 문화관광 「맛있DAY」(2026-11-25 최종수정, 1/1 확인) — 중구 해관로 82-1 1·2층 · 051-710-5318 · 11:00–15:00 / 17:00–21:00 · 명절 휴무 · 평양냉면·양지곰탕. **주소 충돌 해소**: 2026년 4월 개금동(복지로 15) → 중앙동 이전(6/12 지면·ONNA 기사), Visit Busan 음식페이지(uc_seq=1910)는 옛 개금동 주소 그대로임을 근거로 명시. **미쉐린 정정(중요)**: 2024년 부산 가이드에서 빕구르망 신규 선정됐으나 **2026 가이드 부산 빕구르망 20곳 명단에 없음**(2/26 발표, 1/1 미쉐린 빕구르망 목록 재확인). Visit Busan 미쉐린 페이지·일부 지도는 "빕구르망·부산진구"로 남아 있음(옛 주소 기준)을 병기. 메뉴 가격은 공식 아님: 평양냉면(물/비빔) ₩13,000 · 들기름메밀면 ₩12,000 · 양지곰탕 ₩12,000 · 녹두전온반 ₩12,500 · 어복쟁반 ₩45,000(2026-11~2027-01 공개 스냅샷), 기본 면 80% 메밀·100% 면은 추가금(6월 기사). 리뷰 요약(육향·깊은 육수, 메밀면, 편육·백김치·지단, 녹두전·수육, 점심 웨이팅·회전, 혼밥 편함). 중앙역 약 270m·남포역 약 370m(지도 정보).
  - **② 기장첫냉면(수영구 남천동) `#gijang-cheot`**: 남천바다로 18 보광빌딩 1층 102호(남천동 26-21) · 051-624-9889 / 0507-1426-9895 · 금련산역 약 150m(2~3분) · 2025년 4월 개업(인허가 3/7). **청화백 돼지국밥(101호)과 같은 매장·출입구·키오스크 공유, 교차 주문 가능** 명시. 상호 유래: 1800년대 초 기장 유배 문인 심노숭(심노승)의 《효전산고》 냉면 기록(6월 기사), 청화백 김은석 대표 운영. **영업시간 충돌 병기**: 점심 11:00 또는 11:30 시작 ~ 15:00, 저녁 17:00–20:00, 브레이크 15:00–17:00, LO 19:00~19:40 → 전화 확인 안내. 100% 순메밀(속쌀 자가제분)·백자 그릇, 메뉴(2025-07 방문글, 공식 아님): 냉면 3종 ₩13,000·냉면수육세트 ₩18,000·만두 ₩9,000/₩5,000.
  - 3개 언어 "Plan a day"에 중구/남포·남천 불릿 추가, "Before you go"에 미쉐린 상태 변동 주석, 출처에 중구청 맛있DAY·미쉐린 빕구르망 목록·2024 발표·Visit Busan 옛 담미옥 페이지·공개 스냅샷 추가, FAQ 2문항 신설(남포 근처 평냉 / 수영구 100% 메밀) + FAQPage JSON-LD 동기화, 첫 FAQ 답변 확장. `search-index.json` 3건, `sitemap.xml` lastmod 3 URL 2027-01-01. **공개 본문에 기자 이름·책·기사 제목/URL·신문사명 없음.** 검증: build 0 · public-quality-audit 434쪽 0건 · seo-audit ERROR 0·WARN 16(기준선) · language-switch 0 · image-credit 0 errors · sitemap_lastmod ok.
- **이번 회차 Go2Busan PR [#1037](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1037) — zh-TW 신문 맛집 3곳을 EN·JA로 승격 + HANDOFF** — 브랜치 `content/sujeong-haeundae-en-ja-20270101`, base main. **머지 대기.**
  - **① 양산국밥(해운대 중동)** → `haeundae-food-guide` EN·JA, gukbap 섹션에 h3 `#yangsan-gukbap` 추가(섹션 제목 "6. Two gukbap stops…"/「海雲台のクッパ：海雲台駅前と中洞」로 변경, 순번 7 유지). Visit Busan `uc_seq=2903`(1/1 확인): 좌동로10번길 75 · 1551-3544(관광공개 0507-1358-3544) · 08:00–21:00 · 명절 휴무(관광공개는 연중무휴 병기) · 토렴국밥 ₩12,000·밀면 ₩11,000 · 주차 가능 · 중동역 약 400~440m. 1996년 개업(2019년 지역 돼지국밥 특집), 3대째 운영·유기(놋)그릇·토렴 설명, 리뷰 요약(맑고 텁텁하지 않은 국물·감칠맛·수육백반·점심 웨이팅).
  - **② 진역밀면(동구 수정동)** → `sujeong-market-pork-head-suyuk` EN·JA, 새 H2 `#milmyeon-and-noodles` → h3 `#jinyeok-milmyeon`: 진성로9번길 12 1층(수정동 210-5) · 051-468-1313 · 매일 11:00–20:00·브레이크 15:00–16:30·LO 19:50(Kakao) ↔ Google 11:00–21:00 **충돌 병기** · 인허가 1993 · 물·비빔밀면 ₩7,500·만두 ₩7,000(3알 ₩4,000)·칼국수 ₩7,000·들깨칼국수 ₩9,000(2026-11 스냅샷) · 부산진역 약 190m · 자가제면·리뷰 요약(탄력 면·한방 향 은은한 육수·만두·점심 웨이팅·회전).
  - **③ 수미식당(동구 수정동)** → 같은 H2 안 h3 `#sumi-sikdang`: 인허가 1994 · **주소 충돌 병기**: 고관로 109-9(다수 목록·2021 인허가) ↔ 고관로 117 2층(2026 인허가 스냅샷·지도 1건) · 051-467-9509 · **영업시간 3계열 충돌 병기**(11:30–22:00 토 17:00~ 일 휴무 / 11:30–21:30 / 매일 10:00–22:00) → 전화 확인 안내 · **남구 동명이업소 주의 문구** · 낮 밥집/밤 해산물 선술집(6월 기사 아님 2월 기사)).
  - `dateModified` 2027-01-01, hero meta 확인일 2027-01-01, "Before you go" 주의 항목, 출처에 공개 목록·인허가 기록, `sitemap.xml` sujeong EN·JA lastmod 2027-01-01. **공개 본문에 기자 이름·기사 제목/URL·신문사명 없음.** 검증: build 0 · public-quality-audit 434쪽 0건 · seo-audit ERROR 0·WARN 16 · language-switch 0 · image-credit 0 errors · sitemap_lastmod ok.
- **이번 회차 좋은날 운세 PR [#237](https://github.com/xkrrudfbs45-afk/joeunnal/pull/237) — 모바일 UI P2 J7~J10** — 브랜치 `ui/mobile-p2-20270101`, 커밋 `ec09883`, base main. **`api/`·가격·결제·`vercel.json`·사이트맵 무수정.** `npm test` **239 pass·0 fail** (신규 `tests/mobile-ui-p2-20270101.test.js` 3개 포함), Vercel SUCCESS.
  - **J7** JA·TW 홈 H1 인라인 26px 제거(전역 h1 30px), ≤480px에서 `.hero` 세로 배치·초상 76×96·H1 전폭 29px·`word-break:auto-phrase`.
  - **J8** JA·TW `/2027/` `#stks27` 고정 CTA를 같은 스크립트로 통일: `window.scrollY>240` 이후 & `#s27`이 화면 밖일 때만 표시(로드 직후 골드 링크 가림 제거). 기존 동작을 고정하던 `tests/tw-2027-mobile-cta.test.js`·`tests/ja-ksaju-conversion.test.js`도 갱신.
  - **J9** `#resultBridge` 배경: JA `rgba(20,16,10,.30)` 어두운 반투명 → 불투명 `linear-gradient(180deg,#FBEDC8,#FFFDF8)`+테두리 `rgba(184,138,59,.6)`(TW도 동일 불투명). 문구·구조·CTA 무변경.
  - **J10** 공통 푸터 `footer a{color:var(--muted)}` → `display:inline-flex;align-items:center;min-height:44px;padding:0 3px` (119쪽 일괄).
- **AdSense**: ‘검토 요청’ 미클릭 유지. **SNS**: 12/31 초안 6건 draft 그대로, 1/2~1/14 예약 공백 유지(1/2~1/8 초안 #1028 Draft). **새 언어 없음.**
- **Klook 집중 방침(1/1 13:26 스미스님)**: "클룩만하자 그럼 지금은 좀더성장시키자" — Trip.com/Agoda 병행은 유지하되 Klook CTA·상품 발굴 우선, **Involve Asia KKday 가입/링크 추가 금지**.

### Claude 남은 일
1. **PR #1035**(`/ko/` 맛집 퀄리티 보강) — 스미스님 승인 후 머지. #1036·#1037은 `ko/`를 건드리지 않았으므로 #1035와 파일 충돌 없음(둘 다 base main 2b127bdd). 머지 순서는 자유.
2. **PR #1036 리뷰·머지** — `busan-pyeongyang-naengmyeon` EN·JA·zh-TW 새 섹션 2개(담미옥·기장첫냉면) 렌더 확인. 특히 담미옥 미쉐린 표기(2024 빕구르망, 2026 명단 제외)와 제목 변경(hreflang 클러스터는 그대로) 확인.
3. **PR #1037 리뷰·머지** — `haeundae-food-guide`(양산국밥 3개 언어? EN·JA만), `sujeong-market-pork-head-suyuk` EN·JA 새 섹션 확인. zh-TW 신문 가이드는 그대로.
4. **좋은날 PR #237 리뷰·머지** — J7~J10. 머지 후 `/ja/`·`/tw/` 홈 H1 줄 수, 푸터 링크 터치 영역(44px), `/ja/tarot/` 결과 브릿지 카드, `/tw/2027/` 상단에서 `#stks27` 미표시→스크롤 후 표시 확인.
5. **18:00 확인 포인트**: 강풍·풍랑주의보 해제(2일 새벽 03~06 예고) 여부, 1/2(토) 모네와 인상파 개막·초매식 06:30, 광안리 1월 드론 프로그램 공지, GSC 12/31 반영 여부, 좋은날 `/admin/` 1/1 저녁.
6. 다음 회차 후보: Go2Busan P2 모바일(G6~G11) · 좋은날 J7~J10 · `this-week-in-busan` 차기 호(1/7~1/17) · 부산올랭 QR 메뉴 가이드 · 체크리스트 다음 후보(88수육 계열 지도 핀, 면옥향천·중앙모밀·무스비 등 3개 언어 있으나 지도 핀 없음) · AdSense ‘검토 요청’은 스미스님 승인 전 미클릭.

## 2027-01-01 13:30 KST — 피클: /ko/ 맛집 가이드 퀄리티 업그레이드 (해운대·광안리·깡통시장 보강, 번역 흔적 제거, 면책 통합, 사진 6장) — PR 대기

- 기준: `main` `2b127bdd`(라이브). 브랜치 `feat/ko-food-quality-polish-20270101`. **main 머지·배포는 하지 않았다.** AdSense ‘검토 요청’ 미클릭, SNS 초안 미발행.
- **scope: `/ko/guides/` 8쪽 HTML 전부 + `assets/data/search-index.json` 4건** (신규 URL·새 언어 없음).
- **① 해운대 맛집 가이드 보강 (`ko/guides/haeundae-food-guide/`)**
  - 해운대시장: 시장 일대 주소(구남로41번길 22-1·중동1로 42-16), 문의 051-746-3001, 해운대시장 공영주차장(구남로29번길 20-11, 30분 1,500원·10분당 500원, 08:00~22:00) 추가. 상국이네(구남로41번길 40-1, 10:00~01:00·수요일 휴무, 떡볶이·순대 5,500~6,000원·김밥 4,000원·어묵·튀김 1,500원 안팎 — 2026년 4~9월 방문자 글), 승기찹쌀씨앗호떡(2,500원·치즈 3,000원), 곰장어 소 4만 원대, 공개 후기 요약. 비짓부산 한국어 링크.
  - 포장마차촌: 비짓부산 기준 해운대역 5번 출구 도보 15분·해운대해수욕장 공영주차장·수조 해수 안내 추가, 한국어 비짓부산 링크(uc_seq=316).
  - 팔팔양대창: 메뉴 표(모둠 A 5만8천~6만 원, 모둠 B·C 5만3천~5만6천 원, 돌판양념구이 5만~5만3천 원, 한우곱창전골 2만2천~3만2천 원, 특양볶음밥 1만 원·곱창라면 8,000원 — 2026년 10~12월 공개 메뉴), 영업 16:30~23:00·라스트오더 22:00~22:30(안내처 차이), 전화 2개, 네이버·캐치테이블 예약, 바석·1인분 주문, 전용 주차 없음, 8~12명 단체석·유아의자·반려동물·포장·배달, 공개 후기·평점(네이버 4.8대 1,400여 건·카카오맵 4.3~4.5 80여 건).
  - 금수복국: 비짓부산 게시 표(주소·전화·1층 24시간·2층 11:00~15:00/17:00~22:00 마감 13:30/20:30·까치복국 22,000/23,000원(특 26,000/27,000) 등), 다른 등록정보(은복국 15,000/16,000·밀복국 22,000/23,000선) 병기, 1층 현장 대기·2층 전화 예약·전용 주차장·발렛(후기 기준 무료)·셀프바 없음, 후기 요약(맑은 지리·콩나물·미나리·두툼한 살).
  - 박옥희할매집원조복국: 비짓부산·부산올랭 기준 24시간·연중무휴(일부 정보 설·추석 휴무), 은복 13,000·밀복 22,000·참복 40,000원(다른 공개 메뉴 밀복 21,000·까치복 22,000), 수육·찜 가격, 순살복튀김 1인 13,000원 안팎, 앞뒤 주차·예약 가능·창가 오션뷰·주말 아침 대기, 같은 골목 유사 상호 주의(달맞이길62번길 28), 후기 요약(마늘 향 호불호·밑반찬·복튀김 1인분).
  - 해운대원조할매국밥: 메뉴 표(소고기·선지국밥 9,500, 따로 10,000, 국수 9,500, 곱배기 11,000/12,000, 국수사리 3,000·선지추가 4,000, 수육 25,000/35,000 — 2026년 9~12월 공개 메뉴·방문자 글), **부산올랭 08:00~21:00 ↔ 네이버·방문자 글 수요일 휴무·24시간(브레이크 03:30~04:30·15:30~16:30) 충돌 병기**, 전용 주차 4대·구남로 공영주차장, 혼밥·셀프바·포장·택배, 1962 경주식당·2021 재건축, 후기·평점(네이버 4.35 3,900여 건·구글 4.0 2,500여 건), 33번지 본점 주의.
- **② 광안리 가이드 보강 (`ko/guides/gwangalli-neighborhood-guide/`)**: `#millak` 신설 — 민락회타운(수영구 민락수변로 1·051-757-3000·09:00~02:00·1층 활어시장→2~10층 횟집·상차림 1인 5,000원 안팎·주문 전 4가지 확인·kg/무게·손질 포함 여부·머리뼈 매운탕·주차 314면 10분 300원·광안역 3번 출구 18분·버스) / 민락어민활어직판장(광안해변로312번길 60·051-753-0200·점포별 10:00~21:00 안팎·한국관광공사 회 구매 시 주차권·주차 등록 1시간·입구 시세표·2~3곳 비교·초장집 상차림 1인 5,000원·쥐치간) / 민락수변공원 2023-07-01 금주구역(과태료 5만 원, 음식·회 취식 가능, 반려동물 불가 — 비짓부산). `해초비빔밥 재료(해초비빔밥)` 중복 괄호 제거.
- **③ 깡통시장 가이드 (`ko/guides/kkangtong-market-food-guide/`)**: 비짓부산·중구청 한국어 링크로 교체(부평깡통시장·부평깡통야시장), 야시장 19:30~24:00(비짓부산·중구청)/23:30(한국관광공사) 병기·우측통행 안내, 시장 09:00~20:00·문의 051-243-1128·공영노상주차장·부평공영주차장, `편집 메모` 문단 제거.
- **④ 기타 ko 가이드**: 범어사 — 금정구 문화관광 ‘한눈에 보는 금정맛집’(2027-01-01) 공식 표(감나무집·경주집·유씨집·풍년오리박사: 주소·전화·메뉴) + 감나무집 공개 가격·영업(1인 23,000원 안팎, 12:00~21:00, 화·수 휴무) 추가, 1280px에서 표지 이미지(width=1400)로 가로 170px 넘치던 기존 결함 수정(style max-width 100%). 동래 — `한국관광공사 안내(영문)` → 허심청 공식 홈페이지, 하단 ‘이 가이드에 대해’를 상단으로 통합. 영도 — 비짓부산 `(영문)` 2건을 한국어 페이지(흰여울 uc_seq=255 / 태종대 258 / 다누비열차 542)로 교체, 하단 면책 제거·상단 통합. 1월 행사·북극곰축제 — 하단 번역 안내 문구만 정리.
- **⑤ 번역 흔적·면책 정리**: 8쪽 모두 하단 `영문판 가이드를 바탕으로 한국어로 옮기고…` 제거(8→0), `(영문)` 라벨 7→0, `부산 다국어 메뉴판 서비스상` 2→0. 상단에 `이 가이드에 대해` callout 1개로 면책 통합(해운대·광안리·깡통시장·동래·영도). main 본문(script 제외) 카운트: 확인하세요 62→55, 방문기 6→1, 참고용 2→0, 출발 전 9→7, 당일 확인 6→4. 남은 ‘확인하세요’는 전화·번지·상차림비 확인 같은 구체 지시.
- **⑥ 합법 사진 6장 추가(가이드당 2장, 모두 기존 등록된 Wikimedia Commons — 신규 등록 0)**: 해운대시장 곰장어구이(Junho Jung·CC BY-SA 3.0), 부산 복국(Junho Jung·CC BY-SA 3.0), 광안리 해변·광안대교(Masterhatch·CC BY-SA 4.0), 밤의 광안리(Carey Ciuro·CC BY 2.0), 부평시장 어묵·떡볶이(Junho Jung·CC BY-SA 3.0), 유부 재료(National Institute of Korean Language (국립국어원)·CC BY-SA 2.0 Korea). 캡션에 저자·라이선스·‘특정 가게 아님’ 표기. 네이버·카카오·구글맵 사진 미사용.
- **검증(로컬)**: build exit 0 · public-quality 434p 0 findings · seo-audit ERROR 0·WARN 16(기준선, ko 새 경고 0) · sitemap-hreflang WARN 3(기존) · image-credit --strict 0 errors(156/164) · language-switch 0(1,488) · guide-directory pass · 기타 audit 전부 exit 0 · map determinism diff 0 · node --check 전부 pass · visual-overlap 17p×3 0 problems · Playwright ko 8쪽 1280/390/360 가로 넘침 0·JS 오류 0·main 이미지 전부 로드. 스크린샷 `downloads/go2busan-ko-haeundae-polish-20270101.png`, `go2busan-ko-gwangalli-polish-20270101.png`(+390px·깡통시장·복국·범어사 변형).
- **확인 못 한 것**: 팔팔양대창의 예약 가능 여부를 캐치테이블 페이지 직접 열람(403)으로는 확인하지 못해 네이버·지도 서비스의 예약 항목으로 표기. 민락회타운 횟집별 상차림비 정확액·주차 할인 시간은 식당별로 달라 ‘안팎/정보 있음’으로만 표기. 해운대원조할매국밥의 24시간·수요일 휴무는 공식(부산올랭 08:00~21:00)과 충돌해 둘 다 병기.

## 2027-01-01 11:00 KST — 피클: e-Arrival Card 점검 종료일 1/6→1/25 긴급 정정 PR [#1032](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1032) + Visit Busan 검증 로컬 맛집 3곳 PR [#1033](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1033) + 좋은날 TW 過年禁忌 신규 PR [#236](https://github.com/xkrrudfbs45-afk/joeunnal/pull/236)

- 기준: `main` `20bef4e7`(라이브, 사이트맵 **429 URL** — #1028~#1031 1/1 09시 전후 머지). **main 머지·배포는 하지 않았다.** 이번 회차 Go2Busan PR 2건(#1032·#1033, 둘 다 base main) + Draft **#1020·#1008·#996·#960·#948·#946** 그대로. 좋은날 `main` = `3a7bb1a`(사이트맵 124) → 이번 회차 **PR #236**(머지 시 125).
- **11:00 실측 (Go2Busan, GA4 `a414338597p561839877`)**:
  - **오늘(1/1 11:0x 부분값)**: 이벤트 **218** · 총 사용자 **47** · `page_view` 50(47명) · `session_start` 50 · `first_visit` 38 · `guide_scroll` 19(10명) · `user_engagement` 18(17명) · **`affiliate_cta_view` 28 (klook 18(16명)·agoda 10(9명))** · `in_page_nav_click` 6(5명) · `outbound_click` 4(3명) · `scroll` 3 · `click` 2 · **`affiliate_click` 0 · `reader_feedback_click` 0**. (12/31 같은 시각 20명/93 → 오늘 47명/218.)
  - **어제(12/31 종일)**: 이벤트 **1,241** · 총 사용자 **228** · `page_view` 300(225명) · `session_start` 262(226명) · `first_visit` 211 · `affiliate_cta_view` **179 (klook 122(98명)·agoda 52(46명)·tripcom 5(2명))** · `user_engagement` 115(96명) · `guide_scroll` 101(58명) · `scroll` 19(15명) · `outbound_click` 18(15명) · `in_page_nav_click` 16(14명) · `click` 12(9명) · `map_click` 2 · `search_open` 2 · `lang_suggest_click` 1 · `search` 1 · `search_shortcut_click` 1 · `session_start(agoda)` 1 · **`affiliate_click` 0 · `reader_feedback_click` 0**. (18:1x 72명/348 → 종일 228명/1,241 · 12/30 종일 140명/748.)
  - **최근 7일(12/25~31)**: 이벤트 **4,880** · 총 사용자 **890** · `page_view` 1,158(888명) · `session_start` 1,006(889명) · `first_visit` 879 · `user_engagement` 484(400명) · `guide_scroll` 452(273명) · **`affiliate_cta_view` 579 (klook 376(307명)·agoda 182(162명)·tripcom 21(14명))** · `scroll` 97(87명) · `in_page_nav_click` 73(57명) · `outbound_click` 62(46명) · `click` 55(40명) · `lang_suggest_click` 12(11명) · **`affiliate_click` 7 (klook 6·tripcom 1)** · `related_guide_click` 6 · `map_click` 4 · `search_open` 3 · `search` 1 · `search_shortcut_click` 1 · `session_start(agoda)` 1 · `reader_feedback_click` 0.
  - **28일(12/4~31)**: 이벤트 **10,511** · 총 사용자 **2,015** · `page_view` 2,493(2,013명) · `session_start` 2,221(2,014명) · `first_visit` 2,011 · `guide_scroll` 1,054(618명) · `user_engagement` 1,014(866명) · **`affiliate_cta_view` 990 (klook 459(367명)·(not set) 295(183명)·agoda 213(193명)·tripcom 23(15명))** · `scroll` 270(246명) · `outbound_click` 138(103명) · `click` 127(94명) · `in_page_nav_click` 109(92명) · `lang_suggest_click` 31(29명) · `map_click` 13 · `related_guide_click` 13 · **`affiliate_click` 12 (klook 7·(not set) 4·tripcom 1)** · `search` 4 · `search_open` 3 · `form_start` 2 · `search_shortcut_click` 2 · `guide_navigation_click` 1 · `guide_save` 1 · `search_result_click` 1 · `session_start(agoda)` 1 · `reader_feedback_click` 0.
  - **Search Console(`sc-domain:go2busan.com`) — 12/30 반영됨**: 7일(12/24~30) 클릭 **480** · 노출 **20,287** · CTR **2.4%** · 평균 **8위** / 28일(12/3~30) 클릭 **980** · 노출 **42,387** · CTR **2.3%** · **10위**. (전 회차 7일 404·18,018·2.2%·8.6위 → 12/30 하루치로 +76클릭.) 12/31 데이터는 미반영.
  - **메일(go2busan.travel@gmail.com)**: `newer_than:2d` **1건** — Involve Asia 프로모션 뉴스레터(12/31 20:41, 「Newly Launched Affiliate Offers」 KKday Global CPS up to 14%, CATEGORY_PROMOTIONS). 협업·문의·애드센스 메일 0.
  - **기상·공지(11:04~11:10)**: **기상청 11:00 특보 — 한파주의보 부산(동부·중부·서부) 1/1 10:00 해제**(연합 09:58·뉴스1 10:20 보도, 기상청 11:00 특보 표에 부산 없음). **강풍주의보 부산 유지**(12/31 23:00 발표·1/1 01:00 발효·해제예고 **2일 새벽 03~06시**), **풍랑주의보 남해동부앞바다(부산앞바다) 유지**(해제예고 2일 새벽 03~06시), 풍랑경보 남해동부먼바다(중간먼바다) 1/1 07:00 발표·09:00 발효·해제예고 3일 낮. 동네예보 수영구(08:00 발표): 오늘 맑음·강수 없음, 10시 −4℃ → 13~17시 −1℃ → 밤 −3~−4℃, 북서풍 10시 11.7 m/s → 오후 5~8 → 밤 2~3. 1/2 −4~3℃, 1/3 −4~3℃, 1/4 0~6℃. 해돋이 07:32. 광안리 드론 공지 최신 12/22·12/17 그대로(1월 프로그램 미게시·취소 없음). 블루라인 최신 94 그대로. 송도해상케이블카 **운영중·오늘의 운영시간 08:40~20:00**(공지 133의 1/1 06:30~20:00 조기개장과 배너가 다른 상태 — 어제와 동일, 오늘 하루 지나면 사라질 값).
  - **e-Arrival 공식 페이지 직접 확인(11:04)**: https://www.e-arrivalcard.go.kr/ → `/err/503_eac.html` 그대로. 국문 `'26. 12. 14.(Mon) 21:30 ~ '27. 1. 25.(Mon)` · 영문 `Dec. 14, 2026 (KST) - Jan. 25, 2027 (KST)` · "작업시간은 상황에 따라 변동될 수 있습니다."
- **이번 회차 Go2Busan PR [#1032](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1032) — [P0] e-Arrival Card 점검 종료일 1/6 → 1/25 정정** — 브랜치 `fix/e-arrival-25jan-20270101`, 커밋 `b1a3cde8`, base main. **CI 2/2 pass · MERGEABLE/CLEAN.**
  - **13쪽 EN 5·JA 3·zh-TW 4**: `korea-e-arrival-card-paper-2027`(3개 언어, 제목·H1·메타·JSON-LD·표·FAQ 2문항·본문 전부) · `busan-arrival-kit`(EN·JA·zh-TW) · `guides/index.html`(EN·JA·zh-TW) · `late-arrival-gimhae-airport`·`gimhae-airport-to-haeundae`(EN) · `zh-tw/guides/taiwan-travelers-busan`(3곳). `6 January 2027`→`25 January 2027`, `6 Jan 2027`→`25 Jan 2027`, `2027年1月6日`→`2027年1月25日`, `2027 年 1 月 6 日`→`2027 年 1 月 25 日`, `2027/1/6`→`2027/1/25`, 인용문 `Jan. 6, 2027`→`Jan. 25, 2027`. 확인일 `26 December 2026`→`1 January 2027`(3개 언어 메인·arrival-kit), `dateModified` 2027-01-01, 메인 3쪽에 "Updated 1 January 2027 / 2027年1月1日更新" 한 줄 추가, `search-index.json` 6건, `sitemap.xml` lastmod 7 URL 2027-01-01.
  - **리서치 표와 달랐던 점**: JA `busan-winter-travel-guide`·`busan-station-late-arrival`, zh-TW `busan-station-late-arrival` 3쪽은 재확인 결과 e-Arrival 날짜 자체가 없어(‘late-arrival’ URL 문자열이 grep에 걸린 것) 제외. 대신 리서치에 없던 `zh-tw/guides/index.html`·`taiwan-travelers-busan`·`ja/guides/index.html`을 포함.
  - 검증: build exit 0 · public-quality-audit **434p 0 findings** · seo-audit ERROR 0·WARN 16(기준선, 변경 페이지 새 경고 0) · sitemap-hreflang WARN 3(기존) · image-credit --strict 0 errors(156/164) · language-switch 0(1,488) · guide-directory pass · 잔존 날짜 grep 0.
- **이번 회차 Go2Busan PR [#1033](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1033) — Visit Busan 공식 검증 로컬 맛집 3곳 (EN·JA·zh-TW) + HANDOFF** — 브랜치 `content/visitbusan-local-food-3-20270101`, 커밋 `9b7461e8`(+HANDOFF), base main. **CI 2/2 pass · MERGEABLE/CLEAN.**
  - **① 원산면옥 1953** (`nampo-neighborhood-guide` 3개 언어, 새 h3 `#wonsanmyeonok`): Visit Busan `uc_seq=1137` 1/1 재확인 — 중구 광복로 56-8 · 051-245-2310 · 11:00–21:30 · **추석 당일 휴무** · 평양·함흥냉면 각 ₩14,000 · wonsannoodle.fordining.kr. 중구청 ‘맛있DAY’는 **연중무휴**로 표기 → 휴무 차이 병기. 리뷰 요약(깔끔한 감칠맛 육수·따뜻한 육수 먼저·탄력 있는 면·함흥냉면 가오리회 호불호·식초/겨자/물냉면장·양 적어 왕만두 추가).
  - **② 할매재첩국 부산본점(광안리)** (`gwangalli-neighborhood-guide` 3개 언어, 새 h3 `#halmae-jaecheopguk`): Visit Busan `uc_seq=1519` — 수영구 광남로120번길 8 · 0507-1400-7658 · 06:00–21:00 · 명절 휴무 · 재첩정식·재첩덮밥. **KTO 06:00–22:00 ↔ 부산시 데이터 07:00–21:00·연중무휴 ↔ 2026 방문자 글 07:00 개점·토요일 휴무설 충돌 병기 + 전화 확인 안내**, **사하구 삼락 ‘할매 재첩국’과 동명이업소 주의 문구**. 리뷰 요약(뽀얀 맑은 국물·해초비빔밥·강된장 조금씩·고등어조림·케일쌈·청양고추로 칼칼하게·주말 아침 웨이팅), 가격은 공식 아님(₩12,000선).
  - **③ 엄용백 돼지국밥** (`busan-dwaeji-gukbap-history` 3개 언어, 새 섹션 `#umyongbaek`): Visit Busan `uc_seq=1129` — 수영구 수영로680번길 39 1층 · 051-757-8092 · 11:30–22:00(브레이크 15:00–17:00) · 명절 휴무 · 부산식·밀양식·돼지수육. **TourAPI 11:30–21:30·연중무휴 ↔ Visit Busan 22:00·명절 휴무 ↔ 네이버 예약 주말 11:00·21:30 충돌 병기**, 전용 주차 없음, 가격은 제3자(2025-11 ₩13,000선) ‘참고·공식 아님’으로만. 맑은 부산식 vs 진한 밀양식·극상·다대기 대신 부추무침 설명, 리뷰 요약(수육이 핵심·맛보기 수육 무료).
  - `search-index.json` 9건 요약, `sitemap.xml` lastmod 4 URL(nampo EN·gukbap 3쪽) 2027-01-01, gukbap `dateModified` 2027-01-01.
  - 검증: build exit 0 · public-quality-audit **434p 0 findings** · seo-audit ERROR 0·WARN 16 · language-switch 0(1,488) · image-credit 0 errors · sitemap-hreflang WARN 3(기존).
- **좋은날 운세 `/admin/` 실측(11:1x, 30일 — 세션 유지로 키 입력 없이 열림)**: **오늘(1/1)** 방문 **6** · PV 6 · 결제 0원. **어제(12/31)** 190방문 · PV 203 · 0원. **최근 14일** 299(고유 290) · 0원. **최근 30일** **768(고유 744) · 4,200원/1건**(`intl_en_sin27`·구글). **누적 1,769명 · 22,000원/12건.** AI 정상(1.5초) · 30일 손님 AI 호출 12건(해외 무료 번역 6·해외 유료 번역 6) 실패 0. 30일 깔때기: **타로 무료 37→확인창 0 · 신년 5→0 · 이름·작명 1→0.** 신년 단계: /2027 열람 25 · 띠 누름 1 · 신년 결과 봄 5 · 결제 버튼 0. 30일 유입: 바로 접속 720 · 구글 111 · 스레드(대만) 13 · 기타 11 · 광고 2. 진입 상위: 일본 타로 118 · 대만 2027 116 · 메인 100 · 일본 2027 87 · 일본 첫 화면 79.
- **이번 회차 좋은날 PR [#236](https://github.com/xkrrudfbs45-afk/joeunnal/pull/236) — 신규 `/tw/2027/chunjie-taboos/` 「2027 過年禁忌｜除夕到初五不能做什麼？」** — 브랜치 `content/tw-2027-chunjie-taboos`, 커밋 `ba42314`, base main. **test pass · Vercel preview pass · MERGEABLE.**
  - 2027 除夕 2/5(五)~初五 2/10(三) 하루별 정리(除夕·初一·初二·初三 赤狗日·初四 接神·初五 隔開/送窮/迎財神), 十大禁忌 표(금기/민속 설명/현대 대처), **약·병원은 건강 우선** 명시, 初五 財神方位 **正東**(庚申日·일간법, 판본 차이 병기)·破日 ‘忌開市’설과 `/tw/2027/kaigong/` 안내, FAQ 8문항+FAQPage JSON-LD, 내부 링크 guonian·zouchun·tiangong·yuanxiao·kaigong·hongbao·kaoyun·zodiac 등, `/tw/2027/#s27` CTA·NT$99. `您`/`あなた`/`당신` 0.
  - `public/sitemap.xml` **124→125** · 2027 허브 문단 링크 1 · guonian·kaigong·songshen·yuanxiao·zouchun·tiangong 목록에 `<li>` 링크 1씩 · 신규 `tests/tw-2027-chunjie-taboos.test.js` 4개. **`npm test` 236 pass·0 fail**, `lint:sns` 경고만. **`api/`·가격·결제·`vercel.json` 무수정.**
- **AdSense**: ‘검토 요청’ 버튼 **미클릭** 유지. **SNS**: 12/31 초안 6건 `draft` 그대로, 1/2~1/14 예약 공백 유지(1/2~1/8 대만 우선 초안 #1028은 Draft PR). **새 언어 없음.**

### Claude 남은 일
1. **PR #1032 리뷰·머지(최우선)** — e-Arrival 1/25 정정 13쪽. 머지 후 `/guides/korea-e-arrival-card-paper-2027/`·ja·zh-tw와 `busan-arrival-kit` 3개 언어, `guides/index.html` 목록에서 `25 January 2027`·`2027年1月25日`·`2027/1/25` 렌더 확인. 1/25 지나면 재개 여부 재확인 필요.
2. **PR #1033 리뷰·머지** — 로컬 맛집 3곳 + HANDOFF. 머지 후 `nampo-neighborhood-guide`·`gwangalli-neighborhood-guide`·`busan-dwaeji-gukbap-history` 3개 언어의 새 표·섹션 200 확인.
3. **좋은날 PR #236 리뷰·머지** — `/tw/2027/chunjie-taboos/` 200·사이트맵 125·`/tw/2027/` 링크 확인.
4. **15:00 확인 포인트**: 강풍주의보 해제(2일 새벽 03~06 예고) 여부, 1/1 한파주의보 10:00 해제에 맞춰 `busan-new-year-countdown-2027`·`this-week-in-busan`·`busan-january-2027-winter-events`의 “1 January: cold wave and wind” 문구를 갱신할지 판단(현재는 12/31 11:00 발표·21:00 발효 사실만 적어 오류는 아님), 송도 케이블카 1/1 조기개장 문구를 1/2 이후 과거형으로 바꿀지, 광안리 1월 드론 프로그램 공지, GSC 12/31 반영 여부, 좋은날 `/admin/` 1/1.
5. 다음 회차 후보: Go2Busan P2 모바일(G6~G11) · 좋은날 J7~J10 · `this-week-in-busan` 차기 호(1/7~1/17) · 부산올랭 QR 메뉴 가이드(어제 P1-2 미착수) · 백로그 미검증(당감댁·가야포차·디베르소) · AdSense ‘검토 요청’은 스미스님 승인 전 미클릭.

## 2027-01-01 KST — Korean pilot (/ko/), phase 1 (Claude, owner-requested, PR only)

- Branch `feat/ko-pilot`, stacked on `feat/busan-map-leaflet` (it needs the 58-place map). **Not merged or deployed.** Reason: GA4 last 7 days showed Korea as the #3 country (owner, 2027-01-01).
- **Scope (11 URLs):** `/ko/`, `/ko/guides/`, `/ko/guides/busan-map/` (generated by `scripts/generate-busan-map-i18n.py`, Korean names first), plus 8 guides on the EN slugs: `haeundae-food-guide`, `gwangalli-neighborhood-guide`, `kkangtong-market-food-guide`, `dongnae-hot-spring-half-day`, `yeongdo-half-day-coastal-route`, `beomeosa-food-guide`, `busan-january-2027-winter-events`, `haeundae-polar-bear-festival-2027`. The guides are localised from the EN pages, not machine copies. Foreigner-only content (card payment, English menus, useful-Korean phrases) is dropped. Venue facts, prices, hours and check dates are the EN page's, with the same sources. Registration for the Polar Bear Festival closed on 12/28, and the KO page says so.
- **hreflang:** `ko` was added only inside these 11 clusters, reciprocally, on the EN/JA/zh-TW (and zh-CN for home/directory) counterparts and in `sitemap.xml` (11 new URLs, lastmod 2027-01-01). No other page got a `ko` alternate.
- **Language switcher:** `scripts/enhance-nav-footer.mjs` adds a 한국어 pill to every page. It links to the Korean counterpart when one exists and otherwise to `/ko/`, so it never 404s. It also localises the footer-plan row and the social label that the shared enhancers inject in English on `/ko/`. Phone header: a compact pill rule keeps the header at two rows (91px) at 390px on every checked page. At 360px, 4-pill pages such as the EN where-to-stay guide and `/ko/` are 137px, down from 146px on `main`.
- **Tooling made locale-aware for ko:** `build-static.sh` (copies `ko/`), `search_index_coverage.py` (+9 entries), `sitemap-hreflang-audit`, `guide-directory-hreflang-audit` (now 5 directories), `language-switch-audit` (한국어 label), `seo-audit` (Korean descriptions use the CJK length band 35–110), `analytics.js` (Korean consent text, `guide_locale` value `ko`; no new event names), `trip.js` and `ux.js` (Korean UI, Korean language suggestion on EN pages for ko-preferring browsers), `busan-map.js` (Korean strings), CI map determinism step (includes the KO map).
- **Next expansion criteria (proposal):** after 4 weeks, compare GSC impressions/clicks and GA4 sessions for `/ko/` pages. Expand only topics where a KO page gets impressions and where Korean travellers search the intent (food, neighbourhood day routes, seasonal events). Candidates: 서면 맛집/밀면, 자갈치, 송도, 기장, 미쉐린, 해운대 북극곰축제 후기형 업데이트. Keep transport/visa/payment pages EN-first. Re-check that every KO page's facts were refreshed when the EN page changes.
- **Checks (local):** `sh scripts/build-static.sh` and every `seo-audit.yml` audit on the merged result (fail=0), image-credit `--strict` (0 errors), `node --check` on all browser scripts, visual-overlap 17×3 (0 problems), 360/390px scrollWidth = viewport on the KO pages and sample EN/JA/zh-TW/zh-CN pages, and no leftover English UI text on KO pages except proper nouns.
- **Not done:** Korean about/privacy/disclosure pages (the footer links to the English ones, labelled 영문); `/ko/` RSS feed; Korean `og:image` cards. The KO map has no pins until the coordinate file is filled (see the busan-map entry).

## 2027-01-01 KST — Busan map: Leaflet/OpenStreetMap pins, 58 places, shareable views (Claude, owner-requested, PR only)

- Branch `feat/busan-map-leaflet` from `main` `efe6e25f`. **Not merged or deployed.** Owner feedback (2027-01-01): an intuitive food map would be shared more.
- **Map engine:** `meta[name="g2b-maps-embed-key"]` was empty, so the interactive map never showed. `assets/js/busan-map.js` now draws pins with Leaflet 1.9.4, self-hosted in `assets/vendor/leaflet-1.9.4/` (BSD-2, licence file included), on OpenStreetMap tiles. No API key, no paid service, no new secret. The map note says tiles come from OpenStreetMap and set no cookies; "Open in Google Maps" and "Directions" links are unchanged.
- **Places:** 30 → 58 (EN/JA/zh-TW). New places come only from guides that already print an address or a verified listing: Michelin listings (Moemiljip, Songheonjip, Yangkyungoak, Geodae Dwaeji Gukbap, Jyugajeonghyo, Yujinok, Busan Hyoja Gukbap, Jeongjitgan Sinpyeong), Gwangalli (Yongkangzzie, THE Bangpaje, Millak live-fish market), Yeongdo (Grazie, Ttosia, Huinnyeoul, Taejongdae), Sujeong (88 Suyuk), Gogwan Hambak, Chowon Bokguk, Hapcheon Gukbapjip, Anmok, 18 Beon Wandangjip, Lee Jae Mo Pizza, Yonggwang Hoetjip, Gijang Kkeutjip, Gijang hagfish, Haedong Yonggungsa, Beomeosa. Five new area filters. Existing place IDs `place-1…30` are unchanged, so saved lists survive.
- **Share/UX:** pin popup card (signature dish from the linked guide, one-line note, guide link, Directions, Google Maps); "Copy link to this view" now carries the selected place (`#area=…&cat=…&p=place-N`); map/list toggle on phones; 44px targets for chips, buttons, popup links and zoom controls.
- **Coordinates:** `content/maps/busan-map-coords.json` is written by the new `scripts/geocode-busan-map.py` (OpenStreetMap Nominatim, 1 req/s). A pin is drawn only for `status: verified` (inside Busan and matching the guide's road address, or the Korean name for landmarks). **The file is still empty in this PR**: Nominatim was blocked from the Claude sandbox on 2027-01-01. Until `python3 scripts/geocode-busan-map.py` is run from a network that allows it, the page shows the list with Google Maps links and the map without pins. CI runs `--check` (offline).
- **CI:** the map determinism step now expects the card count from the generator's `P` list instead of a hard-coded 30.
- **Checks (local):** `sh scripts/build-static.sh` plus every `seo-audit.yml` audit on the merged result (fail=0), the map CI Python check, `node --check` on all `assets/js/*.js`, visual-overlap 17×3 (0 problems), 390px screenshots with temporary test coordinates (no horizontal overflow, 58 pins, popup and toggle OK, no JS errors). Tile images could not load in the sandbox.

## 2026-12-31 18:00 KST — 피클: 광안리 음식·융캉찌에 + 범어사 가이드 보강 PR [#1025](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1025) + 모바일 UI P1 수정 PR [#1026](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1026) + 좋은날 모바일 P1 PR [#235](https://github.com/xkrrudfbs45-afk/joeunnal/pull/235)

- 기준: `main` `4fc6c4dd`(라이브, 사이트맵 **418 URL** — #1023·#1024 15:30 머지·배포). **main 머지·배포는 하지 않았다.** 이번 회차 Go2Busan PR 2건(#1025·#1026, 둘 다 base main) + Draft **#1020·#1008·#996·#960·#948·#946** 그대로. 좋은날 `main` = `63a39f07`(사이트맵 124) → 이번 회차 **PR #235**.
- **18:00 실측 (Go2Busan, GA4 `a414338597p561839877`)**:
  - **오늘(12/31 18:1x 부분값)**: 이벤트 **348** · 총 사용자 **72** · `session_start` 79(71명) · `page_view` 78(70명) · `first_visit` 65 · `user_engagement` 34(31명) · `guide_scroll` 28(17명) · **`affiliate_cta_view` 45 (klook 30(28명)·agoda 15(14명))** · `outbound_click` 6(5명) · `in_page_nav_click` 5 · `scroll` 4 · **`affiliate_click` 0 · `reader_feedback_click` 0**. (11:1x 20명/93 → 15:1x 45명/222 → 18:1x **72명/348**; 12/30 종일 140명/748.)
  - **어제(12/30 종일)**: 이벤트 **748** · 총 사용자 **140** · `page_view` 173 · `session_start` 154 · `first_visit` 134 · `user_engagement` 81(69명) · `guide_scroll` 73(49명) · **`affiliate_cta_view` 93 (klook 60·agoda 33)** · `scroll` 12 · `click` 8 · `outbound_click` 8(7명) · `in_page_nav_click` 7 · `lang_suggest_click` 2 · `related_guide_click` 2 · **`affiliate_click` 1 (klook)** · `reader_feedback_click` 0.
  - **최근 7일(12/24~30)**: 이벤트 **3,983** · 총 사용자 **740** · `page_view` 934 · `session_start` 817 · `first_visit` 730 · `user_engagement` 402(339명) · `guide_scroll` 391(235명) · **`affiliate_cta_view` 437 (klook 280·agoda 139·tripcom 18)** · `scroll` 86 · `in_page_nav_click` 60 · `click` 48 · `outbound_click` 48(35명) · `lang_suggest_click` 13 · **`affiliate_click` 8 (klook 7·tripcom 1)** · `related_guide_click` 6 · `map_click` 2 · `search_open` 1 · `reader_feedback_click` 0.
  - **28일(12/3~30)**: 이벤트 **9,454** · 총 사용자 **1,837** · `guide_scroll` 984(577명) · `user_engagement` 915(790명) · **`affiliate_cta_view` 818 (klook 337·(not set) 302·agoda 161·tripcom 18)** · `outbound_click` 121(89명) · `in_page_nav_click` 96 · `lang_suggest_click` 30 · **`affiliate_click` 12 (klook 7·(not set) 4·tripcom 1)** · `related_guide_click` 14 · `map_click` 11 · `reader_feedback_click` 0.
  - **Search Console(`sc-domain:go2busan.com`)**: 7일(12/23~29) 클릭 **404** · 노출 **18,018** · CTR **2.2%** · 평균 **8.6위** / 28일(12/2~29) 클릭 **898** · 노출 **39,633** · CTR **2.3%** · **10.3위** (15:00와 동일, **12/30 데이터 아직 미반영**).
  - **메일(go2busan.travel@gmail.com)**: `newer_than:2d` **0건**.
  - **공식·기상(18:11~18:25)**: 광안리 M 드론×레이저쇼 공지 최신 = 12/22(도시철도 연장)·12/17(12/31 23:50 카운트다운 특별공연) 그대로 → **취소·지연 공지 없음**. 해운대블루라인 최신 94(해맞이 특별열차) 그대로. 송도해상케이블카 **18:11 운영중**·오늘 09:00~20:00(매표마감 운영마감 30분 전)·일몰 17:21·최신 공지 134(12/29) 그대로. countdownbusan 공식 페이지 변동 없음(22:00~00:20, 입장 19:00 선착순 1,200명, 드론 24:00~00:20). **기상청 18:00 특보: 발효 중 특보에 한파주의보 부산(부산동부·부산중부·부산서부) 포함 — 12/31 11:00 발표, 12/31 21:00 발효 · 강풍 예비특보 부산 2027-01-01 00~06시 · 풍랑 예비특보 남해동부앞바다(부산앞바다 포함) 12/31 밤(18~24시) · 풍랑주의보 남해동부앞바다(부산앞바다)**. 기상청 동네예보(수영구, 17:00 발표): 12/31 19시 7℃ → 24시 4℃·강수 없음, 1/1 03시 -1℃ → 07~09시 **-5℃**·낮 최고 -1℃·북서풍 9~12 m/s. Apple Weather(광안리, 18:11): 9℃ 흐림, 23시 5℃, 1/1 07~08시 -4~-5℃·Windy 32 km/h. → **18:00 기준 새 취소·지연 없음. `busan-new-year-countdown-2027`·`this-week-in-busan`의 11:00 특보·한파주의보(21:00 발효) 내용은 18:00 특보와 일치 — 정정 불필요.**
- **이번 회차 Go2Busan PR [#1025](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1025)** — 브랜치 `content/gwangalli-yongkangzzie-beomeosa-20261231`, 커밋 `b5bdc245`, base main.
  - **① `gwangalli-neighborhood-guide` EN·JA·zh-TW — 「광안리 음식」 섹션 + 스레드 백로그 3순위 융캉찌에**: MICHELIN Guide 부산 리스팅(EN/JA/zh-TW, 12-31 열람) — 10 Gwanganhaebyeon-ro 277beon-gil, Suyeong-gu(수영구 광안해변로277번길 10, 민락골목시장 입구) · +82 51-758-6011 · Noodles, Taiwanese · ₩ · Good for solo dining · 에어컨·반려동물 불가·카드 · 월~일 **11:00–15:00 / 16:00–21:30** · **비브구르망·별 아님(가이드 등재 Selected)** 명시 · 미쉐린 설명 요약(은은한 산미·감칠맛 국물, 두툼한 면) · 메뉴 가격은 미쉐린에 없음 → 제3자 예약 플랫폼 표시(₩10,000–14,000대, 공식 아님) 병기 · 공개 리뷰 요약(깔끔·산미, 부드러운 소고기, 굵은 면, 탄탄면 땅콩+마라, 흑식초·채소절임, 웨이팅, 작은 홀), **실방문 아님 명시**. EN·JA는 없던 「광안리 음식」 섹션을 새로 만들어 민락회타운·민락어민활어직판장(기존 zh-TW 검증값, EN/JA는 각 언어 Visit Busan `uc_seq=293`·한국관광공사 `vcontsId=78020` — 링크 200 확인)도 함께 실었다. 내부 링크: 미쉐린 가이드·솔로 다이닝(3개 언어).
  - **② `beomeosa-food-guide` EN·JA·zh-TW — 최하위 얇은 글 보강**(EN 454단어 / JA 1,100자 / zh-TW 826자): 금정구 공식 문화관광 「범어사」 페이지(12-31 열람) — 창건 678년 의상대사 · 흥덕왕 때 중건 · 임진왜란 소실 → 1613년 중건 · 대웅전·삼층석탑·조계문(보물) · 등나무 군락(4월 하순~5월) · 금정구 범어사로 250(청룡동). 교통 표(범어사역 5·7번 출구 → 범어사 입구 정류소 구 삼신버스 종점 → **90번** / 50·58·59·61·148번 범어사역 / 131·29·301·49·51·80번 청룡노포동 행정복지센터 앞 범어사 입구 → 도보 2분 → 90번). 금정산성 코스 범어사 주차장–내원암–고당봉–북문–정수암–산성마을 **9 km·2시간 40분**, 누리길 2.26 km. 음식 낱말 풀이(오리불고기·산채비빔밥·파전·도토리묵·막걸리), **FAQ 5문항(`guide-faq` → FAQPage JSON-LD 자동 생성)**, 출처 목록, 내부 링크(금정산성 음식·막걸리·사찰 5선).
  - `assets/data/search-index.json` 6건 요약·태그 갱신. 사이트맵 lastmod 변동 없음(두 가이드 모두 lastmod 미기재 페이지).
  - 검증: build exit 0 · public-quality-audit **423p 0 findings** · seo-audit **ERROR 0 · WARN 16(기준선)** · sitemap-hreflang WARN 3(기존) · image-credit --strict 0 errors(156/164) · language-switch 0(1,445) · guide-directory pass · zh-TW 간체자 0.
- **이번 회차 Go2Busan PR [#1026](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1026)** — 브랜치 `ui/mobile-p1-20261231`, 커밋 `32752e95`(+HANDOFF), base main. **18:00 직전 모바일 UI·디자인 읽기 전용 점검**(`handoffs/📱-두-사이트-모바일-ui-디자인-점검/report.md`, 390×844 Playwright)의 Go2Busan **P1 5건**만 반영.
  - **G1** `ja/index.html`·`zh-tw/index.html` 히어로 「ガイド一覧/所有指南」 버튼이 하단 고정탭(61px)에 21px 가림 → `@media(max-width:720px)` `homepage-showcase.css`: `.home-hero-inner{padding-top:82px;padding-bottom:10px}` · `.hero-script{margin-bottom:8px}` · `.hero-intro{margin:14px 0 14px}` → 실측 **JA 버튼 bottom 776 · TW 774 vs 바 상단 783**(수정 전 804/802) → 가림 없음, 히어로 높이 794/792로 844 화면 안에 들어옴.
  - **G2** EN·JA 가이드 sticky 헤더 **137px**(3줄) + 반투명 blur 비침 → `styles.css` `@media(max-width:600px)`: `.nav-wrap` 2줄 구성(1행 브랜드+언어 알약, 2행 내비) + `background:#f8fafc;backdrop-filter:none` → 실측 **EN·JA·zh-TW 모두 91px·불투명**(수정 전 EN·JA 137px).
  - **G3** 홈 언어 알약 8px/34×40 → `.header-actions .language-pill{min-height:44px;min-width:44px;font-size:11px;padding:0 10px}`(≤380px 10px) → 실측 **44×44·11px**.
  - **G4** `.search-quick-links` 가로 스크롤 힌트 없음 → `mask-image:linear-gradient(90deg,#000 86%,transparent)` + `padding-right:26px` + `scroll-snap-type:x proximity`.
  - **G5** `zh-tw/index.html` H1 둘째 줄 `，` 시작 → H1을 `<span class="hero-nowrap">像在地人一樣，</span>`로 묶고 `html[lang="zh-Hant-TW"] … h1{overflow-wrap:normal;line-break:strict}`(페이지 `<html lang="zh-Hant-TW">`라 기존 `html[lang="zh-TW"]` 규칙이 안 먹던 것도 함께 잡음) → 렌더 스크린샷 확인.
  - 홈 3쪽 CSS `?v=20261231-mobile-p1` 갱신. 검증: build exit 0 · public-quality-audit **423p 0 findings** · seo-audit ERROR 0·WARN 16 · language-switch 0 · image-credit 0 errors. 로컬 390×844 Playwright 실측 위 수치.
- **좋은날 운세 `/admin/` 실측(18:2x, 30일)**: **오늘** 방문자 **190** · 페이지뷰 203 · 결제 0원(어제 30명 — 봇·스캐너성 단일 조회 지속, 매출 영향 없음). **최근 14일** 309(고유 299) · 0원. **최근 30일** **779(고유 754) · 4,200원/1건**(`intl_en_sin27`·구글 유입). **누적 1,764명 · 22,000원/12건.** AI 정상(1.8초), 30일 손님 AI 호출 12건(해외 무료 번역 6·해외 유료 번역 6)·실패 0. 30일 깔때기: **타로 무료 38→확인창 0 · 신년 5→0 · 이름·작명 1→0.** 신년 단계: /2027 열람 26 · 띠 누름 1 · 신년 결과 봄 5 · 결제 버튼 0. 30일 유입: 바로 접속 730 · 구글 116 · 스레드(대만) 14 · 기타 11 · 광고 2. 진입: 일본 타로 126 · 대만 2027 120 · 메인 103 · 일본 2027 87 · 일본 첫 화면 81 · 고민 입구 60 · 2027 띠별 51.
- **이번 회차 좋은날 PR [#235](https://github.com/xkrrudfbs45-afk/joeunnal/pull/235)** — 브랜치 `ui/mobile-p1-20261231`, 커밋 `1662e1e`, base main. 모바일 점검 좋은날 P1 반영, **`api/`·가격·결제·`vercel.json`·사이트맵 무수정**.
  - **J4** 타로 `#gopay` 고정 CTA가 `#pay`를 지나 FAQ·푸터에서 재등장 → `u()`에 `var r=p.getBoundingClientRect();var passed=r.bottom<=0||r.top<-p.offsetHeight*0.3;` → `!vis&&!passed`일 때만 표시(3개 언어 tarot). 실측: `#pay` 앞 block · `#pay` 구간 none · **푸터 none**.
  - **J2** `#flow{line-break:strict;overflow-wrap:break-word;word-break:normal}` · **J1** `.deck{--st:44px}`(카드 44×130, 덱 336px/스크롤 1,062px) · `.chip{min-height:44px;display:inline-flex;align-items:center;justify-content:center}`(44px).
  - **J3** 텍스트 금색 `--gold` **#B88A3B → #8A6420** (대비 2.84~3.12:1 → **4.87~5.35:1**; `--gold-line` 테두리는 유지) — `--gold:#B88A3B`를 쓰던 **84쪽**(ja 33·tw 36·en 7·es/pt 8).
  - **J5** `/tw/2027/tiangong/` 4열 표: `@media(max-width:480px){.table-wrap table{min-width:440px}.table-wrap th,.table-wrap td{white-space:nowrap}}` → 표 503px 가로 스크롤, 헤더 4열·`2 月 4 日` 셀 한 줄(42px).
  - **J6** JA/TW 내비 `.yrs a` **min-height:44px·14px**(`.yrs a{…font-size:13px}` 규칙이 있던 **110쪽**).
  - 신규 `tests/mobile-ui-p1-20261231.test.js` 5개. **`npm test` 232 pass·0 fail** · `lint:sns` 경고만(기존).
  - **미반영(다음 회차)**: J7 JA/TW 홈 H1 26px 좁은 칸 · J8 TW 2027 `#stks27` 로드 즉시 표시(`tests/tw-2027-mobile-cta.test.js`가 현 동작을 고정) · J9 `#resultBridge` 배경 · J10 JA/TW 푸터 링크. Go2Busan P2(G6 동의 배너·G7 표 글자·G8 목차·G9 제휴 CTA 위치/yeongdo CTA 0·G10 alt/lazy·G11 FAB·햄버거·하단탭 불투명)도 다음 회차.
- **AdSense**: ‘검토 요청’ 버튼 **미클릭** 유지. 얇은 글 잔여(12-31 18시 재계산 전 기준 JA 6·zh-TW 17) → 이번 회차 범어사 EN/JA/zh-TW 보강으로 추가 축소.
- **SNS**: 12/31 초안 6건(Threads 3·IG 3)은 여전히 `draft` — 스미스님 승인 전엔 게시되지 않음. 1/2~1/14 예약 공백 그대로.

### Claude 남은 일
1. **PR #1025 리뷰·머지** — 광안리 음식·융캉찌에 + 범어사 가이드 3개 언어. 머지 후 `/guides/gwangalli-neighborhood-guide/`·`/guides/beomeosa-food-guide/`(ja·zh-tw) 200과 새 표·FAQ 렌더 확인.
2. **PR #1026 리뷰·머지** — 모바일 P1(G1–G5). 머지 후 실제 폰에서 JA/ZH 홈 첫 화면 버튼·가이드 헤더 91px·언어 알약 44px·zh-TW H1 줄바꿈 확인.
3. **좋은날 PR #235 리뷰·머지** — 모바일 P1(J1–J6). 머지 후 `/ja/tarot/`(카드 44px·`#gopay` 푸터에서 숨김)·`/tw/2027/tiangong/` 표 스크롤 확인.
4. **1/1 점검 포인트**: 강풍·한파 특보 발효(1/1 00~06시 강풍 예비특보, 한파주의보 21:00 발효 유지), 해맞이(일출 07:32·-5℃·강풍) 운행 변경(블루라인 해맞이 열차·송도 06:30 조기 개장), 1/1 휴관(시립미술관·현대미술관·근현대역사관) 페이지 문구 확인.
5. 다음 회차 후보: Go2Busan P2 모바일(G6~G11) · 좋은날 J7~J10 · `this-week-in-busan` 차기 호(1/7~1/17) · 백로그 미검증(당감댁·가야포차·디베르소 에스프레소바) · 부산올랭 2026 우수업소 6~8곳 1차 재확인 · AdSense ‘검토 요청’은 스미스님 승인 전 미클릭.

## 2026-12-31 15:00 KST — 피클: 미쉐린 정짓간 지점 구분 + JA 송도·zh-TW 전포 저CTR 제목/메타 PR [#1023](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1023) + 영도 반나절 가이드에 그라치에·또시아 PR [#1024](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1024) + 좋은날 TW 天公生 신규 페이지 PR [#234](https://github.com/xkrrudfbs45-afk/joeunnal/pull/234)

- 기준: `main` `319881fe`(라이브, 사이트맵 **418 URL** — #1021·#1022 12:56 머지·배포 완료). **main 머지·배포는 하지 않았다.** 이번 회차 Go2Busan PR 2건(#1023·#1024, 둘 다 base main) + Draft **#1020·#1008·#996·#960·#948·#946** 그대로. 좋은날 `main` = `75858d6`(사이트맵 123) → 이번 회차 **PR #234**(머지 시 124).
- **15:00 실측 (Go2Busan, GA4 `a414338597p561839877`)**:
  - **오늘(12/31 15:1x 부분값)**: 이벤트 **222** · 총 사용자 **45** · `page_view` 50 · `session_start` 50 · `first_visit` 40 · `user_engagement` 22(20명) · **`affiliate_cta_view` 30 (klook 20·agoda 10)** · `guide_scroll` 17(10명) · `outbound_click` 5(4명) · `click` 3(2명) · `scroll` 3 · `in_page_nav_click` 1 · `session_start(agoda)` 1 · **`affiliate_click` 0 · `reader_feedback_click` 0**. (11:1x 20명/93 → 15:1x 45명/222.)
  - **어제(12/30 종일)**: 이벤트 **748** · 총 사용자 **140** · `page_view` 173 · `session_start` 154 · `first_visit` 134 · `user_engagement` 81(69명) · `guide_scroll` 73(49명) · **`affiliate_cta_view` 93 (klook 60·agoda 33)** · `scroll` 12 · `click` 8 · `outbound_click` 8 · `in_page_nav_click` 7 · `lang_suggest_click` 2 · `related_guide_click` 2 · **`affiliate_click` 1 (klook)** (11:00와 동일).
  - **최근 7일(12/24~30)**: 이벤트 **3,983** · 총 사용자 **740** · `affiliate_cta_view` **437 (klook 280·agoda 139·tripcom 18)** · `affiliate_click` 8 — 11:00와 동일(어제 종일치 확정). **28일(12/3~30)**: 이벤트 **9,454** · 총 사용자 **1,837** — 동일.
  - **Search Console(`sc-domain:go2busan.com`, 12/29 반영됨)**: 7일(12/23~29) 클릭 **404** · 노출 **18,018** · CTR **2.2%** · 평균 **8.6위** / 28일(12/2~29) 클릭 **898** · 노출 **39,633** · CTR **2.3%** · **10.3위** — 11:00와 동일, **12/30 데이터는 아직 미반영**. 7일 저CTR: 「廣安里無人機表演」 6/424 · 「田浦咖啡街」 2/76 · 「松島海上ケーブルカー」 2/58.
  - **메일(go2busan.travel@gmail.com)**: `newer_than:2d` **0건**.
  - **공식·기상(15:10~15:15)**: 광안리 M 드론 최신 공지 12/22·12/17 그대로 → 취소·지연 없음. 해운대블루라인 최신 94(해맞이 특별열차) 그대로. 송도해상케이블카 **15:11 운영중**·오늘 09:00~20:00·일몰 17:21. countdownbusan·시민의 종 변동 없음. **기상청 14:00 특보: 부산 한파주의보(12/31 21:00 발효) · 강풍 예비특보 부산(2027-01-01 00~06시) · 풍랑 예비특보 부산앞바다(12/31 밤) — 11:00와 동일, 새 특보 없음.** 14:00 동네예보(수영구): 12/31 16시 10℃ → 23시 4℃·강수 없음, **1/1 07~09시 -5℃**(북서풍 7.1~8.2m/s)·낮 최고 -1℃. Apple Weather 15:11 현재 10℃ 흐림, 1/1 07시 -5℃·풍속 35km/h.
- **이번 회차 Go2Busan PR [#1023](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1023)** — 브랜치 `content/michelin-jeongjitgan-lowctr-20261231`. **CI 2/2 pass · MERGEABLE/CLEAN.**
  - **① `guides/busan-michelin-guide-2027/` EN·JA·zh-TW — 정짓간(Jeongjitgan) 지점 구분**: 미쉐린 공식 영문 페이지(2026-12-31 확인) 기준 **6 Bibong-ro, Saha-gu(사하구 비봉로 6, 신평)** · +82 51-293-2900 · 돼지국밥 · ₩ · 영업시간(미쉐린 표기) 월 00:00–00:00 / 화 01:00–23:30 / 수 06:00–00:00 / 목–일 00:00–00:00(“open 24 hours”) · 에어컨·카운터·반려동물 불가·카드. 미쉐린 소개 요약(경상도 사투리 ‘부엌’, 2011년 개업, 매일 끓이는 뿌연 국물, 얇은 고기·내장·순대 토핑, 돼지 어깨살 수육·막국수).
  - 부산시 「2026 부산올랭 우수업소」 47곳(2026-12-31 확인)에 **정짓간 부산역**(동구 중앙대로209번길 11, 1~2층, 0507-1468-2207)과 **주식회사 정짓간**(사하구 비봉로 6 1층, 0507-1411-2900 — 미쉐린 주소와 동일)이 따로 등재, 부산시가 “맛·등급 평가나 식품안전 인증 아님”이라고 명시 → callout으로 그대로 안내. Bib 표 1번 행에 지점 표시 링크, 새 섹션·표·FAQ 1문항(FAQPage JSON-LD 8문항 동기화), 출처 2건, `dateModified` 2026-12-31, sitemap lastmod 3 URL. 12-31 기준 미쉐린 부산 디렉터리 60곳·비브구르망 20곳 그대로(재확인).
  - **② 저CTR 제목·메타**: `ja/guides/songdo-marine-cable-car/` title/og/twitter → `釜山 松島海上ケーブルカー｜料金・営業時間・1/1早朝運行・行き方 | Go2Busan`(44자)·H1·headline에 釜山·description에 겨울 영업시간(09:00〜20:00) / `zh-tw/guides/jeonpo-cafe-street/` title·H1·headline·breadcrumb → `釜山田浦咖啡街攻略｜田浦站7號出口、咖啡廳甜點與工具街散步`·description에 地鐵2號線田浦站7號出口 步行約6分鐘·西面串遊. `search-index.json` 2건 갱신.
  - **③ `guides/geumjeongsanseong-makgeolli/` EN 보강**(355 → 약 640단어): JA판(12/30) 내용을 EN에 반영 — 「Combining it with a Geumjeongsanseong day」(금정산성 마을 음식 가이드 링크), 「Taking a bottle home」, FAQ 4문항(`guide-faq` → 빌드에서 FAQPage JSON-LD 자동 생성).
  - 검증: build exit 0 · public-quality-audit 423p **0 findings** · seo-audit exit 0 · sitemap-hreflang WARN 3(기존) · image-credit --strict **0 errors(156/164)** · language-switch 0(1,445) · guide-directory pass · affiliate-cta 214 · agoda 168 · zh-TW 간체자 0.
- **이번 회차 Go2Busan PR [#1024](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1024)** — 브랜치 `content/yeongdo-grazie-ttosia-20261231`. **CI 2/2 pass · MERGEABLE/CLEAN.**
  - `guides/yeongdo-half-day-coastal-route/`(EN)·`ja/guides/yeongdo-half-day/`·`zh-tw/guides/yeongdo-half-day/`에 `id="where-to-eat"` 섹션(스레드 백로그 3순위, 영도) — **그라치에(Grazie)**: Visit Busan `uc_seq=1252`(12-31 확인): 영도구 청학동로 12 · 0507-1392-6860 · 휴무 설·추석 · 11:30–21:30(브레이크 15:00–17:00) · Visit Busan 표기 LO 14:30(제3자 사이트는 저녁 LO 20:30 — 차이 병기) · 감자뇨끼 ₩16,000 · 오징어먹물리조또 ₩17,000. **또시아(Ttosia)**: 한국관광공사 TourAPI(Busan.net 경유, 12-31 확인): 영도구 절영로 6(봉래동1가 91-12 1층) · 0507-1436-3837 · 11:30–21:30(브레이크 15:00–17:00) · LO 14:30 · 화요일 휴무 · 대표메뉴 홍소우육면·마라마파두부&계란볶음밥·찹쌀 꿔바로우·가지튀김(공식 가격 없음 → 2025–2026 방문자 글 기준 대략 ₩11,000–15,000대). 방문객 공개 후기 요약(문장 복사 0·1인칭 0·“실방문 아님” 문구), 출처 명시.
  - `search-index.json` 3건 요약 갱신 · `sitemap.xml` lastmod 3 URL 2026-12-31.
  - **확인 메모: 백로그의 ‘융캉찌에’는 영도가 아니라 수영구 광안해변로277번길 10(민락)이며 미쉐린 가이드 부산 디렉터리 등재 대만 우육탕면집**(+82 51-758-6011, 매일 11:00–15:00·16:00–21:30, ₩, Good for solo dining) — 이번엔 영도 섹션에 넣지 않고 백로그 메모만 정정.
- **좋은날 운세 `/admin/` 실측(15:1x)**: **오늘** 방문자 **184** · 페이지뷰 185 · 결제 0원(어제 30명 — 11:00의 183명/183PV와 같은 봇·스캐너성 단일 조회, 매출 영향 없음). **최근 14일** 방문자 합 303(고유 293) · 0원. **최근 30일** 773(고유 748) · **4,200원/1건**(`intl_en_sin27`·구글). **누적** 1,758명 · 22,000원/12건. AI 정상(1.3~2.1초), 오늘 손님 AI 호출 2건 성공·실패 0, 30일 12건 성공(해외 무료 6·해외 유료 6)/실패 0. 30일 깔때기: 타로 36→확인창 0 · 신년 5→0 · 이름·작명 1→0. 30일 진입: 일본 타로 122 · 대만 2027 115 · 메인 103 · 일본 2027 85 · 일본 첫 화면 79. 14일: 대만 2027 63 · 일본 타로 46 · 메인 42 · 일본 2027 33.
- **이번 회차 좋은날 PR [#234](https://github.com/xkrrudfbs45-afk/joeunnal/pull/234)** — 브랜치 `content/tw-2027-tiangong` — **신규 `/tw/2027/tiangong/` (2027 天公生 2/14)**.
  - 2027 天公生 = **2 月 14 日（日）** 農曆丁未年正月初九(玉皇大帝聖誕); 전날 2/13(六) 23:00 子時부터. 祭拜 시간은 國史館臺灣文獻館《臺灣民俗文物辭典》(初九子時~翌日 07:00) vs 教育部《重編國語辭典修訂本》(0~4時) 두 자료 차이 병기. 頂桌(清素: 麵線 3束·薑鹽·五果·六齋·紅圓紅龜·清茶三杯·甘蔗·天公座·天公金) / 下桌(五牲·麵龜·甜料) 표, 전통 流程, 天公金·天公座, 禁忌·간소화, 天公廟(天公爐·聖旨牌), 앞뒤 날짜 표, K-Saju CTA(`/tw/2027/#s27`·NT$99), **FAQ 9문항+FAQPage JSON-LD**. `您`/`あなた`/`당신` 0 · 간체자 0.
  - 링크: `/tw/2027/index.html` 새 줄 · `guonian`(天公生 링크+목록) · `yuanxiao` · `songshen` · `zouchun` · `kaigong`. `public/sitemap.xml` **123 → 124** · `tests/tw-2027-tiangong.test.js`. **`npm test` 227 pass·0 fail**, `lint:sns` pass. `api/`·가격·결제 무수정.
- **AdSense**: ‘검토 요청’ 버튼 **미클릭** 유지.

### Claude 남은 일
1. **PR #1023 리뷰·머지** — 미쉐린 정짓간 지점 구분·FAQ, JA 송도/zh-TW 전포 제목·메타, EN 막걸리 보강. 머지 후 `/guides/busan-michelin-guide-2027/` 3개 언어의 `#jeongjitgan` 섹션·표·FAQ 확인.
2. **PR #1024 리뷰·머지** — 영도 반나절 가이드 3개 언어 `where-to-eat` 섹션(그라치에·또시아). 머지 후 3개 언어 페이지 확인.
3. **좋은날 PR #234 리뷰·머지** — `/tw/2027/tiangong/` 200·sitemap 124·`/tw/2027/` 링크 확인.
4. **18:00 점검**: 한파주의보 21:00 발효·강풍 예비특보 1/1 00~06·광안리 드론(23:50)·블루라인·송도 공지 변동, GA4 12/31 저녁, GSC 12/30 반영 여부.
5. 남은 후보: `this-week-in-busan` 차기 호(1/7~1/17) 소재 · 융캉찌에(수영·민락, 미쉐린 디렉터리 — 1차 확인 후 미쉐린 가이드 또는 광안리 가이드 반영 검토) · 얇은 JA·zh-TW·EN 가이드(beomeosa-food-guide 826/454자, busan-suyuk-baekban-guide 등) 보강 계속 · 1/2~1/14 SNS 예약 공백(승인 후 편성) · AdSense ‘검토 요청’은 스미스님 승인 전 미클릭.

## 2026-12-31 11:00 KST — 피클: 옥생관 공식정보 정정·31일 기상/한파특보 PR [#1021](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1021) + 신규 1월 겨울 행사 가이드 PR [#1022](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1022) + 좋은날 TW 元宵節 신규 페이지 PR [#233](https://github.com/xkrrudfbs45-afk/joeunnal/pull/233)

- 기준: `main` `86a58881`(라이브, 사이트맵 **415 URL**). **main 머지·배포는 하지 않았다.** 이번 회차 Go2Busan PR 2건(#1021·#1022, 둘 다 base main) + Draft **#1020·#1008·#996·#960·#948·#946** 그대로. #1022 머지 시 사이트맵 415 → **418 URL**, 좋은날 `main` = `e9e7388`(사이트맵 122) → 이번 회차 **PR #233** 오픈(머지 시 123 URL).
- **11:00 실측 (Go2Busan, GA4 `a414338597p561839877`)**:
  - **오늘(12/31 11:1x 부분값)**: 이벤트 **93** · 총 사용자 **20** · 활성 17 · `page_view` 22 · `session_start` 22 · `first_visit` 17 · `user_engagement` 10(8명) · `guide_scroll` 7(4명) · **`affiliate_cta_view` 11 (klook 6·agoda 5)** · `outbound_click` 2 · `click` 1 · `scroll` 1 · **`affiliate_click` 0 · `reader_feedback_click` 0** (어제 같은 시각 34명 → 오늘 20명).
  - **어제(12/30 종일)**: 이벤트 **748** · 총 사용자 **140** · `page_view` 173 · `session_start` 154 · `first_visit` 134 · `user_engagement` 81(69명) · `guide_scroll` 73(49명) · **`affiliate_cta_view` 93 (klook 60·agoda 33)** · `scroll` 12 · `click` 8 · `outbound_click` 8 · `in_page_nav_click` 7 · `lang_suggest_click` 2 · `related_guide_click` 2 · **`affiliate_click` 1 (klook)** · `reader_feedback_click` 0.
  - **최근 7일(12/24~30)**: 이벤트 **3,983** · 총 사용자 **740** · `guide_scroll` 391 · **`affiliate_cta_view` 437 (klook 280·agoda 139·tripcom 18)** · **`affiliate_click` 8 (klook 7·tripcom 1)** · `in_page_nav_click` 60 · `click` 48 · `outbound_click` 48 · `reader_feedback_click` 0. 국가: Japan 164 · Taiwan 147 · Korea 139 · US 80 · Singapore 57 · HK 35 · China 24. 채널(세션): Organic Search 525 · Direct 185 · AI Assistant 54 · Organic Social 40 · Referral 9. 상위 페이지: Busan New Year 2027 63 · zh-TW 드론 40 · JA 드론 38 · 코난展 23 · Haeundae Light Festival 19 · JA illuminations 17 · 홈 12. **28일(12/3~30)**: 이벤트 **9,454** · 총 사용자 **1,837** · `affiliate_click` 12 (klook 7·(not set) 4·tripcom 1) · `reader_feedback_click` 0.
  - **Search Console(`sc-domain:go2busan.com`, 12/29 반영됨)**: 7일(12/23~29) 클릭 **404** · 노출 **18,018** · CTR **2.2%** · 평균 **8.6위** (전 354·16,247·2.2%·9.1) / 28일(12/2~29) 클릭 **898** · 노출 **39,633** · CTR **2.3%** · **10.3위** (전 837·37,650·2.2%·10.6). 7일 저CTR: 「廣安里無人機表演」 6클릭/424노출(1.4%) · 「田浦咖啡街」 2/76 · 「松島海上ケーブルカー」 2/58.
  - **메일(go2busan.travel@gmail.com)**: `newer_than:2d` **0건**.
  - **공식·기상(11:10)**: 광안리 M 드론 최신 공지 12/22(도시철도 연장)·12/17(카운트다운 특별공연) 그대로 → 취소·지연 없음. 해운대블루라인파크 최신 94 「해맞이 특별 열차 & 스카이캡슐 조기 운행」 그대로. 송도해상케이블카 **11:12 운영중**, 오늘 09:00~20:00. countdownbusan·시민의 종 페이지 변동 없음. **기상청 11:00 특보: 부산 한파주의보 발표(발효 12/31 21:00) · 강풍 예비특보 부산(발효 2027-01-01 00~06시) · 풍랑 예비특보 부산앞바다(12/31 18~24시).** 08:00 동네예보(수영구): 12/31 흐림·최고 10℃·강수 없음(어제의 오후 비/눈 예보 빠짐), 19시 7℃ → 23시 4℃; 1/1 맑음 아침 -5℃(07~09시)·낮 -1℃·북서풍 5.5~9.0m/s. Apple Weather 11:09 현재 8℃ 흐림, 1/1 07시 -5℃·풍속 35km/h.
- **이번 회차 Go2Busan PR [#1021](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1021)** — 브랜치 `content/oksaenggwan-weather-20261231`, 커밋 `5a6b3a68`. **CI 2/2 pass(Crawl local SEO hygiene · Rendered layout) · MERGEABLE.**
  - **`guides/busan-old-school-chinese/` EN·JA·zh-TW — 옥생관 공식정보 정정(Visit Busan `uc_seq=2449`, 12/31 확인)**: 전화 **051-245-0298**(중구청은 051-245-8890 — 두 번호 병기) · 운영 **11:30–14:30 / 16:00–20:50**(중구청은 브레이크 14:25 병기) · 휴무 **화요일 + 설·추석 당일** · 가격 7종(**짜장면 ₩6,000·짬뽕·우동 ₩8,000·볶음밥 ₩7,000·탕수육 ₩23,000·깐풍기 ₩35,000·양장피 ₩40,000**, “변동 가능 — 매장 메뉴판 확인” 병기). 기존 “가격 미공개” 문구(Quick facts·표·본문·FAQ·FAQPage JSON-LD) 교체, 출처에 Visit Busan 추가, `dateModified` 2026-12-31, 편집 메모 갱신. 신흥반점은 그대로.
  - **`busan-new-year-countdown-2027`·`this-week-in-busan` EN·JA·zh-TW — 12/31 08:00 기상 + 11:00 특보 최신화**: 31일 흐림·강수 없음(오후 비/눈 예보 해제)·낮 10℃·23시 4~6℃ / 1일 맑음 아침 -5~-7℃·낮 -1℃·북서풍·일출 07:32 / **부산 한파주의보 12/31 21:00 발효, 강풍 예비특보 1/1 00~06, 풍랑 예비특보 31일 밤**. 본문·FAQ(HTML+JSON-LD)·출처·업데이트 로그·hero 메타·`dateModified` 갱신.
  - `sitemap.xml` lastmod 2026-12-31로 9 URL 갱신(URL 수 415 유지).
  - 검증(로컬): build exit 0 · public-quality-audit 420p **0 findings** · seo-audit ERROR 0 · sitemap-hreflang WARN 3(기존) · image-credit --strict 0 errors · language-switch 0 · zh-TW 간체자 0.
- **이번 회차 Go2Busan PR [#1022](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1022)** — 브랜치 `content/january-2027-winter-events`, 커밋 `3bd5fdc8`. **CI 2/2 pass(Crawl local SEO hygiene · Rendered layout) · MERGEABLE.**
  - **신규 `guides/busan-january-2027-winter-events/` EN·JA·zh-TW** — 「Busan in January 2027: Winter Lights, Exhibitions and Concerts」. 2026-12-31 확인 공식 정보만 수록.
    - **빛축제**: 해운대 ~1/10(18:00~23:00) · 밀락 루체 ~1/10(18:00~23:30) · 광복로 ~1/31(17:30~22:30) · 온천천 ~2/10(17:00~23:00) · 서면 ~2/14(시 안내 18:00~24:00) — 전부 무료.
    - **전시**: 모네와 인상파(동구 문화플랫폼, 1/2~3/21, 10:00~19:00, 월·2/7·2/10·3/2 휴관, 성인 ₩12,000/청소년 ₩10,000/어린이 ₩9,000, 얼리버드 ₩8,400(1/1까지 판매·1/31까지 사용), 무료 도슨트 14:00·15:30·17:00, **복제화 명시**) · 샤갈(영화의전당 ~4/8, 10:00~19:00, 2/7만 휴관, ₩20,000/16,000/14,000) · 오래된 극장 영국식 로맨스(~1/24, ₩7,000, 월 미상영, 시네도슨트 1/8·9·15·16) · 귀멸의 칼날(코마플레이 뮤지엄, 1/1~3/31, 10:00~20:00, ₩23,000) · 진격의 거인 FINAL(~4/4, DUEX 부산, ₩26,000) · 명탐정 코난(~2/28, DEEP 부산) · Gagya Geogyeo Go!(~2/14, ₩15,000) · 호빵맨(~1/14) · 크리스마스 라운지 광안(~1/15).
    - **무료 미술관·1/1 휴관**: 부산시립미술관(무료, 화~일 10:00~18:00, 월·1/1 휴관, 현 6전시) · 부산현대미술관(무료, 월·1/1 휴관, 「세상은 어떻게 읽히는가」 12/11~3/28 외).
    - **BEXCO 1월**: JX 1/1~3 · 플라이투더스카이 1/2~3 · 퍼넥스 1/7~10 · 탁재훈쇼 1/9 · 영탁 1/16~17 · 엠씨더맥스 이수 1/16 · JEONGHAN X JOSHUA 1/30~31 · 키즈월드 ~9/19.
    - **날씨**: 1/1 아침 -5~-7℃·한파주의보(12/31 21:00 발효)·강풍 예비특보(1/1 00~06)·일출 07:32. 그 외 취재 안 한 1인칭 체험 0, 기자명 0, FAQ 10문항 + FAQPage JSON-LD, BreadcrumbList·Article JSON-LD, 관련 가이드 링크.
    - **이미지 2장(Wikimedia 신규, image-credits verified 등록)**: `The_Busan_Christmas_Tree_Festival.jpg`(Busan Metropolitan City, CC BY-SA 4.0 — **아카이브 사진, 2026–27 설치 아님 캡션**) · `Busan_Cinema_Center_and_Centum_City_Skyline_at_Night.jpg`(Raja Syazwina RS, CC BY 2.0).
    - **연결**: `sitemap.xml` 415 → **418** · `search-index.json` 397 → **400** · 가이드 목록 3개 언어 각 1줄 · Klook eSIM CTA ×3(`cta-busan-january-2027-winter-events-esim`) · Trip.com CTA ×3(`agoda-stay-busan-january-2027-winter-events-guide`) · `guides/busan-january-2027-winter-events/`(EN·JA·zh-TW).
    - 검증(로컬): build exit 0 · public-quality-audit 423p **0 findings** · seo-audit ERROR 0 · sitemap-hreflang WARN 3(기존) · image-credit --strict 0 errors(156 in use/164 registered) · affiliate-cta --check **214** · Trip.com check **168** · language-switch 0(1,445) · guide-directory-hreflang pass · analytics-navigation pass · social-content 0 · zh-TW 간체자 0.
- **좋은날 운세 `/admin/` 실측(11:1x)**: **오늘** 방문자 **183** · 페이지뷰 183 · 결제 0원(어제 30명 — 12/6의 198명처럼 단일 페이지뷰 급증이라 봇·스캐너 의심, 매출·결제 영향 없음). **최근 14일** 방문자 합 302(고유 292) · 0원. **최근 30일** 방문자 합 772(고유 747) · 4,200원/1건(`intl_en_sin27`·구글). **누적** 1,757명 · 22,000원/12건. AI 정상(1.6초), 오늘 손님 AI 호출 2건 성공·실패 0, 30일 손님 AI 12건 성공·실패 0(해외 무료 6·해외 유료 6). 30일 깔때기: 타로 무료 36→확인창 0 · 신년 4→0 · 이름·작명 1→0. 30일 채널: 바로 접속 712·구글 115·스레드(대만) 14·기타 11·광고 2.
- **이번 회차 좋은날 PR [#233](https://github.com/xkrrudfbs45-afk/joeunnal/pull/233)** — 브랜치 `content/tw-2027-yuanxiao` — **신규 `/tw/2027/yuanxiao/` (元宵節 2/20（六）吃湯圓、賞燈、天官賜福)**.
  - 2027 元宵 = 2 月 20 日（六）農曆丁未年正月十五(전날 2/19 五), 上元節·天官賜福, 前後日子 표(입춘 2/4 09:46·설날 전날 2/5·춘절 2/6·접신 2/9·개시 2/10·개공 2/11·천공생 2/14·원소 2/20·두아 3/9), 吃湯圓(湯圓 vs 元宵), 賞燈/猜燈謎, 拜天官 供品, 輕鬆記, K-Saju CTA(`/tw/2027/#s27`, NT$99), **FAQ 9문항+FAQPage JSON-LD**, `og_2027_tw.png?v=1`.
  - 링크: `/tw/2027/`·`guonian`·`songshen`·`zouchun`·`caiyun`에서 새 페이지로 연결, 새 페이지는 guonian·songshen·zouchun·kaigong·hongbao·an-taisui·guangmingdeng·tianshe·caiyun·lucky-color·zodiac로 연결. `public/sitemap.xml` 122 → **123 URL**.
  - `tests/tw-2027-yuanxiao.test.js` 신설. **`npm test` 223 pass · 0 fail**, `lint:sns` pass. `您`/`あなた`/`당신` 0, 간체자 0. `api/`·가격·결제·`vercel.json` 무수정.
- **AdSense**: ‘검토 요청’ 버튼 **미클릭** 유지.

### Claude 남은 일
1. **PR #1021 리뷰·머지** — 옥생관 공식정보 정정(Visit Busan 병기)·31일 기상·한파특보. 머지 후 `/guides/busan-old-school-chinese/` 3개 언어(전화 051-245-0298·14:30·가격)와 `busan-new-year-countdown-2027`·`this-week-in-busan` 3개 언어 날씨 문구 라이브 확인.
2. **PR #1022 리뷰·머지** — 신규 `busan-january-2027-winter-events` 3개 언어. 머지 후 사이트맵 418·`/guides/busan-january-2027-winter-events/`(ja·zh-tw) 200, eSIM·Trip.com CTA 6자리, 이미지 2장 확인.
3. **좋은날 PR #233 리뷰·머지** — `/tw/2027/yuanxiao/` 200·sitemap 123·index/guonian/songshen/zouchun/caiyun 링크 확인.
4. 12/31 15:00·18:00 점검: 한파주의보(21:00 발효)·강풍 예비특보(1/1 00~06)·광안리 드론·블루라인·송도 공지 변동, 오픈 PR 상태, GA4 12/31.
5. 남은 후보: 부산올랭 2026 우수업소 6~8곳 1차 재확인(QR 메뉴 가이드) · `this-week-in-busan` 차기 호(1/7~1/17) 소재 · 1/2~1/14 SNS 예약 공백(승인 후 편성) · 얇은 JA·zh-TW·EN 가이드 보강 계속 · AdSense ‘검토 요청’은 스미스님 승인 전 미클릭.

## 2026-12-30 18:00 KST — 피클: Instagram 12/31 초안 3건 갱신 PR [#1018](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1018) + 동래 반나절 가이드 3개 언어 보강(배종관동래삼계탕·석정갈비)·JA 금정산성 마끌리 보강·zh-TW 드론쇼 제목 갱신 PR [#1019](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1019)

- 기준: `main` `668b61df`(라이브, 사이트맵 **415 URL**). **main 머지·배포는 하지 않았다.** 이번 회차 PR 2건(#1018·#1019, 둘 다 base main) + Draft **#946·#948·#960·#996·#1008** 그대로.
- **18:00 실측 (Go2Busan)**:
  - **GA4(`a414338597p561839877`) 오늘(12/30 18:1x 부분값)**: 이벤트 **404** · 총 사용자 **78** · `page_view` 98 · `session_start` 84 · `first_visit` 72 · `user_engagement` 45(38명) · `guide_scroll` 39(28명) · **`affiliate_cta_view` klook 27(26명)·agoda 17(16명)=44** · `outbound_click` 6(5명) · `click` 5 · `scroll` 5 · `in_page_nav_click` 3 · `lang_suggest_click` 2 · `related_guide_click` 1 · **`affiliate_click` 0 · `reader_feedback_click` 0**. 11:2x 34명/157 → 15:1x 56명/264 → 18:1x 78명/404(어제 12/29 전체 110명/550).
  - **Search Console(`sc-domain:go2busan.com`)**: 7일(12/22~28) 클릭 **354** · 노출 **16,247** · CTR **2.2%** · 평균 **9.1위** / 28일(12/1~28) 클릭 **837** · 노출 **37,650** · CTR **2.2%** · **10.6위** (12/29 데이터 여전히 미반영).
  - **메일(go2busan.travel@gmail.com)**: `newer_than:2d` 2건, **신규 0**(GSC 축하 메일·Yuna 회신 완료분).
  - **공식·기상(18:10)**: 광안리 M 드론 최신 공지 12/22·12/17 그대로(취소·지연 공지 없음). 해운대블루라인 최신 12/14(해맞이 특별열차) 그대로. 송도해상케이블카 최신 12/29(연간이용권 중단) 그대로. 기상청 16:00 예비특보: **부산 육상 특보 없음**, 남해동부앞바다(부산앞바다 포함) 풍랑 예비특보 12/31 밤. Apple Weather: 12/31 drizzle·49%·1~8℃, 1/1 Windy·−7~2℃·24km/h.
- **이번 회차 Go2Busan PR [#1018](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1018)** — 브랜치 `content/ig-ny2027-drafts-20261230`, 커밋 `31f95312`, base main. **CI 3/3 pass(SEO hygiene · Instagram validate · Rendered layout) · MERGEABLE.**
  - `content/social/instagram/schedule.json` — **12/31 초안 `ig-ny2027-1231-{us,jp,tw}` 카드·캡션 최신화**: 5장→6장(용두산 시민의 종·남포역 1번 출구 카드 추가), 시민의 종 확정안(18:00 포토존~00:12~00:16 신년사·축포, 7,000명, 남포역 1번 출구, 부산튜브 23:00~, 남포동 버스 ~01:00), 날씨(12/31 비/눈 가능·1/1 −7℃·강풍) 반영. 캡션 EN 2,195자(≤2,200)·JA 1,166자·TW 1,101자, 해시태그 7, AI 고지 유지. **`status: draft`·`verification.status: needs_check`·approval 없음 그대로 — 승인 전 게시 금지.** art.prompts를 카드 6장에 1:1 재작성(장소명·글자 없음, stylized 유지). `source-register.json` `ig-ny2027-1231` 사실·출처(연합 12/30·문화일보·주최 프로그램 공지)·확인일 2026-12-30 갱신.
  - 검증: `checkPost` 전 162개 issues 0 · `instagram.test.mjs` 29 pass · `threads --check` OK(348) · threads.test 31 pass · zh-TW 간체자 0 · `あなた/당신/您` 0.
  - **주의**: 카드 아트 프롬프트가 바뀌어 승인 시 아트 렌더가 새로 필요(spec 변경).
- **이번 회차 Go2Busan PR [#1019](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1019)** — 브랜치 `content/dongnae-samgyetang-galbi-20261230`, 커밋 `09e58be0`, base main. **CI 2/2 pass(SEO hygiene · Rendered layout) · MERGEABLE.**
  - **`guides/dongnae-hot-spring-half-day/` EN·JA·zh-TW** — 스레드 백로그 2순위 **배종관동래삼계탕**·**석정갈비** 섹션 추가(미미루·타이빈·동래파전 아래). Visit Busan(visitbusan.net EN·KR / visitbusan.app EN·JA) 2026-12-30 확인: 배종관 — 동래로116번길 39, 051-555-2464, 월·화 휴무, EN/KR 11:00–15:00·17:00–21:00(LO 20:00) vs app 20:30 **병기**, 동래삼계탕 ₩19,000·궁중약계탕 ₩21,000(JA판 18,000/20,000 병기 후 확인 안내). 석정갈비 — 중앙대로1367번길 72, 051-555-7021, 화 휴무, 16:00–23:00, 생갈비(130g)·양념갈비(180g) ₩11,000(2026 지도 표시 약 ₩12,000 병기), 돼지갈비 명시. **방문객 리뷰 요약**(2023~2026 공개 리뷰, 문장 복사 0·1인칭 0): 배종관 — 담백한 국물·부드러운 닭·찹쌀·통밤·파채·겉절이·닭똥집·인삼주·20~40분 웨이팅·포장 시 대기 없음 / 석정갈비 — 부드러운 생갈비(소금)·양념갈비 호불호·감자·₩3,000 통돼지 김치찌개+라면사리·밀면·CatchTable 대기·주차 없음. '고르기' 목록·사이드바·`dateModified`(12/12→12/30)·sitemap lastmod 3 URL 갱신.
  - **`ja/guides/geumjeongsanseong-makgeolli/`** 1,079자 → **1,639자**(본문): 「金井山城をどう巡るか」(마을 음식 가이드 내부링크)·「持ち帰りたい人へ」·FAQ 4문항(`<details>`) 추가 — 얇은 JA 보강 계속.
  - **`zh-tw/guides/gwangalli-drone-show-viewing-tips/` 저CTR 제목·메타**(GSC 「廣安里無人機表演」 3/375=0.8%·6.1위): title/h1/og:title/twitter:title → `廣安里無人機表演時間與觀賞位置｜每週六19:00、21:00・12/31跨年場`(50자), description 106자·og:description·twitter:description 정리('免費·每場約 12 分鐘·12/31 入場 1,200 人').
  - 검증(로컬, CI와 동일): build exit 0 · public-quality-audit **420p 0 findings** · seo-audit **ERROR 0 · WARN 16(기준선)** · sitemap-hreflang WARN 3(기존) · image-credit --strict 0 errors(154/162) · language-switch 0(1,427) · social-content-audit 0 findings.
- **좋은날 운세 `/admin/` 실측(18:1x)**: 오늘 방문 2·페이지뷰 7·결제 0원(어제 9명). 14일 106명(고유 94)·4,200원/1건. 30일 563명(고유 536)·4,200원/1건. **누적 1,546명·22,000원/12건.** AI 정상(응답 1.4초, 오늘 실패 0). 30일 깔때기: 타로 무료 36→확인창 0, 신년 4→0(관리자 '확인창'은 한국 토스 기준). 해외 `ja_tr_seen` 4·`en_tr_seen` 3 vs 한국 `po_tarot` 2(누적). 진입 상위: 일본 타로 117·메인 75·일본 첫 화면 73·고민 입구 58·대만 2027 58·일본 2027 57.
- **이번 회차 좋은날 PR [#232](https://github.com/xkrrudfbs45-afk/joeunnal/pull/232)** — 브랜치 `content/internal-links-20261230`, 커밋 `960ecd4`(+HANDOFF `1bf1cc2`), base main. **CI: test pass · Vercel preview OK · MERGEABLE.** 신규 페이지 없이 내부 연결만: `/ja/2027/`에 kinun·renai·kaiunbi·rokuyo·oshogatsu·setsubun·risshun·toshiotoko 8쪽, `/tw/2027/`에 caiyun·ganqing·lichun 3쪽(sitemap 등록 페이지인데 인덱스 링크 0), `/ja/tarot/`에 `/ja/k-saju/` 링크. `tests/internal-links-20261230.test.js` 신설. **`npm test` 219 pass · 0 fail**(`api/`·가격·결제·sitemap 무수정).
- **AdSense**: ‘검토 요청’ 버튼 **미클릭** 유지. 얇은 글 잔여 JA 6·zh-TW 17(18시 재계산) — 이번 회차 JA 마끌리 1쪽 축소.

### Claude 남은 일
1. **PR #1018 리뷰·머지** — IG 12/31 초안 3건 갱신. **머지해도 status draft라 게시는 스미스님 승인 후.** 승인 시 아트 렌더 새로 필요.
2. **PR #1019 리뷰·머지** — 동래 가이드 3개 언어 보강 등. 머지 후 `/guides/dongnae-hot-spring-half-day/` 3개 언어 확인.
3. **좋은날 PR #232 리뷰·머지** — 내부 링크 정리. 머지 후 `/ja/2027/`·`/tw/2027/` 하단 링크 확인.
4. **12/31 IG 초안 승인 여부** — 12/31 03:00(JP)/04:00(TW)/17:00(US) UTC 게시 예정. 승인은 소유자 몫.
5. 12/31 15:00·18:00 점검: 공지 변동(비/눈·한파·강풍 시 지연·취소)·기상특보·오픈 PR. 다음 회차 후보: 맛찬들·하나돈까스(동래) 검증, 얇은 zh-TW 17·JA 6쪽 보강 계속, AdSense ‘검토 요청’은 스미스님 승인 전 미클릭.

## 2026-12-30 15:00 KST — 피클: 31일 Threads 초안 3건 문구 갱신 PR [#1016](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1016) + 지역 점심 신규 가이드·재첩국 가이드 3배 보강 PR [#1017](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1017) + 좋은날 운세 타로 전환 경로 정리 PR [#231](https://github.com/xkrrudfbs45-afk/joeunnal/pull/231)

- 기준: `main` `7c94ec03`(라이브, 사이트맵 **412 URL**). **main 머지·배포는 하지 않았다.** 이번 회차 PR 2건(#1016·#1017, 둘 다 base main) + Draft **#946·#948·#960·#996·#1008** 그대로. #1017 머지 시 사이트맵 412 → **415 URL**, 좋은날 `main` = `8bbdc12`(#230), 오픈 PR 0 → 이번 회차 **PR #231** 오픈.
- **15:00 실측 (Go2Busan)**:
  - **GA4(`a414338597p561839877`) 오늘(12/30 15:1x 부분값)**: 이벤트 **264** · 총 사용자 **56** · 활성 54 · `page_view` 63 · `session_start` 59 · `first_visit` 52 · `user_engagement` 28(24명) · `guide_scroll` 21(17명) · **`affiliate_cta_view` klook 19(18명)·agoda 10(10명)=29** · `outbound_click` 4(3명) · `click` 3(2명) · `in_page_nav_click` 2(2명) · `scroll` 2(2명) · `lang_suggest_click` 1(1명) · **`affiliate_click` 0 · `reader_feedback_click` 0**. 11:2x 34명/157이벤트 → 15:1x 56명/264이벤트(어제 12/29 전체 110명/550이벤트, 오늘 15시까지 절반 수준).
  - **GA4 최근 7일(12/23~29, 11:00와 동일)**: `page_view` 863 · `session_start` 759 · `first_visit` 688 · `guide_scroll` 346 · **`affiliate_cta_view` 379** · `user_engagement` 347 · `scroll` 81. 국가: Japan 147 · Taiwan 131 · Korea 114 · US 96 · Singapore 48 · HK 33 · China 30. 채널: Organic Search 445 · Direct 199 · Organic Social 55 · AI Assistant 51 · Referral 7. 상위: Busan New Year 2027 37 · JA 드론쇼 34 · zh-TW 드론쇼 33 · JA 일루미네이션 17 · 2027 설 14. **28일(12/2~29)**: 이벤트 **8,888** · 총 사용자 **1,742**(11:00 동일).
  - **Search Console(`sc-domain:go2busan.com`)**: 7일(12/22~28) 클릭 **354** · 노출 **16,247** · CTR **2.2%** · 평균 **9.1위** / 28일(12/1~28) 클릭 **837** · 노출 **37,650** · CTR **2.2%** · **10.6위** (12/29 데이터 미반영, 11:00와 동일). **저CTR 검색어(28일)**: 「廣安里無人機表演」 클릭 3/노출 375 = **0.8%**(6.1위) · 「plan a fan-focused travel itinerary to jimin's favorite spots in busan」 2/367 = **0.5%**(4.0위).
  - **메일(go2busan.travel@gmail.com)**: `newer_than:2d` 2건, **신규 0** — 12/29 09:52 GSC 800클릭 축하, 12/29 08:26 Yuna(회신 완료).
  - **공식·기상(15:05)**: 광안리 M 드론 최신 공지 12/22(도시철도 연장)·12/17(카운트다운 특별공연) 그대로 → 취소·지연 없음. 해운대블루라인파크 최신 「2027 새해맞이 해맞이 특별 열차 & 스카이캡슐 조기 운행 안내」 그대로. 송도해상케이블카 최신 12/29 「연간이용권 신규 가입 중단 및 자유이용권 폐지」 그대로. 기상청 10:00 특보: **부산 육상 특보 없음**, 부산 앞바다 풍랑주의보, 풍랑 예비특보(남해동부바깥먼바다, 12/31 새벽) · 12/31 오후~1/1 비/눈·한파·강풍 전망 유효. Apple Weather 15:00: 현재 6℃ · 12/31 흐림 8/1℃ 강수 0% · 1/1 Windy 2/-7℃(07시 -7℃, 풍속 29km/h).
- **이번 회차 Go2Busan PR [#1016](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1016)** — 브랜치 `content/threads-nye-drafts-20261230`, base main, 커밋 `a4983e82`. **CI 3/3 pass(SEO hygiene · Threads validate · Rendered layout) · MERGEABLE/CLEAN.**
  - 대상: `content/social/threads-30day/schedule.json` + `marketing/threads-december-2026-calendar.md`(둘 동일 유지, `build-schedule.mjs --check` 통과) + `CHANGELOG.md` — **12/31 초안 3건 `d58-jp-1`·`d58-us-1`·`d57-tw-1`**.
  - **status는 `draft` 그대로, `verification.status: needs_check`, approval 없음(승인 전 게시 금지).** 같은 id·슬롯·UTC 유지, 게시물 추가·이동 없음.
  - 반영: 시민의 종 확정안(18:00~23:30 포토존 / 20:00~23:30 시민서비스·참여 / 23:00~23:55 송년음악제 / 23:55~00:00 카운트다운 / 00:00~00:12 타종 33회 / 00:12~00:16 신년사·축포 / 7,000명 총량제·조기 에스컬레이터 통제 / 남포역 1번 출구 + 약 100m 에스컬레이터 / 부산튜브 23:00~ 생중계) + 기상청 12/30 04:40 예보(12/31 오후 비/눈 5mm 미만, 1/1 -15~-3℃ 약 10℃ 급락, 돌풍 55·해안 70km/h↑). JP 글에는 보도 기준 남포동 시내버스 6개 노선 ~01:00 연장도 포함. 글자 수: JP 490 / US 499 / TW 494(Threads 500 제한 — 12/28판의 종착역 시각·광안리 통제/Wi-Fi 문구는 링크 가이드로 넘기고 정리).
  - 검증: `node scripts/threads/build-schedule.mjs --check` OK(348 posts) · `node --test scripts/threads/threads.test.mjs` 31 pass · `checkPost` 3건 issues 0(TW 간체자 0).
  - **Instagram 초안 `ig-ny2027-1231-{jp,tw,us}`는 아직 12/28 문구(시민의 종 확정안 미반영)** — 이번 PR 범위 밖(별도 회차 필요).
- **이번 회차 Go2Busan PR [#1017](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1017)** — 브랜치 `content/local-lunch-jaecheopguk-20261230`, base main, 커밋 `6a624af3`(+HANDOFF). **CI 2/2 pass(SEO hygiene · Rendered layout) · MERGEABLE/CLEAN.**
  - **① 신규 `guides/busan-local-lunch-kalguksu-galbitang/` EN·JA·zh-TW** — 「Busan Local Lunch: Gongwon Kalguksu (Daeyeon) and Daegwolanjib (Sasang)」.
    - **공원칼국수(Gongwon Kalguksu)** — Visit Busan `visitbusan.app`(ko/en) + 한국관광공사 `visitkorea.or.kr`(cotid `4da5c687-d36e-4535-951c-0a203da896a8`): 남구 **유엔평화로 110**(대연동, 유엔기념공원 맞은편·부산문화회관 인근) · 051-611-3913 · 메뉴 물총조개탕/공원칼국수/왕만두/보쌈/미니보쌈 · 주차는 유엔기념공원 공영주차장(식당에서 영수증 확인). **KTO TourAPI 공개정보(Busan.net 12/30 갱신): 10:20~21:00(LO 20:20), 월 휴무** — 2024~2026 리뷰의 10:30~21:00/LO 20:30과 차이를 병기하고 전화 확인 안내. 공식에 가격 없음 → 가격 미표기.
    - **대궐안집(Daegwolanjib)** — Visit Busan + 한국관광공사 VisitKorea(vcontsId 106341 중/영 11:30~22:00·브레이크 15:00~17:00·공휴일 휴무 / 106312 러 11:30~21:30·연중무휴 — **언어판 간 불일치 명시, 전화 확인 안내**) + 사상구 공식 안심식당 목록(2021-04-22 지정): 사상구 **광장로 68**(괘법동, 사상버스터미널 맞은편) · 051-322-1223 · 한우구이/갈비탕/야채불고기전골/냉면 · **점심 한정 소뼈 갈비탕(11시부터, 보통 14시 전 소진 — Visit Busan)** · 자체 주차. 공식 홈페이지 daegwolahnjib.com은 12/30 열람 불가 명시. 가격 미표기(리뷰에서 2024~2026 약 ₩20,000 언급, “검증된 리뷰 관찰”로 표기).
    - **방문객 리뷰 요약**(2020~2026 공개 리뷰·블로그, 문장 복사 0·1인칭 체험 0): 공원칼국수 — 조개 가득한 맑고 깊은 국물, 매우 매운 김치+석박지, 왕만두(반띵 3개), 보쌈/미니보쌈, 양 많음, 20~40분 대기, 호불호 / 대궐안집 — 진하고 고소한 국물(약간 짜거나 느끼하다는 의견), 큼직한 갈비 4~5대, 마늘종·양파장아찌·깍두기, 11:30 전 대기, 가격·호불호.
    - 사진 2장(Wikimedia Commons, **일반 요리 사진·이 집 음식 아님 캡션**): `Bajirak-kalguksu 20230126 001.jpg`(Mobius6, CC BY-SA 4.0, 6000×4000, 커버·og:image) · `Galbitang 갈비탕 beeniru.jpg`(Beeniru, CC BY-SA 3.0, 3008×2000) — `image-credits.json` verified 등록(12/30), 페이지 내 중복 0.
    - FAQ 9문항 + FAQPage JSON-LD, BreadcrumbList·Article JSON-LD(datePublished/dateModified 2026-12-30), Klook eSIM CTA ×3(`cta-busan-local-lunch-kalguksu-galbitang-esim`) · Trip.com 숙소 CTA ×3(`agoda-stay-busan-local-lunch-kalguksu-galbitang-guide`), `search-index.json` 394 → **397**, 가이드 목록 3개 언어 각 1줄, `sitemap.xml` 412 → **415 URL**.
  - **② `guides/busan-jaecheopguk-history/` EN·JA·zh-TW 보강**(최하위권 353단어/879자/695자 → 대폭 증량): 재첩(기수역 조개)과 맛(맑은 국물·부추·해장), **삼락재첩거리**(사상구, 조선 후기~, 할매 재첩국 1975·3대째, 1987 낙동강 하구둑, 2000 사상구 공식 지정, 현재 4곳 — 사상구·국제신문 2026-11-18·부산역사문화대전), 노포 표(할매 재첩국 051-301-5321·하동 재첩국 051-301-7200), 특별전 「재첩, 부산을 품다」(부산어촌민속관, 2025-05-23~2026-07-26 게재, 종료), 신규 가이드 연결, FAQ 5문항(빌드 FAQPage JSON-LD 자동 생성), dateModified 2026-12-30·microcopy 수정·사이트맵 lastmod 3 URL.
  - 검증(로컬, CI와 같은 명령): build exit 0 · public-quality-audit **420p 0 findings** · seo-audit **ERROR 0 · WARN 16(기준선)** · sitemap-hreflang WARN 3(기존) · image-credit --strict **0 errors(154 in use/162 registered)** · language-switch 0(1,427) · guide-directory pass · affiliate-cta 211 · agoda 165 · zh-TW 간체자 0.
- **좋은날 운세 `/admin/` 실측(15:1x)**: **오늘** 방문자 2 · 페이지뷰 7 · 결제 0원(어제 9명). **최근 14일** 방문자 합 106(고유 94) · 4,200원/1건. **최근 30일** 방문자 합 563(고유 536) · 4,200원/1건. **누적** 1,546명 · 22,000원/12건. 30일 채널: 바로 접속 508·구글 115·스레드(대만) 14·기타 9·광고 2. 진입: 일본 타로 117·메인 75·일본 첫 화면 73·고민 입구 58·대만 2027 58·일본 2027 57·2027 띠별 운세 37·영어 첫 화면 28. **깔때기 30일: 타로 무료 36 → 확인창 0(0%) · 신년 4 → 0 · 이름·작명 1 → 0.** 신년 단계: /2027 열람 21회·띠 누름 1·신년 결과 봄 4·결제 버튼 0. AI 정상(1.0초), 30일 손님 AI 호출 10건(해외 무료 번역 4·해외 유료 6) 실패 0. **메모: 확인창 `po_tarot`는 토스 결제(한국어 페이지) 전용 이벤트라 해외 PayPal 타로는 추이만 `ja_tr_*`/`tw_tr_*`/`en_tr_*` 메뉴로 보임(누적 ja_tr_seen 4·en_tr_seen 3, `*_tr_pc_*` 0)** → 깔때기 0은 측정 착시가 큼.
- **이번 회차 좋은날 PR [#231](https://github.com/xkrrudfbs45-afk/joeunnal/pull/231)** — 브랜치 `content/tarot-checkout-path-20261230`, 커밋 `4bb0964`, base main. **`npm test` 215 pass · 0 fail.**
  - `/ja/tarot/`·`/tw/tarot/`·`/en/tarot/`: ① 무료 3장 결과 CTA(resultBridge/“Read the full answer…”)와 `#pay` 사이에 있던 **공유 버튼(LINE/share)을 `#pay` 블록 뒤로 이동**해 무료 결과→결제 경로에 방해 요소 제거 ② 결과 CTA 옆에 **입문 가격 표시** 추가(JA `3枚鑑定 ¥300 から · じっくり個別鑑定 ¥700` / TW `三張牌解讀 NT$69 起 · 深度個人解讀 NT$159` / EN `Full readings from US$1.99`).
  - `tests/tarot-checkout-path.test.js` 신설(공유 버튼이 `#pay` 이후인지, 가격 표시 위치, `あなた`/`당신`/`您` 0). 가격·결제·`api/`·`vercel.json` 무수정.
- **AdSense**: ‘검토 요청’ 버튼 **미클릭** 유지. 얇은 글 보강은 이번 회차 재첩국 가이드로 계속.

### Claude 남은 일
1. **PR #1016 리뷰·머지 판단** — 31일 Threads 초안 3건 문구 갱신(시민의 종 확정안·기상). **status는 `draft` 유지 — 게시는 스미스님 승인 후.** 머지 후에도 스미스님 승인 없으면 게시 금지.
2. **PR #1017 리뷰·머지** — 신규 `busan-local-lunch-kalguksu-galbitang` 3개 언어 + `busan-jaecheopguk-history` 3개 언어 보강. 머지 시 사이트맵 415·`/guides/busan-local-lunch-kalguksu-galbitang/`(ja·zh-tw) 200 확인.
3. **좋은날 PR #231 리뷰·머지** — 타로 JA/TW/EN 결제 경로 정리. 머지 후 `/ja/tarot/`·`/tw/tarot/`·`/en/tarot/`에서 공유 버튼 위치·가격 표시 확인.
4. **Instagram `ig-ny2027-1231-{jp,tw,us}` 초안** — 아직 12/28 문구(시민의 종 확정안 미반영). 승인 전에 문구 갱신 필요(별도 PR 또는 Claude 작업).
5. **해외 타로 깔때기 측정 정리(선택)** — 관리자 깔때기 ‘타로 확인창’이 한국 토스 전용(`po_tarot`)이라 해외 PayPal 타로가 0으로 보임. 해외 퍼널(`ja_tr_seen`→`pc`→`ok`)을 관리자 화면에 별도 표기하면 다음 회차 우선순위 판단이 정확해짐(admin/·api/ 변경이라 별도 판단 필요).
6. 12/31 15:00·18:00 점검: 광안리 드론·블루라인·송도 공지 변동(비/눈·한파·강풍 시 지연·취소), 기상특보, 오픈 PR 상태. 다음 회차 후보: 배종관 동래삼계탕·석정갈비(동래) · 얇은 JA·zh-TW·EN 가이드(금정산 막걸리 355단어 등) 보강 계속 · AdSense ‘검토 요청’은 스미스님 승인 전 미클릭.

## 2026-12-30 11:00 KST — 피클: 12/31 시민의 종 확정안·기상 반영 PR [#1014](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1014) + 노포 중식 신규 'busan-old-school-chinese'·야키토리 백탄 보강 PR [#1015](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1015)

- 기준: `main` `fc8bc671`(라이브, 사이트맵 **409 URL**). **main 머지·배포는 하지 않았다.** 이번 회차 PR 2건(#1014·#1015, 둘 다 base main) + Draft **#946·#948·#960·#996·#1008** 그대로. #1015 머지 시 사이트맵 409 → **412 URL**.
- **11:00 실측 (Go2Busan)**:
  - **GA4(`a414338597p561839877`) 오늘(12/30 11:2x 부분값)**: 이벤트 **157** · 총 사용자 **34** · 활성 33 · `page_view` 36 · `session_start` 34 · `first_visit` 32 · `user_engagement` 16(14명) · **`affiliate_cta_view` klook 14(14명)·agoda 8(8명)** · `guide_scroll` 13(12명) · `click` 1 · `lang_suggest_click` 1 · `outbound_click` 1 · **`affiliate_click` 0 · `reader_feedback_click` 0** (어제 12/29 11:00 13명 → 오늘 34명).
  - **GA4 최근 7일(홈 카드, 12/23~29)**: `page_view` 863 · `session_start` 759 · `first_visit` 688 · `guide_scroll` 346 · **`affiliate_cta_view` 379** · `user_engagement` 347 · `scroll` 81. 국가: Japan 147 · Taiwan 131 · Korea 114 · US 96 · Singapore 48 · HK 33 · China 30. 채널: Organic Search 445 · Direct 199 · Organic Social 55 · AI Assistant 51 · Referral 7. 상위 페이지: Busan New Year 2027 37 · JA 드론쇼 34 · zh-TW 드론쇼 33 · JA 일루미네이션 17 · 2027 설 명절 14. **28일(12/2~29)**: 이벤트 **8,888** · 총 사용자 **1,742** (12/1~28 8,522·1,671 → 12/29 하루 +366·+71).
  - **Search Console(`sc-domain:go2busan.com`)**: 7일(12/22~28) 클릭 **354** · 노출 **16,247** · CTR **2.2%** · 평균 **9.1위** (전 12/21~27 313·14,604·2.1%·9.2). 28일(12/1~28) 클릭 **837** · 노출 **37,650** · CTR **2.2%** · **10.6위** (전 809·36,029·2.2%·10.8).
  - **메일(go2busan.travel@gmail.com)**: `newer_than:2d` 3건, **신규 0** — 최신 12/29 09:52 GSC 800클릭 축하, 12/29 08:26 Yuna(회신 완료), 12/28 14:50 TableJourney.
  - **공식·기상(11:20)**: 광안리 M 드론 최신 공지 12/22(도시철도 연장)·12/17(카운트다운 특별공연) 그대로 → 취소·지연 없음. 해운대블루라인파크 최신 94(해맞이 특별열차) 그대로. 송도해상케이블카 최신 134(12/29 자유이용권 폐지) 그대로. 기상청(12/30 04:00 특보·06:20): **부산 육상 특보 없음**, 부산 앞바다 풍랑주의보 · 12/31 오후부터 비/눈(경상권 5mm 미만) · 1/1 아침 -15~-3℃(약 10℃ 급락)·낮 -9~0℃ · 31일 오후~1일 순간풍속 55km/h(해안 70km/h↑). Apple Weather 11:06 부산 4℃ · 12/31 흐림 8/1℃ 강수 0% · 1/1 Windy 3/-7℃.
  - **SNS**: 12/31 Threads 3건(**`d58-jp-1`·`d58-us-1`·`d57-tw-1`**) 여전히 `draft`·`verification needs_check` — 문구는 12/28 발표(104분·48회) 반영판 그대로이고 **시민의 종 확정안은 미반영**. 승인은 소유자 몫이라 status는 건드리지 않았다.
- **12/31 시민의 종 타종행사 확정안 (부산시 12/30 발표 — 연합 07:53·문화일보 07:57·뉴스1 08:20, 주최 program 카드뉴스 12/30 직접 확인)**: **18:00~23:30 포토존**(붉은 말·붉은 양·보름달) / **20:00~23:30 시민서비스**(커피·녹차·옥수수수염차, 핫팩)·**참여**(슬로건 만들기, 느린 우체통) / **23:00~23:55 송년음악제**(프로젝트 소행성·세레나데) / **23:55~00:00 타종자 소개·카운트다운** / **00:00~00:12 타종 33회**(희망·사랑·평화 3조 각 11회, 20명 = 기관대표 5[시장·시의회 의장·중구청장·교육감·상공회의소 회장] + 시민대표 15) / **00:12~00:16 신년사·축포** / **7,000명 총량제**·주요 진출입로 6곳·혼잡 시 에스컬레이터 조기 통제 / **남포동 경유 시내버스 6·8·30·71·심야2·1003 ~01:00경**(보도 기준)·**광복로 차 없는 거리** 연장 / **부산튜브 23:00~ 생중계** / 남포역 1번 출구 100m 후 에스컬레이터, 문의 051-713-5066.
- **이번 회차 Go2Busan PR [#1014](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1014)** — 브랜치 `content/nye-bell-weather-20261230`, base main, 커밋 `b5d6517a`. **CI 2/2 pass(Crawl local SEO hygiene · Rendered layout) · MERGEABLE/CLEAN.**
  - **`guides/busan-new-year-countdown-2027/` EN·JA·zh-TW**: ① 새 섹션 「The Citizen’s Bell-tolling Ceremony at Yongdusan Park: confirmed programme」 — 표(18:00~00:16), 7,000명 총량제·6개 진출입구·조기 통제, 남포역 1번 출구 경로·문의, 시내버스 6개 노선·광복로 연장·부산튜브 23:00 생중계, 출처(연합·문화일보·주최·MyBusan) ② 새 섹션 「New Year weather」 — 기상청 12/30 04:40 예보(12/31 오후 비/눈 5mm 미만, 1/1 -15~-3℃ 약 10℃ 급락, 강풍 55·해안 70km/h↑, 부산 육상 특보 없음·앞바다 풍랑주의보; 다른 예보는 31일 건조 표시 → 당일 재확인) ③ ‘What is confirmed’ callout·confirmed-event 문단의 “미확인” 문구 교체 ④ FAQ 답변 갱신 + 날씨 FAQ 신설(FAQPage JSON-LD 동기화) ⑤ 공식 출처 5건 추가 ⑥ Article JSON-LD `dateModified` 신설 2026-12-30·편집 메모 갱신.
  - **`guides/this-week-in-busan/` EN·JA·zh-TW**: 핵심 날짜 문단, 용두산 섹션(표·7,000명·남포역 1번 출구·시내버스·부산튜브), 새 Weather 하위 섹션, getting-home에 시내버스 bullet, `dateModified` 2026-12-30, 헤더 날짜 30 December.
  - `sitemap.xml` lastmod 6 URL → 2026-12-30.
  - 검증(로컬): `sh scripts/build-static.sh` exit 0 · public-quality-audit **414p 0 findings** · seo-audit **ERROR 0 · WARN 16** · sitemap-hreflang WARN 3(기존) · image-credit --strict 0 errors · language-switch 0 · guide-directory pass · CTA/Trip.com/place-map/enhance-images/social-meta/social-content ok.
- **이번 회차 Go2Busan PR [#1015](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1015)** — 브랜치 `content/old-school-chinese-yakitori-20261230`, base main, 커밋 `fb0fe36a`(+HANDOFF 커밋). **CI 2/2 pass(Crawl local SEO hygiene · Rendered layout) · MERGEABLE/CLEAN.**
  - **① 신규 `guides/busan-old-school-chinese/` EN·JA·zh-TW** — 「Busan Old-School Chinese: Oksaenggwan (since 1951) and Sinheungbanjeom」.
    - **옥생관**: 중구 공식 관광(맛있DAY, 2026-11-25 최종수정·12/30 확인) — 중구 대청로 66, 051-245-8890, 화 휴무, 11:30–14:25 / 16:00–20:50, 대표 탕수육·짜장면, “1951년 개업, 부산에서 가장 오래된 중식당 중 한 곳”.
    - **신흥반점**: Visit Busan `uc_seq=1121` — 서구 충무대로 284-1, 051-242-6164, 일 휴무, 월–토 11:00–20:00(브레이크 13:50–16:00, LO 19:30), 대표 짬뽕·자장면·깐풍기·삼선볶음밥, “화교 가족 2대 55년”.
    - **방문객 리뷰 요약**(객관적 요약, 직접 인용·1인칭 체험 0건, “not a visit” 명시): 옥생관 — 찹쌀옷 탕수육(부먹·양 갈림), 간짜장(촉촉한 소스·계란), 담백한 짬뽕, 군만두·광동밥, 양 적음 의견, 대기표 없는 줄서기·화요 휴무 / 신흥반점 — 흰 국물 삼선짬뽕(불향), 사천짬뽕, 깐풍기(새콤매콤), 사천짜장, “빨간 게 실력” 의견, 오래된 내부·점심 대기.
    - **가격 미표기**(두 공식 페이지 모두 없음 → 현장 확인 문구), FAQ 8문항 + FAQPage JSON-LD, 비교표·메뉴 단어 표·반나절 동선·내부링크·출처.
    - 사진 3장: Wikimedia Commons 일반 요리 사진 — `Jajangmyeon by KFoodaddict.jpg`(CC BY 2.0)·`Korean_Chinese_cuisine-sweet_and_sour_pork-Tangsuyuk.jpg`(CC BY-SA 4.0)·`Samseon_jjamppong.jpg`(CC BY 4.0) — Commons API 12/30 확인 후 `image-credits.json` verified 등록, “이 집 음식 아님” 캡션(삼선짬뽕 사진은 빨간 버전이라 신흥반점은 흰 국물이라고 캡션에 명시). 페이지 내 중복 0.
    - Klook eSIM CTA ×3(`cta-busan-old-school-chinese-esim`, getting-there 앞) · Trip.com 숙소 CTA ×3(`agoda-stay-busan-old-school-chinese-guide`, where-to-stay 앞) · `search-index.json` 391 → **394** · 가이드 목록 3개 언어 각 1줄 · `sitemap.xml` 409 → **412**.
  - **② `guides/busan-yakitori-guide/` EN·JA·zh-TW 보강** — 새 섹션 「Yakitori Baektan (야키토리 백탄), Millak-dong — two courses, and not a MICHELIN listing」: Visit Busan `uc_seq=2361` — 수영구 민락로13번길 21, 2층 · 0507-1332-6043 · 17:30–23:30 · 월 휴무 · **백코스 ₩35,000 · 탄코스 ₩19,000** · 코스 후 단품 추가. 리뷰 요약(백코스 구성·탄코스는 가볍게·닭목살/안심/염통/츠쿠네·닭곰탕·1코스+1주류·카운터석·예약 앱), “다른 사이트는 가격·시간이 다르니 예약 시 확인, 해운대·서면 지점 있음 → 광안리(민락) 지점 확인” 주의. FAQ 2문항 + FAQPage JSON-LD, 출처 추가, `dateModified` 2026-12-30, sitemap lastmod 3 URL.
  - 검증(로컬, CI와 같은 명령): build exit 0 · public-quality-audit **417p 0 findings** · seo-audit **ERROR 0 · WARN 16(기준선)** · sitemap-hreflang WARN 3(기존) · image-credit --strict **0 errors(152 in use/160 registered)** · affiliate-cta 208 · Trip.com 162 · language-switch 0 · guide-directory pass · social-meta 0 gap · social-content 0.
- **좋은날 운세 `/admin/` 실측(11:2x)**: **오늘** 방문자 1 · 페이지뷰 2 · 결제 0원(어제 9명). **최근 14일** 방문자 합 105(고유 93) · 4,200원/1건. **최근 30일** 방문자 합 562(고유 535) · 4,200원/1건. **누적** 1,545명 · 22,000원/12건. 30일 채널: 바로 접속 507·구글 113·스레드(대만) 14·기타 9·광고 2. 진입: 일본 타로 114·메인 75·일본 첫 화면 71·고민 입구 58·대만 2027 58·일본 2027 57. **깔때기 30일: 타로 무료 36 → 확인창 0(0%) · 신년 4 → 0 · 이름·작명 1 → 0.** 상품별 결제 1건(`intl_en_sin27`·구글). AI 정상(응답 1.4초), 30일 손님 호출 10건(해외 무료 번역 4·유료 번역 6) 실패 0. 좋은날 `main` = `c2a871dc`, 사이트맵 121 URL, 오픈 PR 0건 → 이번 회차 **PR [#230](https://github.com/xkrrudfbs45-afk/joeunnal/pull/230)** 오픈 — **신규 `/tw/2027/songshen/`(送神日, 2027 1/31(일) 農曆十二月廿四 · 接神 2/9(화) 正月初四 · 除夕 2/5(금) 十二月廿九 · 尾牙 1/23 · 提前廿三 1/30 · 立春 2/4 09:46)** — 送神早·接神晚 시간, 供品(甜湯圓·灶糖·發糕·水果·清茶/酒 3 杯, 壽金·刈金·甲馬/雲馬), 清屯 순서(神明→祖先, 香爐 湯匙로 舀기·倒爐 금지, 神像 乾布, 守喪 未對年 제외), FAQ 9문항+FAQPage JSON-LD, `/tw/2027/#s27` CTA·NT$99, `og:image` = 기존 번체 카드 `og_2027_tw.png?v=1`(간체자 0). 내부링크: `/tw/2027/`·`guonian`·`kaigong`·`weiya`·`guangmingdeng`에서 새 페이지로 연결, `public/sitemap.xml` 121 → **122 URL**. `tests/tw-2027-songshen.test.js` 신설, `npm test` **212 pass · 0 fail**, `lint:sns` pass. **CI test pass · Vercel preview pass · MERGEABLE/CLEAN.** 가격·결제·`api/`·`vercel.json` 무수정.
- **AdSense**: ‘검토 요청’ 버튼 **미클릭** 유지. 얇은 글 보강은 다음 회차에도 계속.

### Claude 남은 일
1. **PR #1014 리뷰·머지·배포(최우선, 12/31 전날)** — 머지 후 `/guides/busan-new-year-countdown-2027/`·`/ja/…`·`/zh-tw/…`, `/guides/this-week-in-busan/` 3개 언어 라이브 반영과 사이트맵 409 확인.
2. **PR #1015 리뷰·머지** — 신규 `busan-old-school-chinese` 3개 언어 + yakitori 백탄 보강. 머지 후 사이트맵 412·`/guides/busan-old-school-chinese/`(ja·zh-tw) 200 확인.
3. **Threads 12/31 초안 3건(`d58-jp-1`·`d58-us-1`·`d57-tw-1`) 문구 갱신 + 승인 요청** — 여전히 `draft`·`needs_check`. 시민의 종 확정안(18:00 포토존 / 20:00 사전행사 / 23:00 음악제 / 00:00 33회 / 00:12~00:16 신년사·축포 / 7,000명 / 부산튜브 23:00)이 나왔으므로 초안 문구를 이 내용으로 바꾼 뒤 **스미스님 승인**을 받아야 게시된다(승인 없이 status 변경 금지). Instagram `ig-ny2027-1231-{jp,tw,us}` 초안도 같은 내용으로 점검.
4. 12/31 15:00·18:00 점검: 광안리 드론·블루라인파크·송도해상케이블카 공지 변동(기상 악화 시 지연·취소), 기상특보(31일 비/눈·1일 한파·강풍), 오픈 PR 상태.
5. 다음 회차 후보: 그린파치(공식 영업시간 확인 후) · 얇은 JA·zh-TW·EN 가이드 보강 계속 · `Taejongdae_Park_Danubi.jpg` 대체 후보 · 좋은날 TW `/tw/2027/songshen/`(2027 送神日 1/31·接神 2/9, 후보 P1 — 이번 회차 미착수) · AdSense ‘검토 요청’은 스미스님 승인 전 미클릭.

## 2026-12-30 09:05 KST — 피클: PR [#1012](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1012) 백화양곱창 3개 언어 **출처 범위 라벨 정리** 커밋 (#946 05:32 코멘트 요구 반영)

- #946 코멘트(2026-12-30 01:33·05:32 KST) 요구: Visit Busan 대표 정보와 1호점 공식 홈페이지 정보를 **출처 범위 라벨로 구분**하고, 전화번호·창업연도를 합치지 말 것. 창업연도는 출처 간 불일치를 명시하고 업주 확인 전 단정 금지.
- PR #1012 기존 본문은 주소·전화·창업연도를 이미 출처별로 나눠 표기했으나 ① 음료 가격(소주·맥주 5,000원·음료 2,000원)이 두 출처 공통인 것처럼 서술 ② 주소 표의 영업시간에 출처 표시 없음 ③ Visit Busan 노포 목록의 **“1950년대 개업”** 미반영(→ 1963년만 남아 창업연도가 확정된 것처럼 읽힘) ④ 지도 앱 안내가 051-245-0105만 제시.
- 수정(EN·JA·zh-TW 동일): 음료 가격은 1호점 홈페이지 단독 출처로 명시 · 영업시간 “두 출처 동일” 표기 · **「창업연도」 문단 신설**(1호점 1963 / Visit Busan “70년 이상” / Visit Busan 노포 목록 “1950년대 개업” — 출처별 보존, 업주 미확인 명시) · 지도 앱 안내에 두 번호 용도 구분 · 출처 목록에 Visit Busan 「미식도시 부산」 노포 목록(2026-12-30 확인) 추가 · `dateModified` 2026-12-30 · 사이트맵 lastmod 3 URL 2026-12-30.
- 검증(로컬): `sh scripts/build-static.sh` exit 0 · public-quality-audit 414p **0 findings** · seo-audit ERROR 0 · sitemap-hreflang WARN 3(기존) · image-credit --strict 0 errors · language-switch 0 · guide-directory pass · affiliate/Trip.com/place-map/enhance-images/social-meta check ok.

## 2026-12-29 18:00 KST — 피클: 신규 가이드 '백화양곱창'(자갈치, EN·JA·zh-TW) + 얇은 3개 언어 '서면 가이드' 3배 보강 PR [#1012](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1012) (CI 2/2 pass · 머지 승인 대기)

- 기준: `main` `d9b809d6`(#1011 머지·배포 후, 라이브 `version.txt` = `d9b809d6`, 사이트맵 **406 URL**). **main 머지·배포는 하지 않았다.** 열린 PR: 이번 회차 PR 1건 + Draft **#946·#948·#960·#996·#1008** 그대로. 좋은날 `main` = `7a559a56`(#228).
- **18:00 실측 (Go2Busan)**:
  - **GA4(`a414338597p561839877`) 오늘(12/29 18:0x 부분값)**: 이벤트 **280** · 총 사용자 **60** · 활성 58 · `page_view` 71 · `session_start` 63 · `first_visit` 56 · `user_engagement` 33 · `guide_scroll` 24 · **`affiliate_cta_view` 25** = klook 18(16명)·agoda 7(6명) · `in_page_nav_click` 3 · `scroll` 3 · `lang_suggest_click` 2 · **`affiliate_click` 0 · `reader_feedback_click` 0** (15:00: 이벤트 151·사용자 32·cta 15 → 오후에 2배 가까이 증가). 최근 7일(12/22~28)은 15:00과 동일: 이벤트 3,364·사용자 644·`affiliate_cta_view` 355·클릭 7. 28일(12/1~28) 이벤트 8,522·사용자 1,671·`affiliate_cta_view` 316(201명, klook 242·187명)·`outbound_click` 120(85명)·`click` 114(81명).
  - **Search Console(`sc-domain:go2busan.com`)**: 최신 7일(12/21~27) 클릭 **313** · 노출 **14,604** · CTR **2.1%** · 평균 **9.2위** — 15:00과 동일(12/28분 미반영).
  - **좋은날 운세 `/admin/` 실측(18:0x)**: **오늘** 방문자 7·페이지뷰 12·결제 0원(어제 10명). **최근 14일** 방문자 합 126(고유 113)·4,200원/1건. **최근 30일** 방문자 합 566(고유 538)·4,200원/1건. **누적** 1,542명·22,000원/12건. 30일 깔때기 **타로 무료 37 → 확인창 0(0%) · 신년 4 → 0 · 이름·작명 1 → 0**. AI 정상(응답 1.3초). 30일 해외 무료 번역 4성공·해외 유료 6성공·실패 0. 30일 채널: 바로 접속 509·구글 115·스레드(대만) 14·기타 9·광고 2. → `#resultBridge` 배포 후 유입이 아직 적어 효과 판단 보류.
  - **메일(go2busan.travel@gmail.com)**: `newer_than:1d` 2건 — GSC '28일 만에 클릭 800회' 09:52, Yuna 08:26(12/28 회신 완료). 15:00 이후 신규 없음.
  - **공식·기상(18:0x)**: 광안리 M 드론×레이저쇼 공지 최신 12/22(도시철도 연장)·12/17(카운트다운 특별공연) → 취소·지연 없음. 해운대블루라인파크 **정상운행**(해변열차 막차 19:00·스카이캡슐 18:00). 송도해상케이블카 **18:03 운영중**(오늘 09:00~20:00, 매표마감 운영마감 30분 전), 최신 공지 134(12/29 연간이용권·자유이용권). Apple Weather 부산 18:00 **2℃ 맑음** · **12/31 Drizzle 67%**(낮 0%·밤 45%, 8℃/2℃) · **1/1 Windy 27km/h·최저 -6℃**.
- **이번 회차 Go2Busan PR [#1012](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1012)** — 브랜치 `content/yanggopchang-seomyeon-20261229`, base main, 커밋 `f90a511f`. **CI 2/2 pass(Crawl local SEO hygiene · Rendered layout) · MERGEABLE.**
  - **① 신규 가이드 `guides/busan-yanggopchang/` (EN·JA·zh-TW)** — 「부산 양곱창: 자갈치 백화양곱창」. 본문 EN **3,159단어** · JA **8,385자** · zh-TW **6,266자**.
    - 공식값 2원 교차: **Visit Busan `uc_seq=2483`**(12/29 재확인) — 부산 중구 자갈치로23번길 6(남포동6가) · 051-245-0105 · 12:00~24:00(LO 23:30) · 첫째·셋째·다섯째 주 일요일 휴무 · 양곱창(250g) 45,000원 · 양모둠(300g, 양념·소금 각) 39,000원 · 볶음밥 12,000원 · "70년 넘는 역사, 1호점~12호점, 연탄불". **1호점 공식 홈페이지(baekhwayanggopchang.com, 12/29 열람)** — 1963년 창업·1호점, 남포동6가 32, 직통 051-257-3352, 같은 영업시간·휴무·가격, 볶음우동 사리 추가 가능(가격은 매장 문의), 소주·맥주 5,000원·음료 2,000원, 방송 출연(백종원의 삼대천왕·한우랩소디·전현무계획·한국의 밥상·한국기행·KNN 맛있다).
    - **맛·리뷰 보강(스미스님 16:40 지시)**: 「What visitors' reviews say about the taste」 절에서 Google(4.0, 약 1,700~1,800개, 2026-12)·Tripadvisor·食べログ·4travel·한국 블로그를 읽고 **부위별(염통·양·곱창·대창) 식감, 찰진 연탄 불향, 소금 vs 양념(제육볶음 베이스·맵기 약함), 볶음밥·우동사리, 300g 양과 ₩39,000 가격 논조, 단점(연기·냄새·좁은 좌석·노후·여름 더위·웨이팅·현금/계좌이체)** 을 “방문객 리뷰에서는 ~라는 평이 많다” 형식의 객관적 요약으로 정리. 서술어·문장 복사 0건, 1인칭 미방문 체험 서술 0건, 기자명 0건, “not a visit” 명시. FAQ 9문항(FAQPage JSON-LD).
    - 사진: **`Gopchang and yeomtong 1.jpg`**(donza, CC BY 4.0, 820×615, 2018) 신규 — Wikimedia Commons API 확인, `image-credits.json` verified 등록, “일반 요리 사진, 이 집 음식 아님” 캡션. og:image 동일.
    - CTA: Klook eSIM ×3(`cta-busan-yanggopchang-esim`, `getting-there` 앞) · Trip.com 숙소 ×3(`agoda-stay-busan-yanggopchang-guide`, `where-to-stay` 앞). `sitemap.xml` 406 → **409 URL** · `search-index.json` 388 → **391** · 가이드 목록 3개 언어 각 1줄.
  - **② 얇은 가이드 보강 — `seomyeon-neighborhood-guide` EN·JA·zh-TW** (3개 언어 모두 최하위권이던 396단어/715자/525자 → **EN 1,522단어 · JA 3,244자 · zh-TW 2,530자**).
    - 추가 절: ① **서면역에서 각 노선 직행 목적지 표**(차가르치 9역·남포 8역, 부산역 6역, 동래 3·온천장 4역, 부산대 5역, 전포 1역, 광안 10역, 센텀시티 12역, 해운대 15역, 김해공항 8역+경전철 3역) ② **서면역 출구·지하도상가 3개**(중앙몰=롯데백화점 부산본점 직결, 서면몰, 부전몰 — bisco.or.kr·나무위키)와 롯데백화점 부산본점(Visit Busan, 가야대로 772, 1577-0001) ③ **서면 음식과 맛**(돼지국밥: 흰/빨간 국물·새우젓·부추, 2026 리뷰 ₩9,000~10,000 / 밀면: 물·비빔, 굵은 면, 서면밀면 8번 출구 4분) ④ 저녁·카페·비 오는 날 ⑤ 실용 팁. FAQ 2 → 6문항(빌드가 FAQPage JSON-LD 자동 생성). Article `dateModified` 2026-12-29, sitemap lastmod 3 URL 추가.
  - **③ `Taejongdae_Park_Danubi.jpg` 저해상(480×854) 교체 후보 재확인 → 대체 사진 없음**: Commons `Taejongdae Park Danubi.jpg` 원본 자체가 480×854가 최대, `Category:Taejongdae` 57개·`Taejongdae` 검색·ko/en/ja 위키백과 문서 이미지에도 더 큰 다누비 열차 사진 없음(12/29 확인). **교체 후보: 없음(▶다음 후보로 공공누리 Visit Busan/한국관광공사 아카이브의 태종대 다누비 사진 라이선스 확인 또는 고해상 태종대 전경(예: `Busan Taejongdae 143.jpg` 3264×2448, Michiel1972, CC BY-SA 3.0)으로 바꾸되 열차 설명과 캡션 불일치 주의)** — 이번 PR에서는 손대지 않음.
  - **④ HANDOFF**: 이 섹션.
  - 검증(로컬, CI와 같은 명령): `sh scripts/build-static.sh` exit 0(affiliate-cta 205/205 · Trip.com 159 placements · search-index 391) · public-quality-audit **414p 0 findings** · seo-audit **ERROR 0 · WARN 16**(전부 기존, 신규 0) · sitemap-hreflang 409 URL·WARN 3(기존 `busan-december-winter-events`) · outbound-link-image WARN 3(기존 christmas-village) · homepage-food-image 0 · image-credit --strict **0 errors**(149 in use/157 registered) · analytics-navigation pass · language-switch 0(1,391) · guide-directory-hreflang pass · social-content 0.
- **AdSense**: ‘검토 요청’ 버튼 **미클릭**. 얇은 글 보강 계속(이번 회차 서면 3개 언어 3배).
- **리서치·백로그(워크스페이스)**: `research/threads-local-food-backlog.md`에 백화양곱창 **반영 완료(이번 PR)** 기록 · 다음 1순위 **옥생관·신흥반점(부평동 노포 중식)**.

### Claude 남은 일
1. **이번 PR 리뷰·머지 판단** — ① 신규 `busan-yanggopchang` 3개 언어(+eSIM 3·Trip.com 3·search-index 3·사이트맵 409) ② `seomyeon-neighborhood-guide` 3개 언어 보강(연결 표·지하도상가·돼지국밥/밀면·FAQ 6). 머지·배포 후 `/guides/busan-yanggopchang/`(ja·zh-tw) 200 · 사이트맵 409 · 서면 3개 언어 라이브 반영 확인.
2. **다음 회차 후보**: 옥생관·신흥반점(부평동 노포 중식) · 백탄·그린파치(`busan-yakitori` 보강) · 나머지 얇은 JA·zh-TW·EN 가이드(예: busan-jaecheopguk-history EN 348단어·JA 879자·zh-TW 695자, busan-suyuk-baekban-guide EN 353단어) 순차 보강 · `Taejongdae_Park_Danubi.jpg` 공공누리 아카이브 대체 후보 조사 · Visit Busan PNG 2~3MB 최적화 · 12/31 운휴·기상 재확인.
3. 12/30 양산선 개통식 14:00 · 부산박물관 겨울교육 접수 10:00. 12/31 양산선 정식 운행·죽성드림세트장 통제 17:00·시민의 종 타종 23:00·카운트다운 부산 22:00~00:20.

## 2026-12-29 15:00 KST — 피클: 이미지 정합성·중복 전수 감사(같은 사진 2회 노출 21쪽 정리) + 신규 가이드 '함흥보쌈사계절냉면' PR [#1011](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1011) (머지 승인 대기)

- 기준: `main` `1c145862`(#1009·#1010 머지 후, 라이브 `version.txt` = `1c145862`, 사이트맵 **403 URL**). **main 머지·배포는 하지 않았다.** 열린 PR: 비Draft **#1011** + Draft **#946·#948·#960·#996·#1008**. 좋은날 `main` = `7d29cd4`(#227) → 이번 회차 **PR [#228](https://github.com/xkrrudfbs45-afk/joeunnal/pull/228)** 오픈.
- **15:00 실측 (Go2Busan)**:
  - **GA4(`a414338597p561839877`) 오늘(12/29 15:0x 부분값)**: 이벤트 **151** · 총 사용자 **32** · 활성 30 · `page_view` 38 · `session_start` 32 · `first_visit` 28 · `guide_scroll` 16 · `user_engagement` 17 · **`affiliate_cta_view` 15** = klook 10(9명)·agoda 5(4명) · `lang_suggest_click` 2 · `scroll` 2 · `in_page_nav_click` 1 · **`affiliate_click` 0 · `reader_feedback_click` 0** (11:00: 이벤트 57·사용자 13·`affiliate_cta_view` 7 → 오후에 2배 이상 늘어남). 최근 7일(12/22~28)은 11:00과 동일: 이벤트 3,364 · 사용자 644 · `affiliate_cta_view` 355 · `affiliate_click` 7 · `reader_feedback_click` 0.
  - **Search Console(`sc-domain:go2busan.com`)**: 최신 7일(12/21~27) 클릭 **313** · 노출 **14,604** · CTR **2.1%** · 평균 **9.2위** — 11:00과 동일(12/28분 미반영). 28일(11/30~12/27) 809·36,029·2.2%·10.8.
  - **좋은날 운세 `/admin/` 실측(15:0x)**: **오늘** 방문자 5 · 페이지뷰 6 · 결제 0건/0원(어제 10명). **최근 14일** 방문자 합 124(고유 111) · 매출 4,200원/1건(12/17 `intl_en_sin27`). **최근 30일** 방문자 합 564(고유 536) · 매출 4,200원/1건. **누적** 방문자 1,540 · 매출 22,000원/12건. 30일 채널: 바로 접속 508·구글 113·스레드(대만) 14·기타 9·광고 1. 30일 진입: 일본 타로 113·메인 74·일본 첫 화면 72·고민 입구 60·대만 2027 58·일본 2027 57. **깔때기 30일: 타로 무료 37 → 확인창 0(0%) · 신년 무료 4 → 0 · 이름·작명 1 → 0.** AI 정상(응답 1.3초), 해외 무료 번역 4성공·유료 6성공·실패 0. → `/ja/tarot/`·`/tw/tarot/` `#resultBridge`(12/28 18:31 배포) 이후 방문이 아직 적어 효과는 판단 보류.
  - **메일(go2busan.travel@gmail.com)**: 11:00 이후 신규 없음(`newer_than:2d` 5건 그대로: GSC '28일 만에 클릭 800회' 09:52, Yuna 08:26(12/28 회신 완료), TableJourney 12/28 14:50, Seheon 12/28 10:05, Google 보안 알림 12/28 09:49).
  - **공식·기상(15:1x)**: 광안리 M 드론×레이저쇼 공지 최신 **12/22**(도시철도 연장)·12/17(카운트다운 특별공연) → 취소·지연 없음. 블루라인파크 최신 **94**(해맞이 특별열차) 그대로 → 운휴 없음. 송도해상케이블카 **15:19 현재 운영중**(오늘 09:00~20:00, 매표마감 운영마감 30분 전), 최신 공지 134(12/29 연간이용권·자유이용권 — #1009 반영), 133(1/1 해맞이 조기개장)·132(동계 영업시간) 변동 없음. Apple Weather 부산 15:00 **5℃ 맑음** · **12/31 drizzle 73%**(낮 63%·밤 50%, 7℃/2℃ — 오전 94% 비에서 조금 낮아짐) · **1/1 Windy 27km/h·최저 -6℃**. 기상청 특보 페이지는 JS 렌더라 curl로 확인하지 못 함(오전 09:20 리서치: 부산 육상 특보 없음).
- **이미지 정합성·품질 전수 감사 (2026-12-29 13:52 스미스님 "이미지하고도 잘 살펴봐 정합성, 좋은 이미지인가 등등")**:
  - **Go2Busan(408쪽, `<img>` 1,274개)**: 본문 이미지 `alt` 누락 **0**(빈 alt 248개는 로고·장식용), Wikimedia 파일 **123개 전부 실존**(Commons API), 홈 카드 이미지 **47/34/34 슬롯 전부 고유**(homepage-image-uniqueness-audit 0 errors), 홈 맛집 카드 10/10 고유.
  - **발견 — 같은 사진이 한 페이지에 2번**: **21쪽**. 원인 ① 빌드 `article-cover`(히어로)와 본문 figure가 같은 파일 ② 본문 figure 두 곳이 같은 파일(폭만 다름). 페이지별: EN 4(`gwangalli-drone-show-viewing-tips`·`where-to-stay-busan`(pin 카드)·`bts-in-busan`·`taejongdae-danubi-train-tips`) · JA 8(`busan-with-kids`·`bts-in-busan`·`local-food-by-neighborhood`·`three-days`·`taejongdae`·`where-to-stay-busan`·`where-to-stay-songjeong-gijang`·`haeundae-food-guide`) · zh-TW 9(`airport-to-haeundae`·`busan-with-kids`·`bts-in-busan`·`local-food-by-neighborhood`·`three-days`·`taejongdae`·`where-to-stay-busan`·`haeundae-food-guide`·`busan-eomuk-history`). → **이번 PR에서 21쪽 모두 중복 figure 제거**(히어로 cover는 유지, `article-photo-pair` 안에서 하나를 빼는 경우 wrapper를 풀어 단일 figure로). 빌드 `public/` 재스캔 결과 페이지 내 중복 **0**.
  - **기록만(미수정)**: ① `taejongdae-danubi-train-tips`·`ja/guides/taejongdae`·`zh-tw/guides/taejongdae`의 `Taejongdae Park Danubi.jpg`가 **480×854 저해상**(`max-width:480px`로 작게 표시 중) ② Visit Busan 아카이브 PNG 15장이 2~3MB(페이지 무게) ③ 세로 사진(예: 부산진역 8번 출구, 2736×3648)을 16:9 cover로 가운데 잘라 씀 — 대상·크레딧은 맞음.
  - **좋은날 운세 OG 감사**: `/ja/`·`/ja/tarot/` 등 **ja 10쪽**, `/tw/`·`/tw/tarot/` 등 **tw 6쪽**, `/en/`·`/en/tarot/` 등 **en 6쪽**이 **한국어 `og_main.png`**("월하가 인연을 읽어 드려요")을 공유 카드로 사용 · `/ja/2027/*` **26쪽**·`/tw/2027/*` **30쪽**이 **영어 `og_2027_intl.png`** · `/tw/korean-name/`이 영어 `og_kname_en.png` · `/ja/korean-name/` `og_kname_ja.png`에 **「あなたの韓国名」** 문구(2026-12-27 P0 'あなた' 금지 위반). → **PR #228**에서 현지화 이미지 6종 신설 + `og_kname_ja.png` 교체(총 80쪽 `og:image` 교체). 타罗 카드·히어로 비주얼 자체의 화질·일관성은 양호.
- **이번 회차 Go2Busan PR [#1011](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1011)** — 브랜치 `content/image-audit-fixes-and-bossam-naengmyeon-20261229`, base main.
  - **① 페이지 내 중복 사진 21쪽 정리**(위 목록). 중복된 figure와 캡션만 제거(남은 사진·캡션·크레딧 유지), `article-photo-pair`에서 하나를 뺀 9쪽은 wrapper를 풀어 단일 figure로.
  - **② 신규 가이드 `guides/busan-bossam-naengmyeon/` (EN·JA·zh-TW)** — 「부산 보쌈·냉면: 영도 함흥보쌈사계절냉면」.
    - Visit Busan 공식 음식 페이지(`uc_seq=1136`, 2026-12-29 직접 열람): 부산 영도구 남항로 42 · 051-416-2342 · 홈페이지 hanheung.mqpon.co.kr · 월–일 10:50–20:00(브레이크 15:20–16:00, LO 19:30) · **수요일 휴무** · 메뉴 **모둠보쌈(소/중/대)·함흥냉면·평양냉면** · "냉면전문점으로 시작해 50여년 운영한 보쌈전문점, 싱싱한 고기와 부드러운 맛, 냉면도 인기, 어떤 메뉴든 만족스러운 양". **가격은 공식 페이지에 없어 인용하지 않음**(변동 안내), 기자명·기사 문장 0건, "not a visit" 명시.
    - 교통: Google Maps 경로(2026-12-29) — 남포역 **82번 버스** 영도대교(남포역) 승차 → 남항시장 4정거장(약 5분) + 도보 2분 / 부산역 82번 9정거장(약 12분) + 도보 2분 / 도보 남포역→영도대교 약 25분(1.5km, Kakao Map) · 운임 ₩1,550 표시 · **1/1 현금 없는 버스** 안내 연결.
    - 부산·영도 맥락: 보쌈 설명·돼지고기 경고(비건 가이드 링크)·함흥냉면/평양냉면 차이(일반 설명, 이 집 방식은 공식 페이지에 없다고 명시)·영도 day 코스·숙소·FAQ 7문항(FAQPage JSON-LD).
    - 사진: 신규 등록 **`Korean.food-Bossam-02.jpg`**(ayustety, CC BY-SA 2.0, 2272×1704, 2005 촬영 — Commons API로 확인해 `image-credits.json` verified 추가) + 기존 `Mul-naengmyeon_1.jpg`(chomjong, CC BY 2.0). 두 장 모두 "일반 요리 사진, 이 집 음식 아님" 캡션.
    - 연결: Klook eSIM CTA ×3(`cta-busan-bossam-naengmyeon-esim`) · Trip.com 숙소 CTA ×3(`agoda-stay-busan-bossam-naengmyeon-guide`) · `sitemap.xml` 403 → **406 URL**(새 3 URL) · `search-index.json` **388**(385→388) · 가이드 목록 3개 언어 각 1줄.
    - 검증(로컬, CI와 같은 명령): build exit 0(affiliate-cta 202/202 · Trip.com 156 · search-index 388) · public-quality-audit **411p 0 findings** · seo-audit **WARN 16(기존 그대로, 신규 0) · ERROR 0** · sitemap-hreflang WARN 3(기존) · image-credit --strict **0 errors** · language-switch 0 · guide-directory pass · enhance-images/social-meta check ok · social-content-audit 0.
  - **③ HANDOFF**: 이 섹션.
- **이번 회차 좋은날 운세 PR [#228](https://github.com/xkrrudfbs45-afk/joeunnal/pull/228)** — 브랜치 `growth/locale-og-images-20261229`, base main. **`npm test` 208 pass · `lint:sns` pass.**
  - 신설: `og_main_ja.png`(ja 홈·타로·약관 10쪽) · `og_main_tw.png`(tw 6쪽) · `og_main_en.png`(en 6쪽) · `og_2027_ja.png`(ja/2027/* 26쪽) · `og_2027_tw.png`(tw/2027/* 30쪽) · `og_kname_tw.png`(tw/korean-name) — 기존 디자인(크림/네이비 카드, 캐릭터 아트) 그대로 문구만 현지화.
  - 교체: `og_kname_ja.png` 「あなたの韓国名」→「生年月日で作る 韓国の名前」(`?v=2`).
  - `og:image` 80쪽 교체, 가격·결제·`api/`·`vercel.json`·`sitemap.xml`·CSS 무수정. `/es/2027/`·`/pt/2027/`(각 1쪽)은 아직 영어 `og_2027_intl.png` — 다음 회차 후보.
- **AdSense**: ‘검토 요청’ 버튼 미클릭 유지(스미스님 "좀 더 늘리고 하자"). 얇은 글 보강(JA 13·zh-TW 25·EN 400단어 미만 7)은 이번 회차엔 신규 가이드·이미지 감사로 대체 — 다음 회차 계속.
- **리서치·백로그(워크스페이스)**: `research/threads-local-food-backlog.md`에 함흥보쌈사계절냉면 **반영 완료(PR #1011)** 기록. 백화양곱창(자갈치)은 1차 검증값 그대로 **미반영 — 다음 회차 1순위**(새 가이드 또는 `jagalchi-market-no-surprise-bill` 보강).

### Claude 남은 일
1. **이번 PR #1011 리뷰·머지 판단** — ① 중복 사진 21쪽 정리 ② 신규 `busan-bossam-naengmyeon` 3개 언어(+Klook eSIM 3·Trip.com 3·search-index 3·가이드 목록 3). 머지·배포 후 `/guides/busan-bossam-naengmyeon/`(ja·zh-tw) 200 · 사이트맵 URL 수 확인.
2. **좋은날 PR #228 리뷰·머지 판단** — 현지화 OG 6종 신설 + ja 이름 카드 'あなた' 제거(80쪽 `og:image` 교체). 머지·배포 후 `/img/og_main_ja.png`·`og_2027_tw.png` 200 및 `/ja/`·`/tw/2027/weiya/` 메타 확인.
3. **다음 회차 이미지 후속(이번엔 기록만)**: `Taejongdae_Park_Danubi.jpg` 480×854 저해상 교체 후보 찾기 · Visit Busan 아카이브 PNG 2~3MB 최적화 방안 · 세로 사진 cover 크롭 점검.
4. 다음 회차 후보(큐): **백화양곱창**(자갈치, 검증 완료) 신규/보강 · 얇은 JA·zh-TW·EN 가이드 보강 계속 · Klook 미쉐린 셀렉티드 식사 바우처 5종 · 베이커리1997(~2/28) · WANT 2027(~1/12) · 사상아트갤러리(~1/10) · 1/6 e-Arrival Card 점검 종료 후 재확인 · 12/31 운휴·기상 재확인.
5. 12/30 양산선 개통식 14:00 · 부산박물관 겨울교육 접수 10:00. 12/31 양산선 정식 운행·죽성드림세트장 통제 17:00·시민의 종 타종 23:00·카운트다운 부산 22:00~00:20.

## 2026-12-29 11:00 KST — 피클: 1/1 시행 공식 정정 4건 PR [#1009](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1009) + 광안리 드론쇼 12월 일정 최신화·GSC 맞춤 ‘釜山腔’ 제목 PR [#1010](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1010) (둘 다 머지 승인 대기)

- 기준: `main` `d7ba246d`(라이브 `version.txt` = `d7ba246d`, 사이트맵 **403 URL**). **main 머지·배포는 하지 않았다.** 열린 PR: 비Draft **#1009·#1010** + Draft **#946·#948·#960·#996·#1008**. 좋은날 `main` = `d35c677e`(#226 머지 후, 사이트맵 120 URL, 오픈 PR 0건).
- **11:00 실측 (Go2Busan)**:
  - **GA4(`a414338597p561839877`) 최근 7일(12/22~28)**: 이벤트 **3,364** · 총 사용자 **644**(+57.5%) · 활성 644 · `page_view` 794 · `session_start` 702 · `first_visit` 640 · `guide_scroll` 322 · **`affiliate_cta_view` 355**(+143.2%) = klook 232(181명)·agoda 105(97)·tripcom 18(13) · `user_engagement` 317 · `scroll` 78 · **`affiliate_click` 7** = klook 6(6명)·tripcom 1(1) · **`reader_feedback_click` 0**. 국가: 일본 133·대만 120·한국 99·미국 95·싱가포르 41·중국 35·홍콩 29. 채널: organic 405·direct 182·organic social 62·AI Assistant 46. **오늘(12/29 11:0x 부분값)**: 이벤트 57 · 사용자 13 · 활성 11 · `page_view` 15 · `affiliate_cta_view` 7(klook 4(3명)·agoda 3(2)) · `affiliate_click` 0 · `reader_feedback_click` 0.
  - **Search Console(`sc-domain:go2busan.com`)**: 최신 7일(12/21~27) 클릭 **313** · 노출 **14,604** · CTR **2.1%** · 평균 **9.2위**(전 회 270·12,779·2.1%·9.5). 28일(11/30~12/27): 클릭 **809** · 노출 **36,029** · CTR **2.2%** · 평균 **10.8위**. 색인 생성 369·미색인 25(대체 표준 5·리디렉션 3·크롤링됨-미색인 12·발견됨-미색인 5, 최종 업데이트 12/25). **탐색경로(12/27 최신): 잘못됨 0 · 유효 295 · 경고 38건(‘id’ 입력란 URL 잘못됨 — #1002 12/28 배포분 재크롤 전)**.
  - **저CTR 상위 검색어(7일, 6~15위대)**: 廣安里無人機表演 313노출·3클릭·1%·6.1위 / 廣安里無人機表演時間 135·0·4.6 / 釜山無人機表演時間 70·0·5.6 / 田浦咖啡街 46·0·10.2 / busan tower 43·0·12.7 / busan cherry blossom 2027 34·0·6.3 / 松島ケーブルカー 28·0·10 / arte museum busan 26·0·12.5 / busan dialect 20·0·10.2 / **釜山腔 18·0·1.8** / 釜山港國際客運碼頭 20·0·8. 페이지: zh-tw gwangalli-drone-show 1,222노출·21클릭·1.7%·5.8위 / EN winter-lights 474·1.3%·6.7 / EN haeundae-food-guide 341·1.5%·9 / EN street-dialect 295·0.3%·7 / EN busan-tower 260·0.8%·8.8 / EN bts-in-busan 255·0.8%·5.4 / EN busan-x-the-sky 223·0.4%·8.9 / EN cherry-blossoms 218·0.9%·7.2 / EN arte-museum 217·0.5%·8.4.
  - **좋은날 운세 `/admin/` 실측(11:0x, 30일)**: 오늘 방문자 1·페이지뷰 1·결제 0 · 어제 10명. 최근 14일 120(고유 109)·매출 4,200원/1건. 최근 30일 560(고유 534)·매출 4,200원/1건. 누적 방문자 1,538·매출 22,000원/12건. 30일 채널: 바로 접속 506·구글 111·스레드(대만) 14·기타 9·광고 1. 30일 진입: 일본 타로 111·메인 74·일본 첫 화면 71·고민 입구(/go) 59·대만 2027 58·일본 2027 57. **깔때기 30일: 타로 무료 35 → 확인창 0(0%) · 신년 무료 4 → 0 · 이름·작명 1 → 0.** AI 정상(응답 2.6초) · 해외 무료 번역 4성공·해외 유료 6성공·실패 0. → 12/28 18:31 배포한 `/ja/tarot/`·`/tw/tarot/` `#resultBridge` 이후 유입이 아직 적어(오늘 1명) 변화 판단 불가.
  - **메일(go2busan.travel@gmail.com)**: 2일 내 5건. 12/29 09:52 Search Console ‘축하드립니다. 28일 만에 클릭수 800회 달성’(신규). 12/29 08:26 대만 크리에이터 QQ(Yuna) 숙소 협업 문의 — 12/28 15:26 PST에 정중히 거절 회신 완료. 그 외 신규 없음.
  - **공식 확인(11:05~11:15)**: ① 송도해상케이블카 공지 217(12/29 등록) “2027-01-01부터 연간이용권 신규가입 중단·자유이용권 폐지”(요금 페이지엔 자유이용권 35,000/30,000원 표기 유지) ② 부산항만공사 연안여객터미널 운항정보 “부산↔제주 연안여객선 임시 중단(재개일 미정)” ③ K-ETA 공식 공지(2026-11-23): 면제 2027-12-31까지 연장(2027.1.1~12.31, 대상국 동일) ④ 사하구 고시 제2026-71호 원문: 2026 계도기간 종료·2027-01-01 시행, 단체지도 2,000원(2027-01-01 3,000원 변경 예정).
- **이번 회차 Go2Busan PR [#1009](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1009)** — 브랜치 `fix/jan1-official-updates-20261229`.
  - ① `guides/songdo-marine-cable-car/` EN·JA·zh-TW: 자유이용권·연간이용권 변동(공지 217) 반영, 공지 링크·출처 추가, dateModified 2026-12-29, 확인일 갱신.
  - ② `guides/busan-ferry-terminal-arrival/` EN·JA·zh-TW: 부산–제주 여객선 운항 중단(재개일 미정) 명시 + BPA 출처 링크.
  - ③ `zh-tw/guides/taiwan-travelers-busan/`: K-ETA 면제 2027-12-31 연장(법무부 11-23) 4곳·공식링크·출처 갱신.
  - ④ `guides/gamcheon-culture-village-guide/` EN·JA·zh-TW: 1/1 정식 시행 문구·제목 갱신 · `guides/gamcheon-culture-village-visiting-rules/` EN·JA·zh-TW: “공지에 지도 가격 없음” 오류 정정(2,000→3,000원 예정).
  - `sitemap.xml` lastmod 2026-12-29(13 URL; lastmod 없던 4 URL은 추가).
  - 검증(로컬, CI 명령): build exit 0 · public-quality-audit 408p 0 findings · seo-audit strict 0 · sitemap-hreflang·outbound·image-credit·analytics-navigation·language-switch·guide-directory·social·affiliate check 통과.
- **이번 회차 Go2Busan PR [#1010](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1010)** — 브랜치 `content/gwangalli-drone-show-dec29-refresh-20261229`.
  - `guides/gwangalli-drone-show-viewing-tips/` EN·JA·zh-TW: ‘12/26까지 남은 일정’ 문구 최신화(12/29 기준 12월 토요일 전부 종료·12/31 카운트다운만·2027년 1월 프로그램 미공지), 표의 지난 날짜 종료 표시.
  - `zh-tw/guides/busan-street-dialect-guide/`: GSC ‘釜山腔’(18노출·1.8위·0클릭) 대응 — 제목·메타·og/twitter·headline·H1·도입 문장에 釜山腔 추가.
  - 이 HANDOFF 섹션.
- **AdSense**: ‘검토 요청’ 버튼 계속 미클릭(스미스님 “좀 더 늘리고 하자”). 얇은 글 보강(JA 13·zh-TW 25·EN 400단어 미만 7) 다음 회차에도 이어감.
- **리서치/백로그(워크스페이스)**: `research/threads-local-food-backlog.md` 1순위 2곳 Visit Busan 공식 페이지 1차 검증(11:2x) — 백화양곱창(중구 자갈치로23번길 6, 051-245-0105, 12:00~24:00(LO 23:30), 첫·셋째·다섯째 주 일요일 휴무, 양곱창 250g 45,000·양모둠 300g 39,000·볶음밥 12,000) · 함흥보쌈사계절냉면(영도구 남항로 42, 051-416-2342, 월-일 10:50-20:00(브레이크 15:20-16:00, LO 19:30), 수요일 휴무, 모둠보쌈·함흥냉면·평양냉면).

### Claude 남은 일
1. **PR #1009 리뷰·머지 판단** — 1/1 시행 공식 정정 4건(13 URL). 머지·배포 후 송도·페리·타이완·감천 4개 페이지 라이브 반영 확인.
2. **PR #1010 리뷰·머지 판단** — 광안리 드론쇼 12월 일정 최신화 + 釜山腔 제목/메타(소규모).
3. **GSC 탐색경로 경고 38건** — #1002(12/28 배포) 재크롤 후 재확인. 색인 미생성 25 추이도 확인.
4. **AdSense ‘검토 요청’** — 얇은 글 보강이 더 채워진 뒤 스미스님 승인으로 1회만.
5. 다음 회차 후보(큐): 백화양곱창·함흥보쌈사계절냉면(검증 완료) 신규 가이드/기존 가이드 보강 · Klook 미쉐린 셀렉티드 식사 바우처 5종 · 베이커리1997(~2/28) · WANT 2027(~1/12) · 사상아트갤러리(~1/10) · 1/1 휴점·운휴 · 1/6 e-Arrival Card 점검 종료 후 재확인 · GSC 저CTR 페이지 제목·메타 순차 개선.
6. 12/30 양산선 개통식 14:00 · 부산박물관 겨울교육 접수 10:00. 12/31 양산선 정식 운행·죽성드림세트장 통제 17:00·시민의 종 타종 23:00·카운트다운 부산 22:00~00:20.

## 2026-12-28 18:00 KST — 피클: AdSense ‘가치가 별로 없는 콘텐츠’ 재심사 준비 — 편집 정책 페이지 신설(EN·JA·zh-TW) + 얇은 현금·결제 가이드 2쪽 보강 PR [#1007](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1007) (머지 승인 대기)

- 기준: `main` `94102d96`(#1005 SNS 104분·48회 문구 + #1006 `busan-budget-eats` 머지 후, 라이브 `version.txt` = `94102d96`, 사이트맵 **400 URL**). 브랜치 `seo/adsense-readiness-20261228`, 커밋 `b6480b20`. **main 머지·배포는 하지 않았다.** 열린 PR: 비Draft **#1007**(승인 대기) + Draft **#946·#948·#960·#996**. 좋은날 `main` = `49603938`(#225 머지 후, 사이트맵 120 URL, 오픈 PR 0건) → 이번 회차 **PR [#226](https://github.com/xkrrudfbs45-afk/joeunnal/pull/226)** 생성.
- **18:00 실측 (Go2Busan)**:
  - **GA4(`a414338597p561839877`) 오늘(12/28 18:12 부분값)**: 이벤트 **278** · 총 사용자 **57** · `page_view` 67 · `session_start` 58 · `first_visit` 53 · `user_engagement` 33 · `guide_scroll` 32(19명) · **`affiliate_cta_view` 26** = klook 16(14명)·agoda 9(9)·tripcom 1(1) · `scroll` 4 · `in_page_nav_click` 2 · `click` 1 · `lang_suggest_click` 1 · `outbound_click` 1 · **`affiliate_click` 0 · `reader_feedback_click` 0** (15:15 219·43·affiliate_cta_view 21에서 증가). 최근 7일(12/21~27) 홈 요약은 11·15시와 동일: 이벤트 약 3천(+41.2%) · 총 사용자 587(+34.3%) · 활성 586(+34.1%) · `affiliate_cta_view` 306(+111%) · 주요 이벤트 6(이전 2).
  - **Search Console(`sc-domain:go2busan.com`, 최신 7일 12/20~12/26)**: 클릭 **270** · 노출 **12,779** · CTR **2.1%** · 평균 게재순위 **9.5** — 15:00과 동일(12/27 미반영).
  - **좋은날 운세 `/admin/` 실측(18:12, 브라우저 로그인 세션 사용)**: **오늘** 방문자 10 · 페이지뷰 12 · 결제 0건/0원(어제 3명). **최근 14일** 방문자 합 123(고유 111) · 매출 4,200원/1건(12/17 `intl_en_sin27`·구글). **최근 30일** 방문자 합 559(고유 533) · 매출 4,200원/1건. **누적** 방문자 1,537 · 매출 22,000원/12건. 30일 채널: 바로 접속 505·구글 111·스레드(대만) 14·기타 9·광고 1. 30일 진입: 일본 타로 **111**·메인 74·일본 첫 화면 71·고민 입구(/go) 59·대만 2027 58. **깔때기 30일: 타로 무료 35 → 확인창 0(0%) · 신년 무료 4 → 0 · 이름·작명 1 → 0.** AI 정상: 해외 무료 번역 5성공·해외 유료 번역 6성공·실패 0.
  - **부산교통공사 12/31 특별수송대책 — 첨부 시각표 원문 열람 성공(18:10)**: 공지 「연말연시 행사 관련 열차증편 및 영업연장 알림」(`board_no=2612IPYFOX`)에서 첨부 엑셀 「2026 연말연시 열차시각표(홈페이지용).xlsx」를 직접 내려받아 확인. 시트 6개: `1호선_12.31.(평)_증10회` · `2호선_12.31.(평)_증18회` · `3호선_12.31.(평)_증12회` · `4호선_12.31.(평)_증8회` · `2호선_1.1.(휴)_증12회` · `3호선_1.1.(휴)_증10회` → **48회(10/18/12/8)·22회(12/10)** / 공지 본문 표: “전호선 최대 104분 연장·1/1 영업연장 없음”. **막차 실측(시트 계산)**: 1호선 **남포 다대포행 01:43:45(≈01:43)·노포행 01:13:30(≈01:13)** / 2호선 **광안 장산행 01:47:30(≈01:47)·양산중앙행 01:10:00(≈01:10)** — 보도자료 값과 일치. 보도자료 「연말연시 대규모 인파 대비 특별수송대책」(`board_no=2612718IJV`)도 전문 확인.
  - **운휴·기상(18:05~18:12)**: 광안리 M 드론×레이저쇼 공지 최신 **12/22**(도시철도 연장 안내)·12/17(카운트다운 특별공연) → 취소·지연 없음. 해운대블루라인파크 **오늘 정상 운행중**(해변열차 마지막 19:00·스카이캡슐 18:00), 공지 최신 12/14(해맞이 특별열차) → 운휴 없음. 송도해상케이블카 오늘 09:00~20:00(매표마감 19:30), 최신 133(12/20) → 운휴 없음. 기상청 특보현황(18:10): **부산 특보 없음**(강풍 울릉도·독도, 풍랑 동해 4해구, 한파 강원 8지역, 건조 강원 동해안·경북 5지역). Apple Weather 부산 18:05 3℃ 대체로 맑음 · **12/31 비 96%**(주간 94%·밤 drizzle 78%, 7℃/2℃) — 15시(주간 94%)와 사실상 동일 · 1/1 drizzle 40%·주간 바람 27km/h·최저 -6℃.
  - **메일(go2busan.travel@gmail.com)**: 15:00 이후 신규 메일 없음(`newer_than:1d` 3건: TableJourney 14:50 최신·Seheon Jung 10:05 미답장·Google 보안 알림 09:49).
  - **리서치 파일 정정**: `research/daily-candidates.md`의 “부산역에서 1호선 한 정거장” → **2정거장(1.6km, 부산역 113→초량 114→부산진 115)** 으로 두 곳 모두 수정 완료(워크스페이스 파일, 저장소 아님).
- **이번 회차 Go2Busan PR [#1007](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1007)** — 브랜치 `seo/adsense-readiness-20261228`, base main.
  - **① 편집 정책 페이지 신설(EN·JA·zh-TW)**: `/editorial-policy.html` “Editorial Policy: How We Research and Verify” · `/ja/editorial-policy.html` 「編集方針と情報の確認方法」 · `/zh-tw/editorial-policy.html` 「編輯方針與資訊查核方式」. 내용: 공식 1차 출처 우선(부산시·부산교통공사·Visit Busan·한국관광공사·운영사·주최자, 확인한 페이지 링크, 공식 자료에 없으면 생략·추정 금지) / 미방문 체험 묘사 금지(“방문·시식했다”고 쓰지 않음, 확인일 기록·방문 전 재확인) / 업데이트·확인일의 의미(공식 정보 변경 시 3개 언어 함께 수정) / 정정·피드백 창구 `mailto:go2busan.travel@gmail.com` / 제휴 고지·편집 독립성(`disclosure.html` 링크) / **AI 활용 투명성**(초안·번역·형식·구조·맞춤법 점검에 사용, 변동 정보는 공개 전 공식 1차 출처와 대조, AI가 방문·후기·인용을 만들지 않고 추천을 정하지 않음, 편집자가 최종 책임) / 이미지 라이선스·크레딧(KOGL·PD·Wikimedia CC BY/CC BY-SA, 삽화는 삽화로 표기). JSON-LD WebPage·hreflang en/ja/zh-TW/x-default·canonical.
  - `about.html` 3개 언어의 ‘Our editorial approach / 情報の扱いについて / 資訊與更新’ 문단에 편집 정책 링크 추가. `scripts/enhance-nav-footer.mjs` LOCALES footer에 EN `Editorial policy` / JA `編集方針` / zh-TW `編輯方針` 추가(zh-CN은 페이지가 없어 미추가). `scripts/build-static.sh` 루트 파일 복사 목록에 `editorial-policy.html` 추가(첫 빌드에서 루트 EN 페이지만 산출물 `public/`에서 누락된 것을 발견·수정). `sitemap.xml` **400 → 403 URL**(lastmod 2026-12-28).
  - **② 얇은 JA·zh-TW 가이드 보강(2쪽)**: `ja/guides/busan-cash-card-payment-guide/` **1,798자 → 2,956자** · `zh-tw/guides/busan-cash-card-payment-guide/` **1,462자 → 2,298자**(main 텍스트 기준). 추가 내용: **2027년 1월 1일(금) 부산 준공영 시내버스 ‘현금 없는 버스’ 전면 시행**(146개 노선·2,511대, 2000번 제외, 2026년 10~12월 35개 노선·542대(1001·1003 포함) 시범 → 확대, T-money/Cashbee·충전식 카드형 Visit Busan Pass·ZeroPay QR(간편결제 앱 45개), 카드 없으면 선탑승 후 ‘요금납부 안내서’ 후납(한국 계좌 없는 여행자는 계좌이체 의존 주의), 65세 이상 교통카드) — 출처: 연합뉴스 `AKR20261222019300051`(12/22 부산시 발표)·서구청 공지(12/21), `transit-card` 가이드 내부 링크. **FAQ 4문항**(`section.guide-faq` details → 빌드 시 `FAQPage` JSON-LD 자동 생성) + 카드 가능 여부·교통카드 없는 버스·ATM 통화 선택·현금 준비량. 퀵 체크리스트·사이드 체크리스트에 1/1 교통카드 항목 추가. Article JSON-LD `dateModified` 2026-12-28, `sitemap.xml` JA·zh-TW URL lastmod 2026-11-19 → 2026-12-28(EN 가이드는 무수정).
  - **③ HANDOFF.md**: 이 섹션(2026-12-28 18:00).
  - 검증(로컬, CI와 같은 명령): `sh scripts/build-static.sh` exit 0 · `public-quality-audit` **408p 0 findings** · `seo-audit` **ERROR 0 · WARN 16**(전부 기존, 신규 0) · `sitemap-hreflang` 403 URL·WARN 3(기존 `busan-december-winter-events` 3개 언어) · `outbound-link-image` WARN 3(기존) · `homepage-food-image` 0 · `image-credit --strict` 0 errors(147 in use/155 registered) · `analytics-navigation` pass · `language-switch` 0(1,355) · `guide-directory-hreflang` pass · `social-content` 0 + self-test 9/9 · `build-social-calendar --check` ok · CTA 주입 checks ok(199/6/153/24) · `enhance-images --check` ok · `enhance-social-meta --check` 0 gaps · `test-first-trip-checklist` pass.
- **이번 회차 좋은날 운세 PR [#226](https://github.com/xkrrudfbs45-afk/joeunnal/pull/226)** — `/tw/tarot/` `#resultBridge` 이식(아래 좋은날 절 참조).
- **AdSense**: 18시 재확인은 생략(15:06 확인값 그대로 — `go2busan.com` ‘주의 필요/가치가 별로 없는 콘텐츠’, Ads.txt 승인됨, ‘검토 요청’ 버튼 활성·미클릭). **‘검토 요청’은 편집 정책·얇은 글 보강이 머지·배포되고 반영된 뒤 스미스님 승인으로 1회만.**

### Claude 남은 일
1. **이번 PR #1007 리뷰·머지 판단** — 편집 정책 페이지 3개 언어 + 푸터·about 링크 + 현금·결제 가이드 JA/zh-TW 보강. 머지·배포 후 `/editorial-policy.html`(ja·zh-tw) 200 · 사이트맵 **403** · 전 페이지 푸터 `Editorial policy` 노출 확인.
2. **AdSense ‘검토 요청’ 타이밍** — 편집 정책·얇은 글 보강이 라이브로 반영된 뒤에 누르는 것을 제안(버튼은 스미스님 승인 후 1회만).
3. 좋은날 **#226** 머지 판단 — `/tw/tarot/` 무료 3장 결과 직후 유료 리딩 브리지(일본 #225 패턴 이식).
4. 다음 회차 후보(큐): **Klook 미쉐린 셀렉티드 식사 바우처 5종** · **베이커리1997**(현대 공식, ~2/28) · **WANT 2027**(다봄 공식·무료, ~1/12) · **사상아트갤러리**(~1/10) 전시 가이드 · 나머지 얇은 JA(13)·zh-TW(25)·EN 400단어 미만(7) 가이드 순차 보강(회차당 1~2쪽) · 12/31 운휴·기상 재확인 · GSC 미색인 사유 점검 · 400단어 미만 글 CTA 밀도 정리.
5. 12/29: (특별한 일정 없음) 12/30 양산선 개통식 14:00 · 부산박물관 겨울교육 접수 10:00.

## 2026-12-28 15:00 KST — 피클: 12/31 지하철 공식안으로 예약 SNS 문구 수정 PR [#1005](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1005) + 부산역·부산진역 가성비 한 끼 가이드 신규 PR [#1006](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1006) + AdSense ‘가치가 별로 없는 콘텐츠’ 정밀 진단 (둘 다 머지 승인 대기)

- 기준: `main` `f644708c`(#1004 머지 후, 라이브 `version.txt` = `f644708c`, 사이트맵 **397 URL**). 브랜치 `content/nye-metro-sns-update-20261228`(#1005) · `content/busan-budget-eats-20261228`(#1006). **main 머지·배포는 하지 않았다.** 열린 PR: 비Draft **#1005·#1006** + Draft **#946·#948·#960·#996**. 좋은날 `main` = `f99f5bb`(#224 머지 후, 사이트맵 120 URL, 오픈 PR 0건) → 이번 회차 **PR [#225](https://github.com/xkrrudfbs45-afk/joeunnal/pull/225)** 생성.
- **15:00 실측 (Go2Busan)**:
  - **GA4(`a414338597p561839877`) 오늘(12/28 15:15 부분값)**: 이벤트 **219** · 총 사용자 **43** · `page_view` 52(43) · `session_start` 43 · `first_visit` 41 · `guide_scroll` 28(16) · `user_engagement` 27(24) · **`affiliate_cta_view` 21** = klook 13(11명)·agoda 7(7)·tripcom 1(1) · `in_page_nav_click` 2 · `scroll` 2 · `click` 1 · `lang_suggest_click` 1 · `outbound_click` 1 · **`affiliate_click` 0 · `reader_feedback_click` 0**. #1004 푸드투어 CTA는 별도 이벤트가 아니라 기존 `affiliate_cta_view`/`affiliate_click`(product=tour)로 전송돼 오늘 표에서 개별 구분 불가 — 오늘 `affiliate_cta_view` 21건 중 klook 13건(11명)이 그 일부. 최근 7일(12/21~27)은 11:00과 동일: 이벤트 약 3천(+41.2%) · 총 사용자 587(+34.3%) · `affiliate_cta_view` 306(+111%).
  - **Search Console(`sc-domain:go2busan.com`, 최신 7일 12/20~12/26)**: 클릭 **270** · 노출 **12,779** · CTR **2.1%** · 평균 게재순위 **9.5** — 11:00과 동일(12/27 미반영). 전체 기간(11/1~12/26) 941클릭·43,248노출·2.2%·11.6위.
  - **AdSense(`pub-6014933023248071`) 정책 센터 정밀 확인 (브라우저 직접 확인, 15:06~15:08 KST)**:
    - **정책 센터 화면: “현재 정책 위반 문제 없음 — 현재 사이트에 광고 게재를 중지하거나 제한하는 문제가 없습니다.”** (계정 단위 정책 위반 목록에는 없음.)
    - **사이트 목록·세부정보**: `go2busan.com` — 상태 **주의 필요**, 사유 **‘가치가 별로 없는 콘텐츠’**, Ads.txt **승인됨**, 최종 업데이트 **2026-12-28 06:27 KST**. 세부 화면 문구: “광고 게재가 준비되지 않은 사이트”, “정책 위반이 발견되었습니다. 사이트가 애드센스 프로그램 정책을 준수해야 합니다. 문제를 해결하고 나면 사이트 검토를 요청할 수 있습니다.” → **가치가 별로 없는 콘텐츠** 본문: “건전하고 신뢰할 수 있는 광고 생태계를 유지하기 위해 파트너는 명확한 품질 및 운영 표준을 충족해야 합니다. 광고를 게재하려면 사이트가 충분한 고유 가치를 제공하고, 웹에서 꾸준히 운영되며, 상업적 광고 파트너십을 지원하는 수준의 사용자 관심을 받고 있음을 보여야 합니다.” 체크리스트 3줄(신뢰할 수 있는 고품질 정보·도구·서비스 제공 / 지속적인 콘텐츠 큐레이션 및 구조적 유지관리 / 실제적인 사용자 관심 유도·유지), 참고 링크 3개(애드센스 콘텐츠 및 사용자 환경 · 빈약한 콘텐츠에 대한 Google의 스팸 정책 · Google 웹 검색의 스팸 정책), **‘문제를 수정했음을 확인합니다.’ 체크박스 + 파란 ‘검토 요청’ 버튼 활성 상태(미클릭 — 계정 상태가 바뀌는 요청이라 스미스님 승인 후)**. 스크린샷: `browser/adsense-go2busan-detail-20261228-2026-12-28-150635.png`, `browser/adsense-policy-center-20261228-2026-12-28-150706.png`.
    - `gooddayunse.com` — ‘주의 필요 / 가치가 별로 없는 콘텐츠 / Ads.txt 찾을 수 없음 / 2026-10-26 13:11 KST’ 그대로(세부 화면 문구·검토 요청 버튼 동일).
    - 해석(추정): 정책 센터는 계정 단위 위반만 표시하고, 사이트별 ‘주의 필요(가치가 별로 없는 콘텐츠)’는 사이트 심사 상태로 별도 표시된다. Ads.txt가 ‘승인됨’으로 바뀐 것은 12-22 광고 코드/ads.txt 반영이 인식된 것으로 보이며, 이제 **콘텐츠 가치 심사** 단계다. ‘검토 요청’은 보강 후 1회만 누르는 것이 안전.
  - **저장소 구조 점검(읽기 전용, ‘가치가 별로 없는 콘텐츠’ 원인 후보)**:
    - 규모: 사이트맵 **400 URL**, 가이드 **381쪽**(EN 133 · JA 113 · zh-TW 135) — 거의 모든 가이드가 3개 언어 동일 템플릿·번역 쌍둥이. 2026-11~12 두 달 사이 380쪽 이상이 만들어진 신규 사이트라 “꾸준히 운영·실제 사용자 관심” 기준에 취약할 수 있음.
    - 본문 길이(article-body 기준): EN 단어 수 중앙값 **1,413**, 하위 10% **536**; 400단어 미만 EN 가이드 7쪽(387~598단어: suyuk-baekban·jaecheopguk·geumjeongsanseong-makgolli·haedong-yonggungsa·geumjeongsanseong-village-food·catchtable·busan-local-culture 등). JA는 1,500자 미만 **13/113**, zh-TW는 1,500자 미만 **25/135** — CJK 쪽이 상대적으로 얇음.
    - 非 article-body 템플릿 4쪽(`busan-map` 도구, `ochoryang-historic-house`, `busan-december-winter-events`, `busan-fireworks-festival-fair-price-stays`) — 앞 2개는 도구/방문안내 성격으로 문제 아님 확인 필요.
    - 투명성: `about.html`(418단어·mailto 있음)·`disclosure.html`(240)·`privacy.html`(692)가 모든 가이드 푸터에 링크됨(양호). 다만 **저자·편집 정책(취재·검증 방법, AI 사용 여부) 페이지가 따로 없고** About에도 “어떻게 확인하는지”가 얕음. 모든 Article JSON-LD는 author=Organization.
    - 수익화 밀도: Klook CTA **199 placements** · Trip.com **153 placements** — 짧은 글에도 CTA가 붙어 광고 대비 본문 가치가 낮아 보일 수 있음. (AdSense 광고 스크립트는 전 페이지에 이미 삽입됨 — 자동 광고 상태 확인은 다음에.)
    - 고유성: 같은 지역 사진 재사용 다수(seo-audit INFO), 같은 FAQ/템플릿 문장 반복. 새 가이드는 1차 공식 출처·실측값·실패 사례를 더 넣을수록 유리.
  - **재심사 전 보강 우선순위 체크리스트(제안)**:
    1. **지금 ‘검토 요청’ 누르지 않기** — 아래 1~3을 먼저 하고 1회만 요청(스미스님 승인 필요).
    2. **얇은 페이지 보강**: JA 13·zh-TW 25쪽(1,500자 미만) + EN 7쪽(400단어 미만)에 공식 사실·FAQ 2~3개·지도/교통·요금을 채워 2,000자/700단어 이상으로. 1일 1~2쪽씩 PR.
    3. **편집 투명성 페이지 신설**: “How we make our guides(Editorial standards)” — 공식 1차 출처·확인일 표기·방문 안 한 곳은 방문한 척 안 함·제휴 고지·이미지 출처·업데이트 정책·AI 미사용(또는 사용 범위) 명시, About·푸터에서 링크. About에 운영 주체 소개 보강.
    4. **고유 가치 콘텐츠**: 날짜·요금·현장 상황처럼 다른 곳에 없는 로컬 정보(이번 주/당일 운휴·현금 없는 버스·행사)를 계속 늘리고, “공식 페이지 요약”만 있는 글은 원문에 없는 실용 팁(지하철 출구·환승·요일별 시간·유의사항)을 최소 1개 고유 섹션으로.
    5. **수익화 정리**: 400단어 미만 글은 CTA 1개 이하, 본문 중간 CTA는 긴 글에만. 자동 광고 배치가 첫 화면을 덮지 않는지 확인.
    6. **색인 상태 확인**: GSC ‘색인 생성 > 미색인 사유’(12/26엔 미생성 31) — 사이트맵 400 URL이 모두 색인·크롤 가능한지 다음 회차에 점검.
- **공식 공지·기상 (15:10~15:20 직접 확인)**:
  - **부산교통공사**: 12/28 공지사항 **「연말연시 행사 관련 열차증편 및 영업연장 알림」(2026.12.28)** 게시 확인 + 보도자료 **「연말연시 대규모 인파 대비 특별수송대책」(2026.12.28)** 게시(data.humetro.busan.kr 메인 ‘알찬 소식’에서 확인 — 11시 로딩 지연 해소). 내용은 11시 반영값과 동일(1~4호선 최대 104분 연장·48회 증편, 남포 다대포행 01:43·노포행 01:13, 광안 장산행 01:47·양산중앙행 01:10, 1/1 06:00부터 22회 증편, 5개역 안전인력 59명).
  - 광안리 M 드론×레이저쇼: 공지 최신 **12/22**(도시철도 연장 안내)·12/17(카운트다운 특별공연) → **취소·지연 없음**. 해운대블루라인파크: **오늘 정상 운행중**(해변열차·스카이캡슐), 공지 최신 12/14 해맞이 특별열차 → 운휴 없음. 송도해상케이블카: 오늘 09:00~20:00(매표마감 19:30), 공지 최신 **133**(12/20 해맞이 조기 개장) → 운휴 없음.
  - 기상청 특보현황(12/28 15:10): **부산 특보 없음** — 강풍 울릉도·독도, 풍랑 동해 4개 해구, 한파 강원(철원·화천 등), 건조 강원 동해안·경북(영덕·포항·울진). Apple Weather 부산 15:10 6℃ 흐림. **12/31 비 94%**(주간 92%·밤 drizzle 74%, 8℃/2℃), **1/1 drizzle 41%·주간 바람 26km/h·최저 -6℃** — 11시(비 95%)와 사실상 동일.
  - **12/28 새 메일(14:47 이후)**: TableJourney(Elliot Marsh) **14:50 회신** — 보류 통보에 “이해, 파트너 프로그램은 다시 언급 않겠다, 부산 관련 협업 아이디어 있으면 연락 달라”는 정중한 답장. 조치 불필요.
  - 연구 메모 정정: `research/daily-candidates.md`의 “부산역에서 1호선 한 정거장”은 오류 — 부산역(113)→초량(114)→부산진(115) **2정거장**(1.6km). 이번 가이드는 2정거장으로 썼고 리서치 파일도 18:00 회차에 고쳐 주세요.
- **이번 회차 Go2Busan PR [#1005](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1005)** — 브랜치 `content/nye-metro-sns-update-20261228`, base main. **CI 4/4 SUCCESS · MERGEABLE/CLEAN** (Validate Instagram schedule and publisher · Crawl local SEO hygiene · validate · Rendered layout).
  - Threads `d58-jp-1`(494자)·`d58-us-1`(484자, 500자 제한 유지)·**`d57-tw-1`(440자, 같은 옛 문구라 함께 수정)** — “수영구 발표 90분 연장·시각표 미발표” → “부산교통공사 12/28 발표: 1~4호선 최대 104분 연장·48본 증편, 남포多大浦 01:43·노포 01:13, 광안 장산 01:47·양산중앙 01:10, 1/1 06:00부터 22본”. `marketing/threads-december-2026-calendar.md` 동일하게 수정 + CHANGELOG 2026-12-28 항목. verification issues/note 갱신, status draft/needs_check 유지.
  - Instagram `ig-ny2027-1231-us/jp/tw` 캡션·Source 줄·checked_on(12/28)·verification note 갱신, `source-register.json` facts 갱신.
  - 검증: `node scripts/threads/build-schedule.mjs --check` → 348 posts OK · threads.test 31 pass · instagram.test 29 pass · social-content-audit 0 findings.
- **이번 회차 Go2Busan PR [#1006](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1006)** — 브랜치 `content/busan-budget-eats-20261228`, base main. **CI 2/2 SUCCESS · MERGEABLE/CLEAN** (Technical SEO audit — Crawl local SEO hygiene · Rendered layout).
  - 신규 `guides/busan-budget-eats/` (EN·JA·zh-TW): EN “Busan Budget Eats: Gogwan Hambak, a ₩6,900 Hambak Steak Near Busan Station” · JA 「釜山の節約グルメ：釜山駅近くのコグァンハムバク（고관함박）の土鍋ハンバーグステーキ」 · zh-TW 「釜山平價美食：釜山站附近的고관함박（Gogwan Hambak）陶鍋漢堡排」.
  - **고관함박(동구 수정동) Visit Busan 공식 페이지 직접 재확인(15:20)**: 동구 중앙대로349번길 14 · 051-911-8484 · 매일 11:00–21:00(브레이크 15:30–16:30, LO 20:30) · 1호선 부산진역 1번 출구 도보 1분 · **뚝배기 함박스텍 6,900원**(함박+크림스프+밥) · “모든 메뉴 9,000원 이하” · 고관정식·고관까스·파스타함박스텍·고추함박스텍 · 셀프바 반찬 자유 · **2024 택슐랭 선정** · 국내산 재료·1등급 돼지고기(공식 설명). 방문 전 확인 문구·공휴일 영업 미표기(전화 확인 안내)·3자 가격 미혼용·기자명/기사문장 0건·“not a visit” 명시. **돼지고기 경고**(비건 가이드로 안내) 포함.
  - 사진: 기존 verified Commons 2장 재사용(`Busan_Station_20200523_001.jpg` Mobius6 CC BY-SA 4.0 · `Busan-subway-115-Busanjin-station-8-entrance.jpg` LERK CC BY 3.0 — 8번 출구 사진이라 “레스토랑은 1번 출구, 이 사진은 8번 출구” 캡션 명시). 신규 등록 0.
  - Klook eSIM `cta-busan-budget-eats-esim` ×3 · Trip.com `agoda-stay-busan-budget-eats-guide` ×3 · `sitemap.xml` **397→400** · `assets/data/search-index.json` **382→385** · 가이드 목록 3개 언어 각 1줄 · 역링크 11파일: sujeong-market-pork-head-suyuk(3)·busan-station-local-walk(3)·busan-dwaeji-gukbap-history(3)·busan-travel-budget(EN·zh-TW).
  - 검증: build exit 0(affiliate-cta 199/199 · Trip.com 153 · reader-feedback 378쪽) · public-quality **405p 0 findings** · seo-audit **ERROR 0 · WARN 16**(전부 기존, 신규 0 — 첫 시도에서 JA/zh-TW 로컬 슬러그 5개 깨짐 발견·수정) · image-credit --strict 0 errors · language-switch 0 · guide-directory-hreflang pass · sitemap-hreflang 기존 WARN 3 그대로 · 기타 감사 통과.
- **이번 회차 좋은날 운세 PR [#225](https://github.com/xkrrudfbs45-afk/joeunnal/pull/225)** — 브랜치 `growth/ja-tarot-bridge-20261228`, base main. **CI test SUCCESS · Vercel SUCCESS · MERGEABLE/CLEAN.**
  - `public/ja/tarot/index.html`: 무료 3장 결과(`#flow`) **직후**·`#pay` 앞에 **`#resultBridge`(class `resultbridge`)** 신설 — 구체적 미리보기 4항목(過去・現在・未来の流れ / ご相談への答え / ウォルハからのひとこと / じっくり個別鑑定 ¥700의 書いた状況に合わせた鑑定·相手の気持ち·やってみること3つ・避けること2つ), 부드러운 기본 버튼 「この3枚のくわしい答えを読む →」(→ #pay 스무스 스크롤), 신뢰 한 줄 PayPal（カード可）・会員登録不要・1回払い · 表示されない場合は全額返金, 보조 줄 2027 K-Saju 무료(/ja/2027/#s27·¥480 리포트). 기존 단독 골드 버튼·신뢰줄은 이 블록으로 대체, `.resultbridge` CSS 위계(골드 테두리·체크 리스트·필 버튼·보조 텍스트).
  - FAQ 「2027年の運勢も見られますか？」 화면 + FAQPage JSON-LD 추가 · 신규 테스트 `tests/ja-tarot-bridge.test.js` 6개 → **`npm test` 198 pass**(기존 192+6) · `lint:sns` pass · `あなた`/`당신`/`您` 0건 · `api/`·가격(¥300/¥700/¥480 불변)·결제·`vercel.json`·`sitemap.xml` 무수정. 첫 실행에서 기존 `ja-ksaju-conversion` 테스트의 신뢰줄 문자열(` · ` 구분자)과 달라 1건 실패 → 기존 문구와 정확히 일치시켜 통과.
- **좋은날 운세 `/admin/` 실측(15:10, 브라우저 로그인 세션 사용)**: **오늘** 방문자 9 · 페이지뷰 11 · 결제 0/0원(어제 3명). **최근 14일** 방문자 합 122(고유 110) · 매출 4,200원/1건(12/17 `intl_en_sin27`·구글). **최근 30일** 방문자 합 558(고유 532) · 매출 4,200원/1건. **누적** 방문자 1,536 · 매출 22,000원/12건. 30일 채널: 바로 접속 504·구글 111·스레드(대만) 14·기타 9·광고 1. 30일 진입: 일본 타로 **111**·메인 74·일본 첫 화면 71·고민 입구 58·대만 2027 58·일본 2027 56. **깔때기 30일: 타로 무료 35 → 확인창 0(0%) · 신년 무료 4 → 0 · 이름·작명 1 → 0.** AI 정상(응답 1.3초), 30일 해외 무료 번역 5성공·유료 6성공·실패 0.

### Claude 남은 일
1. **이번 PR #1005·#1006 리뷰·머지 판단** — #1005(SNS 예약분: Threads d58-jp-1·d58-us-1·d57-tw-1 + Instagram ig-ny2027-1231 3개, 28일 발표 104분·48회·주요 막차·1/1 22회) / #1006(`busan-budget-eats` 3개 언어 신규 가이드, 고관함박). 머지·배포 후 `/guides/busan-budget-eats/`(ja·zh-tw) 200 · 사이트맵 **400** · search-index 385 확인.
2. **AdSense ‘가치가 별로 없는 콘텐츠’ 대응** — 정책 센터는 위반 0, 사이트 상태만 ‘주의 필요’, Ads.txt 승인됨(12/28 06:27), 검토 요청 버튼 활성. **검토 요청은 스미스님 승인 후 1회만.** 위 보강 체크리스트 2~5(얇은 페이지 45쪽 보강 → 편집 정책 페이지 → CTA 밀도 정리)를 먼저 하는 것을 제안.
3. 좋은날 **#225** 머지 판단 — `/ja/tarot/` 무료 3장 결과 직후 유료 전체 감정·2027 신년운세 브리지(확인창 0 병목 대응).
4. 다음 회차 후보: 얇은 JA/zh-TW 가이드 보강(1일 1~2쪽) · 베이커리1997(현대 공식 12/21~2/28)·WANT 2027(다봄 공식·무료·~1/12)·사상아트갤러리(~1/10) 행사 가이드 · 12/31 운휴·기상 재확인 · GSC 미색인 사유 점검 · `research/daily-candidates.md` 부산역→부산진역 2정거장 정정.
5. 12/29: (특별한 일정 없음) 12/30 양산선 개통식 14:00 · 부산박물관 겨울교육 접수 10:00.

## 2026-12-28 11:00 KST — 피클: 1/1 현금 없는 버스·12/31 지하철 연장 공식안·GSC 탐색경로 상대 URL 수정 PR [#1002](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1002) + 부산 비건·채식 가이드 신규 PR [#1003](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1003) (둘 다 머지 승인 대기)

- 기준: `main` `19c8fba0`(#1001 머지 후, 라이브 `version.txt` = `19c8fba0` 일치, 사이트맵 **394 URL**). 브랜치 `fix/cashless-bus-nye-breadcrumb-20261228`(#1002) · `content/vegan-guide-20261228`(#1003). **main 머지·배포는 하지 않았다.** 열린 PR: 이번 회차 비Draft **#1002·#1003** + Draft **#946·#948·#960·#996**. 좋은날 `main` = `5c005fc`(#223 12/28 09:42 머지 후, 사이트맵 119 URL) → 이번 회차 **PR [#224](https://github.com/xkrrudfbs45-afk/joeunnal/pull/224)** 생성.
- **11:00 실측 (Go2Busan)**:
  - **GA4(`a414338597p561839877`) 최근 7일(12/21~27)**: 이벤트 약 **3천(+41.2%)** · 총 사용자 **587(+34.3%)** · 활성 586 · 상위 이벤트 page_view 724 · session_start 637 · first_visit 581 · **affiliate_cta_view 306(+111%)** · guide_scroll 287 · user_engagement 274 · scroll 75. 채널: Organic Search 346 · Direct 179 · Organic Social 65 · **AI Assistant 41(+86%)** · Referral 4. 국가: Japan 115 · US 102 · Taiwan 99 · Korea 83 · China 38 · Singapore 36 · HK 24. 상위 페이지: Busan New Year 2027 27 · 釜山のイルミネーション 19 · 広安里ドローン 28 · 廣安里無人機 26 · Christmas Village 13.
  - **GA4 28일(11/30~12/27) 이벤트 21종**: 총 8,183 이벤트 · 1,597 사용자. **affiliate_cta_view 641(371명)** · **affiliate_click 11(11명)** · outbound_click 118(83) · in_page_nav_click 81(66) · lang_suggest_click 24(23) · map_click 14(12) · related_guide_click 13(13) · search 3 · form_start 2 · guide_navigation_click 2 · guide_save 1 · search_open 1 · search_result_click 1 · search_shortcut_click 1. **`reader_feedback_click` 이벤트는 28일 목록에 없음(0)** — #995(12/27 머지·배포) 이후 아직 클릭·수집 없음. 실시간 30분 3명(Malaysia 1·Korea 1·Taiwan 1).
  - **Search Console(`sc-domain:go2busan.com`, 최신 7일 12/20~12/26)**: 클릭 **270**(전일 창 243 대비 +27) · 노출 **12,779**(+1,656) · CTR **2.1%** · 평균 게재순위 **9.5**. 상위 검색어: 廣安里無人機表演 3/264 · 松島海上ケーブルカー 2/36 · busan countdown 2027 2/18 · busan new year countdown 2027 2/15 · busan christmas market 2/4 · 釜山 イルミネーション 2026 2/4. **KTX 관련 검색어는 상위 28개에 없음(클릭 0)** — 어제 체크포인트 변동 없음.
  - **AdSense(`pub-6014933023248071`) — 큰 변화**: `go2busan.com` 승인 상태가 **‘준비 중’ → ‘주의 필요’**, 상태 세부정보 **‘가치가 별로 없는 콘텐츠’**, Ads.txt 상태 **‘찾을 수 없음’ → ‘승인됨’**, 최종 업데이트 **2026-12-28 06:27 KST**. `gooddayunse.com`은 ‘주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음’(10/26) 그대로. → 광고 게재 전 정책 검토 단계로 보이며 ‘가치가 별로 없는 콘텐츠’ 사유 대응(콘텐츠 심화·고유 정보)이 필요.
  - **부산교통공사 연말연시 특별수송대책 — 12/28 10:03 발표(연합뉴스 `AKR20261228051500051`·아이뉴스24·헤럴드경제·서울신문)**: 12/31 1~4호선 **최대 104분 연장·48회 증편**(1호선 10·2호선 18·3호선 12·4호선 8) · **남포역 다대포해수욕장행 01:43**(기존 자정)·**노포행 01:13** · **광안역 장산행 01:47·양산중앙행 01:10** · **1/1 06:00부터 2호선 12회·3호선 10회(22회) 증편** · 남포·해운대·수영·광안·금련산 5개역 안전인력 59명. (노포행 기존 막차는 언론별로 23:45/23:05로 달라 새 시각만 기재.) humetro 공지 게시판은 11:00 로딩 지연으로 직접 열람 실패(09:16 리서치 기준 최신 2098·12/23).
  - **공식 공지(09:13~09:16 리서치 + 11:07 재확인)**: 광안리 M 드론×레이저쇼 최신 12/22(도시철도 연장 안내)·12/17 → 취소·지연 없음 · 송도해상케이블카 11:07 **운영중**(09:00~20:00·매표마감 19:30·일몰 17:19) · 해운대블루라인파크 공지 변동 없음(09:13) · 기상청 특보현황(09:19) **부산 해당 특보 없음**, 낮 최고 6~8℃, 31일 비 95%.
  - **오늘 메일(go2busan.travel@gmail.com, 10:00 이후)**: ① **TableJourney 답장(10:06)** — “우리 수수료의 50%” = 예시 $100 투어 → 파트너 수수료 8%($8) → 우리 몫 **$4**; 월 확정 수입 $500 초과 시 **60%**; 30일 쿠키, 파트너 지급 후 3일 뒤 payable·월 1회 정산; 최소 $10 PayPal/암호화폐($25 BTC·$50 계좌이체); 가입 무료·언제든 폐쇄. ② **Seheon Jung(10:05)** — Korea Starter Kit 2026 리뷰 PDF 6권(193p) 첨부, 30% 제휴(번들 $34 → 약 $10), 30일 쿠키, 별도 $9.99 Toolkit 2027. ③ Google 보안 알림(09:49)은 Pickle의 go2busan.travel@gmail.com 데이터 액세스 허용 안내(조치 불필요). ※ 답장·가입은 스미스님 승인 후.
  - **GSC 탐색경로 경고(12/25 메일 `1a2ac070cece1a7d`) 원인 확인**: “'id' 입력란의 URL이 잘못되었습니다 (경로: itemListElement.item)”. 최근 신설 가이드 14종×3개 언어(42파일)의 `BreadcrumbList` JSON-LD 1·2번 항목 `item`이 `"/"`·`"/guides/"` 같은 상대 경로였음(84개 항목) → #1002에서 절대 URL로 정규화 + `public-quality-audit.mjs`에 검사 추가.
  - **RANKIWIKI 기장 칠암 화장실 핀 팁**: 사이트에 기장 칠암 관련 가이드 0건(grep) + go2busan 우편함에서 해당 메일 미발견 → 반영 보류.
- **이번 회차 Go2Busan PR [#1002](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1002)** — 브랜치 `fix/cashless-bus-nye-breadcrumb-20261228`, base main. **CI 2/2 SUCCESS · MERGEABLE/CLEAN.**
  - `guides/busan-transit-card/`·`ja/guides/transit-card/`·`zh-tw/guides/transit-card/`: `#cashless-buses`를 **1/1 전면 시행** 기준으로 교체 — **146개 노선·2,511대(2000번 제외)**, 현금 요금함 철거, T-money/Cashbee·충전식 카드형 비짓부산패스·**ZeroPay QR(세계 45개 간편결제 앱)**, 카드 없는 승객 ‘요금납부 안내서’ 후 선탑승·계좌 입금 등, 65세 이상 어르신 교통카드. 출처: 연합뉴스 `AKR20261222019300051`(12/22)·서구청 공지 12/21. 시범 35개 노선 목록 제거. `dateModified` 2026-12-28.
  - `this-week-in-busan`(3개 언어): 1/1 절에 1/1 현금 없는 버스 한 줄+링크, `#home` 지하철 항목·‘1/1 이른 아침 증편 미발표’ 문단을 12/28 특별수송대책으로 교체, 확인일 12/28 갱신.
  - `busan-new-year-countdown-2027`(3개 언어): ‘Getting home’ 문단·`#getting-home` 콜아웃·`#metro-timetable` 제목/설명·‘Early transport’ 문단·FAQ(JSON-LD+화면)를 12/28 발표값으로 교체. 광안·금련산 상세 발차표(수영구 12/22 공지)는 유지.
  - `korea-grand-sale-2027`(3개 언어): 서면 이동형 팝업 위치에 “서면지하도상가 중앙몰 2번 출구 인근”(부산시 공지 12/24 표현) 병기.
  - `BreadcrumbList` 42파일 상대 → 절대 URL 수정 · `scripts/public-quality-audit.mjs`에 BreadcrumbList 항목 절대 URL 검사 · `sitemap.xml` 수정 6개 URL lastmod 2026-12-28.
  - 검증: `sh scripts/build-static.sh` exit 0 · public-quality 399p **0 findings** · seo-audit strict ERROR 0 · image-credit --strict 0 errors · 기타 감사 전부 통과.
- **이번 회차 Go2Busan PR [#1003](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1003)** — 브랜치 `content/vegan-guide-20261228`, base main. **CI 2/2 SUCCESS · MERGEABLE/CLEAN.**
  - 신규 `guides/busan-vegan-restaurants/` (EN·JA·zh-TW): EN “Busan Vegan Restaurants: Vegenarang in Gwangalli and ARP in Yeongdo” · JA 「釜山ヴィーガンガイド：広安里のベジナランと影島のARP」 · zh-TW 「釜山素食餐廳指南：廣安里的베지나랑與影島的ARP」.
  - **베지나랑(Visit Busan 한·영, 12/28 확인)**: 9F Noble Sky, 수영구 광안해변로370번길 9-32 · 0507-1416-5561 · 11:30–15:00/17:00–21:00(LO 14:20/19:40) · 명절 휴무 · 대표 메뉴 흑미콩까스·아보카도 롤 · 가격 미표기 · “외국인에게 인기” 공식 문구만 사용(기사 서술·기자 이름 0).
  - **ARP(MICHELIN Guide, 12/28 확인)**: 35 Taejong-ro 99beon-gil, Yeongdo-gu, Busan 49035 · +82 10-5588-1368 · 월~수 11:30–16:00/목 휴무/금~일 11:30–20:00 · Vegan·₩·solo dining·카드 · 100% 비건, 집에서 담근 라이스와인, 고사리 파스타, 코코넛오일 비건 치즈.
  - 사진: 기존 verified Commons 3장 재사용(Korean temple cuisine-Sanchon-01.jpg CC BY-SA 2.0 · Gwangalli Beach and Gwangan Bridge Busan.jpg CC BY-SA 4.0 · Huinnyeoul culture village 2019.jpg CC0) — 일반 요리/지역 사진, “두 식당 사진 아님” 캡션. 신규 등록 0.
  - Klook `cta-busan-vegan-esim` ×3 · Trip.com `agoda-stay-busan-vegan-restaurants-guide` ×3 · `sitemap.xml` **394→397** · `search-index.json` **379→382** · 가이드 목록 3개 언어 각 1줄 · 역링크: michelin-2027·gwangalli-neighborhood-guide·huinnyeoul-culture-village(각 3개 언어).
  - 검증: build exit 0 · public-quality **402p 0 findings** · seo-audit strict ERROR 0 · image-credit --strict 0 errors(147 in use/155 registered) · inject-affiliate-cta **173** · agoda **150** · play·기타 감사 통과.
- **이번 회차 좋은날 운세 PR [#224](https://github.com/xkrrudfbs45-afk/joeunnal/pull/224)** — 브랜치 `growth/tw-2027-zouchun-20261228`, 커밋 `2f3b391`.
  - 신규 `/tw/2027/zouchun/` 「2027 大年初一走春・開正方位與吉時（2/6）」 — 丙辰日·滿日·金匱黃道 · 喜神西南·財神西南·福神西北 · 黃道吉時 寅/辰/巳/申/酉/亥 · 日沖庚戌狗煞南 · 宜忌 표 · 開正/走春習俗 · 沖狗 안내 · FAQ 7문항+FAQPage JSON-LD · 무료 `/tw/2027/#s27` CTA·NT$99 안내.
  - 값 교차 확인(12/28): nongminli.tw·yunshangqian.com·yihuangli.com·mingpan.co·huangli.wristtale.com 모두 일치(한 곳만 福神 東 → 본문 메모). 民俗 참고 톤, 您/あなた/당신 0건.
  - 역링크: `/tw/2027/`·`guonian`·`kaigong` · `public/sitemap.xml` **119→120** · 신규 `tests/tw-2027-zouchun.test.js` 5테스트 · `npm test` **192 pass** · `lint:sns` pass. Vercel SUCCESS. `api/`·가격·결제·`vercel.json` 미변경.
  - **좋은날 admin 실측(11:00)**: **오늘** 방문자 5·결제 0. **최근 14일** 방문자 합 118(고유 106)·매출 **4,200원/1건**(12/17 `intl_en_sin27`·구글). **최근 30일** 방문자 합 554(고유 527)·매출 4,200원/1건. **누적 방문자 1,533·매출 22,000원/12건**. 30일 채널: 바로 접속 501·구글 110·스레드(대만) 14·기타 9·광고 1. 30일 진입: 일본 타로 111·메인 73·일본 첫 화면 71·대만 2027 58·고민 입구(/go) 57·일본 2027 56. **결제 깔때기 30일: 타로 무료 결과 35 → 확인창 0 / 신년 무료 결과 3 → 확인창 0 / 이름·작명 1 → 0.** AI 정상(응답 0.9초), 30일 해외 무료 번역 5성공·해외 유료 번역 6성공·실패 0 — 자동조회 기준 확인창 진입 0이 병목.
  - **좋은날 GA4(`a412665543p559793383`) 7일(12/21~27)**: 활성 사용자 **53(+10.4%)** · 세션 **66(+10.0%)** · 이벤트 **258(-13.4%)** · 주요 이벤트 0. 국가 China 35·Korea 6·Japan 3·Germany 2·US 2. 페이지 `/ja/tarot/` **17뷰 최상위** · KR 2027 10 · JA 홈 9 · 좋은날 4 · EN 2027 3. 채널 Direct 37·Organic Search 22·Organic Social 3·AI Assistant 1.

### Claude 남은 일
1. **이번 PR #1002·#1003 리뷰·머지 판단** — #1002(현금 없는 버스·12/31 지하철 연장 공식안·KGS 팝업·탐색경로 절대 URL), #1003(비건 가이드 3개 언어). 머지·배포 후 `/guides/busan-vegan-restaurants/`(ja·zh-tw) 200 · 사이트맵 **397** · `this-week-in-busan`·`busan-new-year-countdown-2027` 12/28 값 라이브 확인.
2. 좋은날 **#224** 머지 판단 — `/tw/2027/zouchun/` 200·사이트맵 120 확인.
3. **AdSense `go2busan.com` ‘주의 필요/가치가 별로 없는 콘텐츠’(12/28 06:27)** 대응 — Ads.txt는 ‘승인됨’으로 바뀜. 정책 센터 세부 사유 확인과 콘텐츠 고유성 보강이 필요.
4. **메일 답장·제휴 가입은 스미스님 승인 후**: TableJourney(수수료 50%, 예시 $4/월 $500 초과 60%·30일 쿠키·$10 최소 PayPal) / Seheon Jung(Korea Starter Kit 2026 리뷰 PDF 6권·30% 제휴) — 답장·가입 여부 결정 대기.
5. 다음 회차 후보: `guides/busan-budget-eats/`(고관함박, 동구 수정동·부산진역 1번 출구 도보 1분·뚝배기 함박스텍 6,900원·전 메뉴 9,000원 이하·Visit Busan 공식, 12/28 리서치) · 베이커리1997(현대 공식 12/21~2/28)·WANT 2027(다봄 공식·무료·~1/12)·사상아트갤러리(~1/10) 전시 · 12/31 도시철도 당일 운휴·기상 재확인 · 좋은날 타로 무료→확인창 0 병목.
6. 12/29: (특별한 일정 없음) 12/30 양산선 개통식 14:00 · 부산박물관 겨울교육 접수 10:00.

## 2026-12-27 18:00 KST — 피클: 부산 야키토리 가이드 신규 3개 언어 + KTX 예약 가이드 보강 PR [#1001](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1001) (머지 승인 대기)

- 기준: `main` `d7f494b5`(#1000 머지 후, 라이브 `version.txt` 일치, 사이트맵 **391 URL**). 브랜치 `content/busan-yakitori-ktx-20261227`. **main 머지·배포는 하지 않았다.**
- 열린 PR: 이번 회차 비Draft **#1001**(머지 승인 대기) + Draft **#946·#948·#960·#996**. 좋은날 `main` = `418ae39`(#217 사이트맵 14개·#218 TW 타로 브리지 머지 후, 사이트맵 119 URL), 오픈 PR 0건 → 이번 회차 **#219** 생성.
- **18:00 실측**:
  - **GA4(`a414338597p561839877`) 12/27 18:10 부분값**: 이벤트 **243** · 총 사용자 **50** · `page_view` 58(50명) · `session_start` 51(50) · `first_visit` 47 · `guide_scroll` 25(17) · `user_engagement` 16(15) · **`affiliate_cta_view` 25** = klook 15(12명)·agoda 8(8)·tripcom 2(1) · `click` 6(3) · `outbound_click` 6(3) · `scroll` 5(4) · `in_page_nav_click` 3(3) · `lang_suggest_click` 1. **`affiliate_click` 0 · `reader_feedback_click` 0** (15:15 140·30에서 증가).
  - **Search Console(`sc-domain:go2busan.com`, 최신 7일 12/19~12/25)**: 클릭 **243** · 노출 **11,123** · CTR **2.2%** · 평균 순위 **10.0** — 11·15시와 동일(12/26 미반영). **KTX 검색어 체크포인트**: 7일 KTX 관련 검색어 30여 개 모두 **클릭 0**, 평균 순위 30~70위대 — `ktx 訂票` 42노출·31.0위 · `ktx seoul to busan` 33·39.2 · `ktx seoul to busan booking` 17·46.0 · `ktx train seoul to busan` 16·55.9 · `ktx busan to seoul` 13·13.8 · `ktx購票` 9·33.7 · `ktx 予約` 1·75.0.
  - **AdSense(`pub-6014933023248071`)**: `go2busan.com` ‘준비 중’ · Ads.txt 상태 **‘찾을 수 없음’** 그대로(라이브 `https://go2busan.com/ads.txt` **200 OK**). `gooddayunse.com` ‘주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음’(10/26).
  - **공식 공지(18:10 직접 확인)**: 부산교통공사 최신 **2098**(12/23) → **12/31 전 구간 연장·증편 시각표 아직 미공고** · 광안리 M 드론×레이저쇼 최신 12/22·12/17 → 취소·지연 공지 없음 · 해운대블루라인파크 최신 **94**(해맞이 특별열차) · 송도해상케이블카 최신 **133**(12/20 해맞이 조기 개장, 18:10 현재 운영중) → 운휴 없음.
  - **기상청 특보현황(발표 17:50, 발효 19:00 이후)**: **부산 특보 없음** — 대설주의보 서울·경기·인천·제주·서해5도, 강풍주의보 흑산도·홍도·울릉도독도, 풍랑주의보 동해·서해·남해·제주 해상, 건조주의보 강원동해안·경북동해안. **너울(부산·거제 동쪽 해안)·조고 27일까지**. 16:30 단기 통보문: **31일(목) 새벽 충남서해안·전라권·제주 비/눈 시작 → 오전부터 전국 비 또는 눈**(중기 12/26 18:10은 경남권·전라권·제주), 1/1부터 기온 큰 폭 하락.
  - **좋은날 운세 GA4(`a412665543p559793383`, 지난 7일 12/20~26)**: 활성 사용자 **48**(-23.8%) · 세션 **60**(-22.1%) · 이벤트 **249**(-33.1%) · 주요 이벤트 0. 국가 China 27 · Korea 8 · Japan 4 · Germany 2 · France/HK/Ireland 1. 채널 Direct 30 · Organic Search 23 · Organic Social 3. 페이지 `/ja/tarot/` **17뷰(최상위)** · JA 홈 10 · KO 2027 무료 10 · 좋은날 6 · EN 3. **오늘(12/27 18:20까지) 이벤트 29 · 총 사용자 7**. 공개 `/api/stats?pub=sin7` `{"n":0}` · 라이브 사이트맵 **119 URL**.
- **이번 회차 Go2Busan PR [#1001](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1001)** — 브랜치 `content/busan-yakitori-ktx-20261227`, base main.
  - **① 신규 가이드 3개 언어: `guides/busan-yakitori-guide/`** — EN "Busan Yakitori Guide: Yakitori Haegong in Millak-dong and Yakitori Onjung" · JA 「釜山 焼き鳥ガイド：民楽洞の해공とチョンポの온정」 · zh-TW 「釜山燒鳥指南：民樂洞的야키토리 해공與田浦的야키토리 온정」.
  - **야키토리 해공(수영구 민락동) — Visit Busan 한·영 + MICHELIN Guide 직접 확인(27일)**: 1F, 30-5 Millakbondong-ro 19beon-gil, Suyeong-gu(수영구 민락본동로 19번길 30-5, 1층) · 051-758-8333 · **17:30–23:30** · **일요일 휴무** · **토종닭 야키토리 오마카세 ₩59,000**(다른 메뉴·가격은 공식 미기재 → 미기재) · **MICHELIN Guide Selected**(부산 Selected 36곳 목록에서 확인; Yakitori, ₩₩, solo dining, counter·air conditioning·cards) · 2022년 10월 현 위치 이전(미쉐린 노트). 토종닭 직접 발골·당일 곰장어 숯불구이(Visit Busan·미쉐린). 예약 방법은 공식 미기재 → “전화 권장”으로만.
  - **야키토리 온정(부산진구 전포) — MICHELIN Guide + Visit Busan 미쉐린 추천 코스 확인**: 9-7 Dongcheon-ro 108beon-gil, Busanjin-gu, 47247(부산진구 동천로108번길 9-7) · +82 10-2281-9293 · 월~금 18:00–23:30 · 토 17:00–23:30 · 일 17:00–23:00 · **Bib Gourmand 2026**(₩, Yakitori) · counter·air conditioning·pets not allowed·cards · 코스 2종+아라카르트, 빈쵸탄, 토종닭 매일 손질, 닭곰탕 마무리, 위스키·일본주.
  - 기사 문장·기자 이름 없음(부산일보 기사 미사용). 편집 메모에 “실제 방문 아님” 명시. 온정 주소는 미쉐린·Visit Busan 표기 그대로.
  - 사진: 신규 Commons 2장 — `BEST YAKITORI in local Japan.jpg`(Yoshiko Kikuraku, CC BY-SA 4.0, 2020-01-21, 2727×1549) + `Negima yakitori 01.jpg`(Pohled 111, CC0 1.0, 2026-12-18, 4160×3120). `image-credits.json` **153→155**. JA는 Gwangalli 야경 `Busan_Gwangalli_Night.jpg`(기존 verified), EN은 `Gwangalli_Beach_and_Gwangan_Bridge_Busan.jpg` 재사용. 모두 “일반 요리/해변 사진, 해당 음식점 사진 아님” 캡션.
  - CTA: Klook eSIM `cta-busan-yakitori-esim` ×3언어 + Trip.com `agoda-stay-busan-yakitori-guide` ×3언어. `sitemap.xml` **391→394 URL**(lastmod 2026-12-27) · `search-index.json` **376→379** · 가이드 목록 3개 언어 각 1줄 · 역링크: michelin-guide-2027·gwangalli-neighborhood-guide·gwangalli-drone-show-viewing-tips·busan-sashimi-restaurants·seomyeon-neighborhood-guide(각 3개 언어).
  - **② KTX 예약 가이드 보강(EN `guides/ktx-booking-guide/`, JA·zh-TW `guides/ktx-booking/`)**: EN 제목 `Seoul to Busan KTX: Booking & Sold-Out Tips | Go2Busan`(67→57자, WARN 해소), JA 「ソウル→釜山 KTX 予約方法・チケット購入｜満席時の対処と荷物」, zh-TW 「首爾到釜山 KTX 訂票教學：票價、開賣時間與售完候補」로 제목·메타·og·Article headline 정렬. **FAQ 9문항**(예약 방법·발매 시기 2개월 전 07:00 KST·매진 대책(대기·입석·반환석)·SRT 통합·해외 카드·수하물 2개·얼마나 일찍 도착·복편 예약·출발역) + `FAQPage` JSON-LD + `.guide-faq` 아코디언 3개 언어. JA·zh-TW에 `BreadcrumbList` JSON-LD 신규. JA·zh-TW 본문 “あわせて読む/延伸閱讀”에 `busan-station-late-arrival` 링크, JA·zh-TW `first-trip` 가이드에 KTX 링크 추가. `search-index` KTX 3개 항목 제목·요약 갱신, 가이드 목록 제목 3개 갱신.
  - 검증(로컬, CI와 같은 명령): `sh scripts/build-static.sh` exit 0(search-index coverage ok 379/376 · affiliate-cta **170/170** · Trip.com **147** · reader-feedback 372쪽) · public-quality-audit 399p **0 findings** · seo-audit **ERROR 0 · WARN 14**(main 기준과 동일, 신규 WARN 0) · sitemap-hreflang 기존 WARN 3 · outbound-link-image·homepage-food-image 0 · image-credit-audit --strict **0 errors**(147 in use/155 registered) · analytics-navigation pass · social-content 0 + self-test 9/9 · language-switch 1,319 0 · guide-directory-hreflang pass · inject-affiliate-cta --check 170 · transfer-compare 6 · agoda 147 · place-maps 24 · enhance-images 33 · social-meta 0 gaps · visual-overlap-audit 17p×3폭 **0 problems** · Playwright(로컬, 6쪽×1280/390/360): 페이지 가로 넘침 0 · h1 1 · FAQ 9 · reader-feedback 박스 · Klook·Trip.com CTA 주입 · JSON-LD 3종(BreadcrumbList/Article/FAQPage) 정상 · JS 오류 0. 스크린샷 `downloads/yakitori-ktx-20261227/`.
  - **CI 2/2 SUCCESS · MERGEABLE/CLEAN.**
  - **미확인**: 머지·배포 후 라이브 렌더·색인.
- **이번 회차 좋은날 운세 PR [#219](https://github.com/xkrrudfbs45-afk/joeunnal/pull/219)** — 브랜치 `growth/tw-2027-sticky-cta-20261227`, 커밋 `3d4335f`. `public/tw/2027/index.html`에 JA `/ja/2027/`에만 있던 모바일 고정 CTA(`#stks27`) 추가: 「用生日免費看我的 2027 運勢 →」→ `#s27`, `IntersectionObserver`로 `#s27`이 안 보일 때만 표시, `≤759px`에서 `body{padding-bottom:76px}`. 가격·결제·`api/`·`sitemap.xml` 미변경. `tests/tw-2027-mobile-cta.test.js` 5테스트 → `npm test` **163 통과**, `lint:sns` 통과. Playwright 390px: `#s27` 밖에서 표시(`display:block`)·`#s27` 보일 때 숨김·가로 넘침 0·JS 오류 0. 스크린샷 `downloads/yakitori-ktx-20261227/tw-2027-sticky-390.png`. **CI test·Vercel SUCCESS · MERGEABLE/CLEAN.**

### Claude 남은 일
1. **이번 PR #1001 리뷰·머지 판단** — 야키토리 신규 3개 언어(해공·온정, Michelin Selected/Bib Gourmand 공식 확인) + KTX 가이드 3개 언어 FAQ·제목·브레드크럼·내부 링크. 머지·배포 후 `/guides/busan-yakitori-guide/`(ja·zh-tw) 200 · 사이트맵 394 확인.
2. 좋은날 **#219** 머지 판단 — TW 2027 모바일 고정 CTA(JA 패리티). 사이트맵 미변경, 기존 오픈 PR 없음.
3. 12/28(월) 예정: **KGS 서면 이동형 팝업 개시(12/28~31, 롯데백화점 부산본점 앞, 10:30~20:00)** · **해운대 북극곰축제 등록 마감 18:00** · 덕천~양산 지하차도 통제 시작. humetro 12/31 전 구간 시각표·운휴 공지, **31일 전국 비/눈 가능성** 반영 여부(`this-week`·카운트다운 안내).
4. AdSense `go2busan.com` ‘준비 중’·Ads.txt 표시 ‘찾을 수 없음’ 재확인. GA4 `reader_feedback_click` 추이(오늘 0).
5. 12/28 11:00: GA4·Search Console(12/26 반영 여부)·KTX 순위 변동·SNS 발행 확인.

## 2026-12-27 15:00 KST — 피클: 부산 평양냉면 가이드 신규 3개 언어 PR [#1000](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1000) (머지 승인 대기)

- 기준: `main` `7681cc64`(#997·#998·#999 머지 후, 라이브 `version.txt` 일치, 사이트맵 **388 URL**). 브랜치 `content/busan-pyeongyang-naengmyeon-20261227`. **main 머지·배포는 하지 않았다.**
- **오늘 머지 확인**: #997(디자인 감사 UI) · #998(횟집 가이드) · #999(KGS 서면 팝업) 모두 main 반영, 라이브 `version.txt` 7681cc64 · 사이트맵 388.
- **15:00 실측**:
  - **GA4(`a414338597p561839877`) 12/27 15:15 부분값**: 이벤트 **140** · 총 사용자 **30** · `page_view` 36(29명) · `session_start` 30 · `first_visit` 27 · `guide_scroll` 13 · **`affiliate_cta_view` 11(7명)** · `user_engagement` 7 · `click` 5(2) · `outbound_click` 5(2) · `in_page_nav_click` 1 · `lang_suggest_click` 1 · `scroll` 1. **`affiliate_click` 0 · `reader_feedback_click` 0** (오늘 아직 클릭 없음). 채널(신규 사용자): Organic Search 17 · Direct 7 · Organic Social 2 · AI Assistant 1. 국가: Japan 8 · Korea 5 · Taiwan 4 · Singapore 2.
  - **Search Console(`sc-domain:go2busan.com`, 최신 7일 12/19~12/25)**: 클릭 **243** · 노출 **11,123** · CTR **2.2%** · 평균 게재순위 **10.0** — 11:00과 동일(12/26 미반영). 상위 검색어: 釜山鯊魚還在嗎 2/130 · plan a fan-focused travel itinerary to jimin's favorite spots in busan 6/548 · 廣安里無人機表演時間 6/268 · busan countdown 2027 4/33 · busan new year countdown 2027 4/25.
  - **AdSense(`pub-6014933023248071`)**: `go2busan.com` ‘준비 중’ · Ads.txt 상태 **‘찾을 수 없음’** · 최종 업데이트 2026-12-18 22:47 KST 그대로 — 라이브 `https://go2busan.com/ads.txt` **200 OK** (`google.com, pub-6014933023248071, DIRECT, f08c47fec0942fa0`). `gooddayunse.com` ‘주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음’(10/26).
  - **공식 공지(15:00 직접 확인)**: 부산교통공사 최신 **2098**(12/23) → **12/31 전 구간 연장·증편 시각표 아직 미공고** · 광안리 M 드론×레이저쇼 최신 **12/22**(도시철도 연장)·12/17(카운트다운 특별공연) → 취소·지연 공지 없음 · 해운대블루라인파크 최신 **94**(해맞이 특별열차) · 송도해상케이블카 최신 **133**(12/20 해맞이 조기 개장) → 운휴 없음.
  - **기상청 특보현황(발표·발효 12/27 15:00)**: **부산 특보 없음** — 대설주의보 경기(안산·김포·화성)·인천(강화·옹진·인천영종)·충남(태안·서산·보령도서)·제주도·서해5도 / 강풍주의보 전남광주(흑산도·홍도)·울릉도독도 / 풍랑주의보 동해남부·동해중부·서해남부·서해중부·남해동부(바깥)·제주도 해상 / 건조주의보 강원 동해안·경북 영덕·포항·울진. **너울(동해안·부산·거제 동쪽 해안)·조고는 27일까지 유의.** 오늘 낮 -4~3℃, 내일 아침 -8~3℃, 31일(목) 전라권·경남권·제주도 비 또는 눈 가능성(중기 12/26 18:10).
  - **SNS(인스타그램 publish-log)**: **`ig-dec20-1227-jp` published 1회차 12:01 KST** https://www.instagram.com/p/Dhb6jR9kfXi/ · **`ig-dec20-1227-tw` published 1회차 13:01 KST** https://www.instagram.com/p/DhcBaHyoPMs/ — 실패 0.
- **오늘 회차 Go2Busan PR [#1000](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/1000)** — 브랜치 `content/busan-pyeongyang-naengmyeon-20261227`, base main.
  - **신규 가이드 3개 언어: `guides/busan-pyeongyang-naengmyeon/`** — EN "Busan Pyeongyang Naengmyeon: Haeundae & Suyeong Cold Noodles" · JA 「釜山 平壌冷麺ガイド：海雲台・水営で食べる冷麺」 · zh-TW 「釜山平壤冷麵指南：海雲台與水營的冷麵」.
  - **거대곰탕(해운대) — Visit Busan 공식 한·영 직접 확인(27일)**: 해운대구 해운대해변로 163 · 051-731-0157 · **07:00–21:00** · **명절 휴무** · 일반주차장 · **고기곰탕(맑은육수/뽀얀육수) ₩19,000** · **한우수육 ₩67,000 / ₩87,000**. 최단역 동백역(2호선) 1번 출구 약 460m·도보 7–8분(지도 정보). **평냉 가격은 공식 목록에 없어 미기재.**
  - **미쉐린 가이드 서울&부산 2026 빕 구르망(12/25 확인)**: **백일평냉**(수영구, 목록 No.3 — 6/12 기사에서 평냉 전문·팝업 출신, 공개 스냅샷 2026-11-11: 남천해변로10번길 29·051-625-5515·11:30–21:00, 브레이크 15:30–17:30) · **부다면옥**(No.14 — 주소·시간 미확인, 미슐랭 페이지 참고 안내만) · **뫼밀집**(해운대 마린시티 오렌지프라자 2층 · +82 51-744-9944 · 월 휴무 · 화~일 11:30–15:30/17:00–20:30 · 반려동물 불가·에어컨·카드; **일간지 목록의 '무휴'와 충돌 병기**). **2027 사전 발표(8/20)**: **양경옥**(수영구 민락본동로 31번길 16 · +82 10-9937-4997 · 냉면 · 등급 미발표 · 시간 미기재).
  - 기사 문장 복사·기자 이름 없음. 부산일보 ONNA 6/12 기사는 '보도'로 인용(거대갈비 2013 → 거대곰탕 2018 → 서초 2025, 수냉면 메밀 100%→80%). 편집 메모에 "실제 방문 아님" 명시.
  - 사진: 기존 verified `Pyongyang Naengmyeon 20190608 001.jpg`(Mobius6, CC BY-SA 4.0) · `Haeundae_Busan_South_Korea_01.jpg`(Hankook12, CC0 1.0) + **신규 Commons 1장** `Mul-naengmyeon 1.jpg`(chomjong, CC BY 2.0, 2017-06-24, 3024×3024) `image-credits.json` **152→153**. 모두 일반 요리/해변 사진이라고 캡션에 명시.
  - CTA: Klook eSIM `cta-busan-naengmyeon-esim` ×3언어 + Trip.com `agoda-stay-busan-pyeongyang-naengmyeon-guide` ×3언어. `sitemap.xml` **388→391 URL**(lastmod 2026-12-27) · `search-index.json` **373→376** · 가이드 목록 3개 언어 각 1줄 · 역링크: `busan-michelin-guide-2027`(3) · `busan-milmyeon-history`(3) · `haeundae-neighborhood-guide`(3).
  - 검증(로컬): build exit 0(affiliate-cta **167/167** · Trip.com **144** · reader-feedback 369쪽) · public-quality-audit 396p **0 findings** · seo-audit **ERROR 0**(WARN 14 = 기존과 동일) · image-credit-audit --strict **0 errors**(145 in use/153 registered) · language-switch 1,301 0 · guide-directory-hreflang pass · sitemap-hreflang 기존 WARN 3 · social-meta 0 gaps · analytics-navigation pass · inject-affiliate-cta --check 167 · inject-agoda-cta --check 144 · enhance-images --check 33 · Playwright 3언어×1280/390/360 가로 넘침 0·h1 1·JS 오류 0·CTA/독자 피드백 박스 확인.
  - **미확인**: 머지·배포 후 라이브 렌더·색인.
- **좋은날 운세**: 라이브 `321c026`(오전 #194·#195·#196 머지 후), 사이트맵 105 · 열린 PR **#217**(사이트맵 14페이지, MERGEABLE·CI SUCCESS, 머지 대기). 이번 회차 **PR [#218](https://github.com/xkrrudfbs45-afk/joeunnal/pull/218)** (브랜치 `growth/tw-tarot-bridge-20261227`): `/tw/tarot/`에 **免費 → 完整解讀 브리지**(`#pay` 안, NT$69 위) · 신뢰 줄 `PayPal・可刷卡・免註冊・單次付款 · 未顯示可全額退費` · K-Saju 2027(NT$99) 연결(상단 배너·하단 버튼·FAQ 1문항+JSON-LD) · `/tw/k-saju/`에 문장·meta/og에 NT$99 명시. `npm test` **158 통과**(신규 `tests/tw-tarot-bridge.test.js` 6). 사이트맵·가격·결제·`api/` 미변경.

### Claude 남은 일
1. **이번 PR #1000 리뷰·머지 판단** — 부산 평양냉면 3개 언어 신규 가이드 + 신규 Commons 사진 1장 + Klook eSIM·Trip.com CTA + sitemap 391·검색 인덱스 376 + 역링크 9파일. 머지·배포 후 `/guides/busan-pyeongyang-naengmyeon/`(ja·zh-tw) 200 · 사이트맵 391 확인.
2. 좋은날 **#217**(사이트맵 14개) · **#218**(TW 타롯 전환 브리지) 머지 판단 — 둘 다 사이트맵 파일 안 겹침(#218은 사이트맵 미변경).
3. 남은 콘텐츠 후보: ① 야키토리 해공(민락, 17:30–23:30·일 휴무·오마카세 59,000) ② `busan-newspaper-food-picks` EN/JA 신설(기존 zh-TW 기사 링크 노출 정책 결정 선행) ③ 12/28 KGS 서면 이동형 팝업 개시·해운대 북극곰축제 등록 마감 18:00 ④ 12/31 도시철도 전 구간 시각표(나오면 반영)·당일 운휴 공지.
4. AdSense `go2busan.com` ‘준비 중’ · Ads.txt 상태 표시 ‘찾을 수 없음’ 재확인. GA4 `reader_feedback_click` 추이(오늘 0).
5. 12/27 18:00: humetro 12/31 시각표 · 광안리·블루라인·송도 공지 · 기상청 특보 · 오늘 저녁 SNS 발행 · GA4 12/27 저녁값.

## 2026-12-27 08:50 KST — 피클: 디자인·UI 감사(12/26) 핵심 UI 버그 수정 PR [#997](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/997) (머지 승인 대기)

- 기준: `main` `7fa421fb`(#995 머지 후, 라이브 `version.txt` 일치). 브랜치 `fix/core-ui-bugs-20261227`, 커밋 `d2e5c172`(+이 HANDOFF). 열린 PR은 Draft #946·#948·#960뿐이었다. **main 머지·배포는 하지 않았다.**
- 감사 문서 `/workspace/research/ui-design-audit-20261226.md`(12/26)의 "작은 PR" 중 핵심 UI 버그 8건을 뿌리에서 수정.
- **수정 내용**:
  1. **모바일 가이드 푸터 붕괴**(390px `footer-inner` `0px 344px`) → `assets/styles.css`에 `@media(max-width:680px){body:not(.home-refresh) .site-footer .footer-inner{grid-template-columns:1fr;gap:16px}}` 추가. 390px 실측 `356px` 1열, 700px 이상은 2열 유지.
  2. **닫힌 아코디언 stretch**(Haeundae 259px 빈 박스) → `.neighborhood-planner-grid{…;align-items:start}`. Seomyeon 259 / Haeundae·Nampo-dong·Gwangalli 98.
  3. **'Busan with Kids' 설명-화살표 겹침** → `.home-refresh .trend-copy>p:not(.trend-category){padding-right:42px}` (글자 끝 421px < 화살표 442px).
  4. **겨울 카드 사진 위 비대칭 적갈색 띠**(539×460 vs 프레임 539×568) → `.home-refresh .busan-now-art img{position:absolute;inset:0;…object-fit:cover}` + 700px 이하 `.busan-now-art{height:220px;padding:0}`. 태그·크레딧은 사진 위 오버레이.
  5. **외부링크 `↗↗` 중복 358곳(66쪽)** → `scripts/enhance-public-ux.mjs`에서 ux.css `::after` 화살표가 붙는 본문 링크(클래스 없음·Klook/Agoda 제외) 끝의 인라인 `↗` 제거(`14 duplicate arrow removed: 358`). 화살표 없는 3,743곳은 CSS 화살표 그대로 → 빌드본 중복 0.
  6. **만료 행사 카드**(EN/JA/zh-TW 홈) → Now in Busan 12/19 피날레 → **Gwangbok-ro winter lights(1/31까지, 매일 17:30–22:30)**, 12/25 크리스마스 빌리지 → **Haeundae Polar Bear Festival(1/16–17, 신청 12/28 18:00 마감, ₩30,000)**, M 드론 카드의 지난 12/26 문구 → "Winter Saturday shows at 19:00 and 21:00… Dec 31… 00:00–00:10". 겨울 밴드 문단·강조줄(11/26–12/25 → 12/4–1/31 광복로), **시즌 카드의 DEC 19 피날레 카드도 만료여서** 광복로 라이트트리 축제로 교체(기존 남포동 일러스트 사진·크레딧 유지). 모든 값은 `busan-winter-lights-christmas-2026`·`haeundae-polar-bear-festival-2027`·`gwangalli-drone-show-viewing-tips` 가이드 확인값.
  7. **JA 홈 H1 `釜山を、ローカ/ルのように。`** → `html[lang="ja"] .home-refresh .home-hero h1{word-break:keep-all;…font-size:clamp(58px,5.6vw,76px)}`(+600px 이하 기존 모바일 크기 유지). 360~1440px 전 폭에서 `釜山を、` / `ローカルのように。` 2줄, 넘침 0.
  8. (선택) 홈 모바일 `mobile-travel-dock`(z 90, `g2b-bar` z 950 밑에 깔린 죽은 레이어) 3개 언어 마크업 제거 → 하단 바 1개.
  - CSS `?v=` 문자열을 `20261227-core-ui-fixes`로 갱신(index·ja·zh-tw·zh-cn의 styles.css·homepage-showcase.css).
- **검증(로컬)**: `sh scripts/build-static.sh` exit 0 · public-quality 390p 0 · seo-audit strict ERROR 0 · sitemap-hreflang 기존 WARN 3 · outbound-link-image 0 · homepage-food-image / homepage-image-uniqueness 0 · image-credit --strict 0 errors · analytics-navigation pass · social-content 0 + self-test 9/9 · language-switch 1,265 0 · guide-directory-hreflang pass · inject-affiliate-cta 161 · transfer-compare 6 · agoda 138 · place-maps 24 · enhance-images 33 · social-meta 0 gaps · generate-busan-map diff 0 · `node --check` 전체 JS 통과 · **visual-overlap-audit 17p×3폭 0 problems**(로컬 Playwright 1.48.2).
- **렌더 실측(Playwright 로컬)**: 아코디언 259/98/98/98 · Kids 카드 겹침 0 · Busan Now 사진 539×592(모바일 312×220) cover · JA H1 11개 폭 모두 2줄·넘침 0 · 빌드본 화살표 중복 0 · Now/시즌/겨울 밴드 3개 언어 지난 날짜 0. 스크린샷 30장: `downloads/ui-fix-20261227/after-*.png` (핵심: after-01, after-02/07, after-03/08, after-04/05, after-12/16, after-25/27, after-29/30).
- **이번 PR에서 안 한 것(후속)**: ① **운영(Render) `GOOGLE_MAPS_EMBED_KEY` 설정** — 이번 PR에서 env는 건드리지 않음. 키가 없을 때 지도 페이지 대체 UI(감사 G: 빈 스티키 박스·중복 H2·40px 필터 칩)도 별도 PR. ② 제휴 CTA 위계 통일(감사 3, 큰 작업 C; three-days 중간 CTA는 EN에만 있는 수기 `.callout`, food-guide는 검증된 CTA 데이터 없음). ③ 가이드 모바일 137px 헤더 1행화·44px 탭 타깃(감사 1, 큰 작업 A/B). ④ 타이포그래피 통일(H2 3서체·카드 설명 10px·크레딧 7px·zh-TW 제목 keep-all). ⑤ food-guide `article-deck` 정렬·"6 MIN READ"·모바일 프로모 순서(감사 E).
- **미확인**: 머지·배포 후 라이브 렌더는 배포 시 확인 필요. 실제 기기(iOS/Android) CJK 폰트 폴백 모양은 로컬 Linux Chromium과 다를 수 있음.

## 2026-12-26 21:45 KST — 피클: Go2Busan 1단계 참여형 창구 — 가이드 하단 '질문·추천' 메일 박스 3개 언어 PR (머지 승인 대기)

- 기준: `main` `02d18a84`(#993 진격의 거인展 머지 후). 브랜치 `feat/reader-feedback-mailto-20261226`. **main 머지·배포는 하지 않았다.**
- 스미스님이 2026-12-26 21:35 KST에 1단계 참여형 창구로 **기존 공개 메일(`go2busan.travel@gmail.com`) 바로 연결(`mailto:`)** 방식을 선택 → 0원 정적 UI 박스로 구현.
- **적용 범위**: 빌드된 가이드 **363쪽** 전체(EN 127 · JA 107 · zh-TW 129). robots noindex 3쪽(`busan-december-winter-events` 3개 언어)은 제외. 홈페이지·가이드 목록·일반 페이지는 대상 아님.
- **삽입 방식**: 새 스크립트 `scripts/enhance-reader-feedback.mjs`가 `public/` 빌드본에서 `<main>` 마지막(‘Keep exploring’ 뒤, `</main>` 바로 앞)에 `<section class="shell reader-feedback" data-reader-feedback="en|ja|zh-TW">`를 삽입. 소스 HTML은 손대지 않고, 제휴 `pass-conversion-cta`(대개 `</main>` 밖)·푸터 위치는 그대로. `scripts/build-static.sh`에서 `enhance-public-ux.mjs` 다음, `enhance-nav-footer.mjs` 앞에 실행. `--check` 모드 지원.
- **문구(승인안 그대로)**: EN “Got a question or a Busan spot to recommend?” / “Tell us what guide you'd like to see next.” / 버튼 `Send a tip or question` · JA 「知りたいことやおすすめのお店・スポットはありますか？」 / 「次に作ってほしいガイドもぜひ教えてください。」 / `質問・おすすめを送る` · zh-TW 「有想問的問題或想推薦的釜山美食與景點嗎？」 / 「也歡迎告訴我們下次想看的攻略。」 / `寄出提問或推薦`. 개인명·기자 이름 없음(익명 원칙 유지).
- **mailto**: `mailto:go2busan.travel@gmail.com?subject=…&body=…`. EN 제목은 지정값 `Go2Busan Reader Question / Spot Tip`(`%20`·`%2F` 인코딩), JA `Go2Busan 質問 / おすすめ情報`, zh-TW `Go2Busan 提問 / 景點推薦`(셋 다 `Go2Busan`으로 시작해 Gmail 필터 가능). 본문 초안에 가이드 제목과 canonical URL을 포함(페이지별로 빌드 시 생성, HTML 속성은 `&amp;`로 이스케이프).
- **CSS**: `assets/ux.css`에 `.reader-feedback` 규칙 추가(기존 `.g2b-feedback` 톤, `g2b-btn` 재사용, 560px 이하 버튼 100% 폭, 인쇄 시 숨김).
- **GA4**: `assets/js/analytics.js`의 기존 클릭 핸들러에 `reader_feedback_click` 이벤트 추가 — 파라미터 `guide_locale`(en/ja/zh-TW), `reader_feedback_placement: guide_bottom`, `page_path`, `page_location`, `link_text`, `transport_type: beacon`. 기존 이벤트명·파라미터는 변경 없음.
- **CI**: 워크플로 파일은 GitHub App 권한(`workflows`) 밖이라 수정하지 않았다. 대신 CI가 이미 실행하는 `scripts/public-quality-audit.mjs`에 가이드 페이지 1개당 `reader-feedback` 박스 1개·mailto 링크 존재 검사를 추가해 회귀를 막는다. `node scripts/enhance-reader-feedback.mjs --check public`는 로컬 확인용으로 남겨 뒀다.
- **검증(로컬)**: `sh scripts/build-static.sh` exit 0(`reader-feedback: box added to 363 guide pages (en 127, ja 107, zh-TW 129); skipped noindex 3`) · public-quality-audit 390p **0 findings**(신규 박스 검사 포함) · seo-audit ERROR 0(WARN 14 기존 동일) · sitemap-hreflang 기존 WARN 3 · outbound-link-image 0 · homepage-food-image 0 · image-credit-audit --strict 0 errors · analytics-navigation pass · build-social-calendar --check ok · social-content 0 + self-test 9/9 · language-switch 1,265 links 0 · guide-directory-hreflang pass · inject-affiliate-cta 161 · transfer-compare 6 · agoda 138 · place-maps 24 · enhance-images 33 · social-meta 0 gaps · **reader-feedback --check 363쪽 통과** · `node --check` 전체 JS 통과 · **visual-overlap-audit 17p×3폭 0 problems**(로컬 Playwright).
- **렌더 확인(Playwright, 로컬 정적 서버)**: EN `/guides/busan-three-days/` · JA `/ja/guides/three-days/` · zh-TW `/zh-tw/guides/three-days/` · EN `/guides/busan-local-food-guide/` · zh-TW `/zh-tw/guides/local-food-by-neighborhood/`를 1280/390/360px에서 표시 — 박스 `display:flex`, 가로 넘침 0, 버튼 높이 44px(모바일 전체 폭), `<main>` 마지막 자식, JS 오류 0. `mailto:` href를 디코딩해 제목·본문(가이드 제목+URL) 확인. `go2busan.com` 호스트로 띄워 gtag 로더를 스텁 후 클릭 → `dataLayer`에 `reader_feedback_click`(guide_locale `ja`, page_path `/ja/guides/three-days/`, link_text `質問・おすすめを送る`, placement `guide_bottom`) 기록 확인. 스크린샷: `downloads/reader-feedback-20261226/`(en-desktop, ja-m390, tw-m390, en-m390-fullpage-bottom).
- **미확인**: 실제 Gmail 수신함 도착·스팸 분류는 발송이 필요해 테스트하지 않음(버튼 클릭 시 방문자 메일 앱의 새 메일 창만 열림). 실사용 GA4 수집은 머지·배포 후 확인 필요.

## 2026-12-26 18:00 KST — 피클: 진격의 거인展 FINAL 부산 신규 가이드 3개 언어 PR + this-week 샤갈 내부 링크·쿠루미 공식 값 보강 (머지 승인 대기)

- 기준: `main` `e4c799b0`(#990·#991·#992 15:32~15:42 머지·배포 완료, 라이브 `version.txt` 일치), 사이트맵 **382 URL**, 검색 인덱스 367. 열린 PR은 Draft **#946·#948·#960**뿐이었다. 좋은날 `main` = `4aa2b494`(#215), 오픈 PR **#194·#196 MERGEABLE · #195 CONFLICTING** 그대로. **main 머지·배포는 하지 않았다.**
- **18:00 실측**:
  - **AdSense(`pub-6014933023248071`)**: `go2busan.com` 승인 상태 **‘준비 중’**·상태 세부정보 ‘—’·최종 업데이트 2026-12-18 22:47 KST. ⚠️ **Ads.txt 상태 열은 여전히 ‘찾을 수 없음’**(11:00·15:00과 동일) — 라이브 `https://go2busan.com/ads.txt` **200 OK** (`google.com, pub-6014933023248071, DIRECT, f08c47fec0942fa0`). `gooddayunse.com` ‘주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음’(10/26) 그대로.
  - **GA4(`a414338597p561839877`) 12/26 18:05 부분값**: 이벤트 **298** · 총 사용자 **60** · `page_view` 66(60명) · `session_start` 64(60) · `first_visit` 58 · `guide_scroll` 31(19) · `user_engagement` 24 · **`affiliate_cta_view` 34** = klook 23(17명)·agoda 11(10명) · `in_page_nav_click` 6 · `scroll` 5 · `click` 4(3) · `outbound_click` 3(2) · **`affiliate_click` 1** = klook 1명, 페이지 `/guides/busan-spa-land-guide/`(EN), `Affiliate placement` **1546323** (15:00과 동일한 1건; 이후 추가 클릭 없음) · `map_click` 1 · `related_guide_click` 1.
  - **Search Console(`sc-domain:go2busan.com`, 최신 7일 12/18~12/24)**: 클릭 **218** · 노출 **9,517** · CTR **2.3%** · 평균 순위 **10.5** — 11:00·15:00과 동일(12/25 데이터 미반영). **15:00 색인 요청 3개 URL 모두 색인됨 확인**: `ja/guides/korea-e-arrival-card-paper-2027/` · `zh-tw/guides/korea-e-arrival-card-paper-2027/` · `zh-tw/guides/busan-michelin-guide-2027/` → “URL이 Google에 등록되어 있음”. 색인 생성된 페이지 323 · 생성되지 않은 페이지 31.
  - **기상청 특보현황(18:00 발표·18:00 이후 발효)**: **부산은 강풍·한파·풍랑·대설 해당 없음** — 강풍주의보는 경북(포항·경주동부)·울산·제주도·전남광주 일부·울릉도독도, 한파경보·주의보는 경기·강원·충청·전북·경북·서울·인천·전남 구례산간, 풍랑특보는 동해남부앞바다(울산·경북)·동해중부·서해·남해·제주 해상, 대설특보는 전북·전남·제주·울릉도독도. 예비특보(대설)도 충남·전북·전남광주만. **부산 너울(27일까지 동쪽 해안)·조고(27일까지) 유의**. 기온 전망(16:40 통보문): 27일 아침 -16~-4℃·낮 -4~3℃, 28일 -9~3℃·1~9℃, 29일 -12~0℃/0~7℃, 30일 -10~-1℃/2~9℃. 중기(18:10): 31일(목) 전라권·경남권·제주도 비/눈 가능성, 1/1부터 기온 큰 폭 하락.
  - **공식 공지(18:05~18:15 직접 확인)**: **부산교통공사** 게시판 최신 **2098**(12/23) 그대로 → 12/31 전 구간 연장·증편 시각표 아직 미공고 · **광안리 M 드론×레이저쇼** 게시판 최신 **12/22**(도시철도 연장) 그대로 → **오늘 19:00·21:00 공연 취소·지연 공지 없음** · **해운대블루라인파크** 최신 94(해맞이 특별열차)·93(호빵맨의 겨울빵학) → 운휴 공지 없음 · **송도해상케이블카** 최신 133(12/20 해맞이 조기 개장) → 운휴 공지 없음.
  - **SNS(12/26 오후~18시)**: Instagram 최신 `ig-dec20-1226-jp`(12:01 KST, https://www.instagram.com/p/DhZVw6ujWUg/) · `ig-dec20-1226-tw`(13:01 KST, https://www.instagram.com/p/DhZcok0Dbod/) — published·attempts 1. Threads 최신 `d52-tw-1`(09:01 KST) 이후 새 발행 없음(다음 예정 JP 20:00·TW 21:00·US 22:00). 오늘 publisher 실행 모두 success, 12/24 이후 failed 0.
  - **Draft #946**: 17:34 KST 새 코멘트(예약 자동 점검) — ① Michelin 2027 선공개 3곳(거대 돼지국밥·모먼트 로컬·양경옥)과 디렉터리 `New` 라벨(유진옥·쥬가정효·부산효자국밥) 구분 유지 ② Visit Busan 공식 쿠루미 과자점 값(온천천로 71-1·051-553-8725·11:00–19:00·화 휴무·생식빵/쿠루미모찌 ₩8,000) 재확인 ③ #990 머지·EN 라이브 반영 확인, 신규 후보 승격 없음.
  - **좋은날 운세**: 라이브 `4aa2b494`(#215) · 사이트맵 101 · 오픈 PR #194·#196 MERGEABLE, #195 CONFLICTING — 변동 없음.
- **오늘 회차 Go2Busan PR [#993](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/993)** — 브랜치 `content/attack-on-titan-busan-2027-20261226`, base main.
  - **① 신규 가이드 3개 언어: 《진격의 거인展 FINAL》 부산** — `guides/attack-on-titan-exhibition-busan-2027/` · `ja/guides/…` · `zh-tw/guides/…`. EN 제목 “Attack on Titan Exhibition FINAL in Busan, 2027: Tickets, Hours and How to Go”.
  - **공식 확인값(26일 직접 확인)**: DUEX 공식 전시 페이지 — 전시기간 2026-11-14~2027-04-04, **상시 관람 2026-11-16(월)~2027-04-04(일) 11:00~18:00(입장마감 17:20, 휴관 없음)**(개막 11/14~15 회차 관람은 종료), 장소 덕스(DUEX) 부산 = 더샵센트럴스타 B1, 부산진구 중앙대로666번길 50. **DUEX 보도자료** — 부산 한정 ‘초대형 거인’ 신규 공간, 복제 원화 약 200점, 1:5 와이드스크린 맵핑·4채널 입체 사운드 영상, 엘런·리바이 실물 크기 조형물, 미카사 머플러·조사병단 망토·입체기동장치, 엘런 예거 집 지하실, ‘리브스 상회’ 굿즈숍, 네컷 사진, 콜라보 카페, 만 7세(초등학생) 이상, 예스24 티켓 판매. **NOL World(26015693)** — 성인(19+) ₩26,000 · 청소년·아동 ₩22,000 · 장애인·국가유공자 ₩15,000 · 7세 이상 · 16 Nov 2026~4 Apr 2027. **Melon Ticket** — 2027년 상시관람권 2027-01-01~04-04(prodId 214192; 2026년분은 214178 안내), 휴관 없음·11:00~18:00(마감 17:20), 주최 ㈜웨이즈비·주관 ㈜덕스앤덕스. **DUEX ACCESS** — 전포역 3번 출구에서 약 350m, 더샵센트럴스타 상가주차장(유료·아파트 주차장 불가), 전화 051-911-7972.
  - **사진(Commons 신규 verified 2건)**: 커버 `Busan-subway-218-Jeonpo-station-platform-20180401-194619.jpg`(LERK, 2018-04-01, CC BY-SA 4.0) + `Busan-subway-218-Jeonpo-station-1-entrance.jpg`(LERK, 2009-02-23, CC BY 3.0) — **전시·작품 사진이 아닌 전포역 자료사진임을 캡션·본문에 명시**. 작품·포스터·캐릭터 이미지 미사용. `image-credits.json` 149→151.
  - **제휴 CTA(3개 언어)**: Klook `cta-attack-on-titan-esim`(한국 eSIM activity 109354, aff_adid 1546323) ×3언어 + Trip.com `agoda-stay-attack-on-titan-busan-guide` ×3언어. 로컬 빌드 affiliate-cta 161/161, Trip.com 138 placements.
  - **연결**: `sitemap.xml` **382→385 URL**(lastmod 2026-12-26) · `search-index.json` **367→370** · 가이드 목록 EN/JA/zh-TW 각 1줄 · 역링크: `deep-busan-conan-exhibition`(3) · `demon-slayer-exhibition-busan-2027`(3) · `seomyeon-neighborhood-guide`(3) 관련 가이드 줄 1개씩 · `this-week-in-busan`(3) 전시 목록에 “Through Apr 4 — Attack on Titan Exhibition FINAL, DUEX Busan (Seomyeon)” 1줄 추가.
  - **② 후속 정리**: `this-week-in-busan` 3개 언어의 샤갈 특별전 항목에 `/guides/chagall-exhibition-busan-2027/`(각 언어별) 내부 링크 한 줄 추가 · `busan-neighborhood-food-guide`(EN) · `ja/guides/local-food-by-neighborhood` · `zh-tw/guides/local-food-by-neighborhood` 동래 섹션의 쿠루미 과자점 항목에 Visit Busan 공식 값(온천천로 71-1 · 051-553-8725 · 화요일 휴무 · 11:00–19:00 · 생식빵/쿠루미모찌 각 ₩8,000)과 공식 EN/KO 링크 보강(관광청 게시 스냅샷·방문 전 확인 명시).
  - 검증(로컬, CI와 같은 명령): `sh scripts/build-static.sh` exit 0(`search-index coverage ok: 370 entries cover 367 sitemap guide pages` · `sitemap lastmod ok` · `affiliate-cta: injected 161/161` · `Trip.com CTAs: 138 placements`) · public-quality-audit **390p 0 findings** · seo-audit **ERROR 0**(WARN 14 = 기존과 동일) · image-credit-audit --strict **0 errors**(143 in use/151 registered) · language-switch 1,265 links 0 · guide-directory-hreflang pass · social-meta 0 gaps · social-content 0 · analytics-navigation pass · sitemap-hreflang 기존 WARN 3(12월 이벤트 페이지 기존 건).

### Claude 남은 일
1. **이번 PR 리뷰·머지 판단** — 진격의 거인展 FINAL 부산 3개 언어 신규 가이드(Commons 전포역 사진 2장·Klook eSIM·Trip.com CTA·sitemap 385·검색 인덱스 370·역링크 9파일·this-week 1줄) + 샤갈 내부 링크 3파일 + 쿠루미 공식 보강 3파일. 머지·배포 후 `/guides/attack-on-titan-exhibition-busan-2027/`(ja·zh-tw) 200 · 사이트맵 385 확인.
2. 이전 항목 유지: Draft **#946·#948·#960**, 좋은날 **#194·#195(CONFLICTING)·#196**, AdSense `go2busan.com` ‘준비 중’·**Ads.txt 상태 표시 ‘찾을 수 없음’ 변동 재확인**(라이브 ads.txt 200 OK).
3. **12/26 남은 확인**: 19:00·21:00 드론쇼 정상 개최 여부(취소·지연 공지 없음), 20:00~22:00 SNS 발행(JP·TW·US) 오류 여부.
4. **12/27(일)**: ① 아침 한파 잔여 여부(27일 아침 -16~-4℃ 전국, 부산 전망 1~3℃) · ② **KTX 12월 승차권 예매 순위 체크포인트**(예매분석 실측) · ③ **humetro 12/31 도시철도 전 시각표 신규 공고 여부** · ④ `this-week-in-busan` 12/31~1/10 호는 31일(목) 전라권·경남권 비/눈 가능성·1/1 한파 전망 반영 여부 재확인.
5. 남은 콘텐츠 후보: KGS 서면 이동형 팝업 12/28~31(부산시 보도자료 원문 확인 후) · 반얀트리 부산 해운대 개장(2027-01-11, 공식 확인 후) · `this-week` 다음 호(1/7~17?) 소재 · 12/31 전 노선 시각표(나오면 반영) · 쿠루미 주말 조기 종료 여부(3자 정보, 공식 미확인).

## 2026-12-26 15:00 KST — 피클: 마르크 샤갈 특별전 신규 가이드 3개 언어 PR(#991) + this-week 12/31~1/10 다음 호 PR(#992) + 15시 실측 (머지 승인 대기)

- 기준: `main` `588ad807`(#989 e-Arrival 가이드 머지·배포, 라이브 `version.txt` 일치), 사이트맵 **379 URL**, 검색 인덱스 364. 열린 PR은 **#990**(Claude, 13:36 KST 오픈 — 석정갈비 동래 가이드 보강 EN/JA/zh-TW, MERGEABLE/CLEAN·CI 2/2 SUCCESS, 미머지) + Draft **#946·#948·#960**에, 이번 회차 **#991**(샤갈展 신규 가이드, 무충돌) · **#992**(this-week 12/31~1/10호, 무충돌)가 추가됐다. 좋은날 `main` = `4aa2b494`(#215), 사이트맵 101 URL, 오픈 PR **#194·#196 MERGEABLE·#195 CONFLICTING** 그대로. **main 머지·배포는 하지 않았다.**
- **정오 머지 결과(참고)**: 12:53 KST #986(미쉐린 2026–27) → #987(e-Arrival 긴급 안내) → #989(e-Arrival 종이 신고서 가이드, #988 대체) 순서로 머지·배포 완료. 라이브 사이트맵 379 URL.
- **15:00 실측**:
  - **AdSense(`pub-6014933023248071`)**: `go2busan.com` 승인 상태 **‘준비 중’**·상태 세부정보 ‘—’·체크리스트(사이트 소유권 확인·리뷰 요청됨) 완료, 최종 업데이트 2026-12-18 22:47 KST. ⚠️ **Ads.txt 상태 열은 여전히 ‘찾을 수 없음’** (11:00과 동일) — 라이브 `https://go2busan.com/ads.txt` **200 OK** · `google.com, pub-6014933023248071, DIRECT, f08c47fec0942fa0` 정상. `gooddayunse.com` ‘주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음’(10/26) 그대로.
  - **GA4(`a414338597p561839877`) 12/26 15:0x 부분값**: 이벤트 **196**·총 사용자 **41** · `page_view` 44(41명)·`session_start` 43(41)·`first_visit` 39·`guide_scroll` 20(13)·`user_engagement` 17·`scroll` 3(3)·`click` 4(3)·`outbound_click` 3(2)·`in_page_nav_click` 3(3)·`map_click` 1(1). **`affiliate_cta_view` 18** = klook 11(8명)·agoda 7(7명) · **`affiliate_click` 1 = klook 1명, 페이지 `/guides/busan-spa-land-guide/`(EN), Affiliate placement `1546323`(aff_adid)**. (12/26 첫 제휴 클릭.)
  - **Search Console(`sc-domain:go2busan.com`, 최신 7일 12/18~12/24)**: 클릭 **218**·노출 **9,517**·CTR **2.3%**·평균 게재순위 **10.5** — 11:00과 동일(12/25 데이터 미반영).
    - **오늘 새 페이지 6개 URL 검사**: `guides/korea-e-arrival-card-paper-2027/` **색인됨** · `ja/guides/korea-e-arrival-card-paper-2027/` 미색인 → **색인 생성 요청 완료** · `zh-tw/guides/korea-e-arrival-card-paper-2027/` 미색인 → **요청 완료** · `guides/busan-michelin-guide-2027/` **색인됨** · `ja/guides/busan-michelin-guide-2027/` **색인됨** · `zh-tw/guides/busan-michelin-guide-2027/` 미색인 → **요청 완료**. (요청 3건 모두 “URL이 우선순위 크롤링 대기열에 추가되었습니다” 확인.)
  - **SNS(12/26 낮, `instagram-state` publish-log)**: **`ig-dec20-1226-jp` published 12:01 KST**·attempts 1 → https://www.instagram.com/p/DhZVw6ujWUg/ · **`ig-dec20-1226-tw` published 13:01 KST**·attempts 1 → https://www.instagram.com/p/DhZcok0Dbod/ · 오류 없음.
  - **기상청 특보현황 15:00 발표(발효 16:00 이후)**: **부산 강풍주의보 해제**(특보 목록에서 부산 빠짐 — 04:00 발표·해제예고 15~18시대로) · **부산 한파주의보도 없음**(11:00 특보현황에서 이미 빠짐) · 부산앞바다 풍랑특보 없음(동해남부앞바다 경북·강원 앞바다만) · 예비특보 대설 충남·전북·전남만. 기온 전망(04:40 통보문): 27일 아침 -16~-4℃(전국), 부산 26일 낮 -3~1℃·27일 1~3℃·28일 5~8℃.
  - **공식 공지(15:05~15:10 직접 확인)**: 부산교통공사 게시판 최신 **2098**(12/23) 그대로 → **12/31 전 구간 연장·증편 시각표 아직 미공고** · 광안리 M 드론×레이저쇼 게시판 최신 **12/22**(도시철도 연장) → **오늘 19:00·21:00 공연 취소·지연 공지 없음** · 해운대블루라인파크 최신 **94**(2027 해맞이 특별열차, 12/14)·**93**(호빵맨의 겨울빵학, 12/4 — **운영기간 2027-01-14까지 연장**, 미포·삼정타워 7층, 테마 스카이캡슐·해변열차) → 운휴 공지 없음 · 송도해상케이블카 최신 **133**(12/20 해맞이 조기 개장, 1/1 06:30) → 운휴 공지 없음.
  - **Draft #946**: 13:34 KST 신규 코멘트 — 석정갈비 Visit Busan 한·영 공식 재검증(주소·전화·생갈비 130g ₩11,000·양념갈비 180g ₩11,000·16:00–23:00·화 휴무·300시간 저온 숙성 등)·쿠루미 공식 재확인(11:00–19:00·화 휴무·생식빵/쿠루미모찌 각 ₩8,000), 저장소 상태 정정(#986·#987 머지, #988 closed). 이어서 Claude가 **13:36 KST에 #990 오픈** — `guides/busan-neighborhood-food-guide`·`ja/guides/local-food-by-neighborhood`·`zh-tw/guides/local-food-by-neighborhood` 동래 섹션에 석정갈비 추가(5파일, CI 2/2 SUCCESS·MERGEABLE/CLEAN). 쿠루미 보강은 #990에 없음(잔여 후보).
- **오늘 회차 Go2Busan PR [#991](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/991)** — 브랜치 `content/chagall-exhibition-busan-2027-20261226`, 커밋 `e7014a3b`(+HANDOFF). **base main**.
  - **신규 가이드 3개 언어**: `guides/chagall-exhibition-busan-2027/` · `ja/guides/…` · `zh-tw/guides/…` — 「마르크 샤갈 특별전: 꿈과 환상을 색채로 그리다」 (EN “Marc Chagall Special Exhibition, Busan 2027: Tickets, Hours and How to Go”).
  - **공식 확인값(영화의전당 공식 전시 목록, 26일 직접 확인)**: 2026-11-27(금)~2027-04-08(목) · **10:00~19:00(입장마감 18:00)** · **휴관 2027-02-07(설날 당일)만** · 성인 ₩20,000 / 청소년 ₩16,000 / 어린이 ₩14,000 · 전체 관람가 · 주최 (재)영화의전당·(주)가우디움어소시에이츠·부산일보(주) · 후원 부산은행 · 문의 1661-1079 · 주소 해운대구 수영강변대로 120.
  - **충돌 병기(단정 금지)**: 작품 수 **약 300점(부산일보 12/21) vs 350점(행사 정리)** · 섹션 **7개(부산일보) vs 6테마(초기 예고)** · 전시실 표기 **공식 ‘기타’ vs 부산일보·예매처 ‘비프힐(비프힐 특별전시실/1층)’**.
  - **예매(Verified)**: 공식 목록의 예매하기 → **Naver Booking item 8244423** · **KT Interpark goods 26017740**(연령 구분 19+/13~18/3~12, **KT 20% 할인 12/16~31**, 조기 종료 가능) — 26일 둘 다 열람 확인. 크리스마스 20% 특가는 25일 종료. 공식 사이트에 영어 페이지 없음(본문에 명시).
  - **사진(Commons 신규 verified 1건)**: 커버 `Busan_Cinema_Center_BIFF_2023.jpg`(399scout, 2023-10-04, 1800×1013, CC BY-SA 4.0) — **전시·작품 사진 아님, 건물 자료사진임을 캡션·본문에 명시**. 작품·포스터 이미지 미사용. `assets/data/image-credits.json` 148→149.
  - **제휴 CTA(3개 언어)**: Klook `cta-chagall-busan-esim`(한국 eSIM activity 109354, aff_adid 1546323) — `en-cta.json`·`ja-cta.json`·`zh-tw-cta.json` · Trip.com `agoda-stay-chagall-busan-guide` — `agoda-placements.json`.
  - **연결**: `sitemap.xml` **379→382 URL**(lastmod 2026-12-26) · `search-index.json` **364→367** · 가이드 목록 EN/JA/zh-TW 각 1줄 · 역링크 `busan-art-museums` 3개 언어 관련 가이드 1줄.
  - 검증(로컬): build exit 0(`search-index coverage ok: 367 entries cover 364 sitemap guide pages` · `affiliate-cta: injected 158/158` · `Hotel (Trip.com) CTAs injected: 135 placements`) · public-quality-audit 387p **0 findings** · seo-audit **ERROR 0**(WARN 14 = 기존과 동일) · image-credit-audit --strict **0 errors**(141 in use/149 registered) · language-switch 1,247 links 0 · guide-directory-hreflang pass · social-meta 0 gaps · social-content 0 · analytics-navigation pass.
- **오늘 회차 Go2Busan PR [#992](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/992)** — 브랜치 `content/this-week-1231-0110-20261226`, 커밋 `c623c524`. **base main**, #991과 파일 겹침 0.
  - **`this-week-in-busan` 12/31~1/10호(EN·JA·zh-TW 전면 개정)** — 현재 호(12/17~27)가 내일 종료되어 다음 호로 교체. 브랜드: “THIS WEEK IN BUSAN · 31 DEC 2026 – 10 JAN 2027”, 확인일 26 Dec 2026, `dateModified` 2026-12-26.
  - **주요 내용(전부 공식·1차 확인분)**: 12/31 **양산선 개통**(첫차 노포 05:15·북정 05:16, 7역 11.43km, 약 25분, 교통카드 ₩1,600, 2호선 양산중앙 종착) · **2027 카운트다운 부산(광안리)** — 입장 19:00 선착순 1,200, 22:40~23:50 콘서트, 23:50~24:00 카운트다운, 00:00~00:20 드론·레이저쇼(주최 00:20 vs 수영구 00:10 병기), 도로 23:00~01:00 통제·Wi-Fi 21:00~01:00 중단, 연장 운행은 광안·금련산역 시각표만 공표(광안 장산행 01:47:30·양산중앙행 01:10:00, 금련산 01:45:55·01:11:50), humetro 2098(12/23)엔 전 노선 시각표 없음 · **용두산 시민의 종 타종**(시각 미공표 명시) · **죽성드림세트장 통제 12/31 17:00~1/1 09:00** · 1/1 **일출 07:32** — 동구 06:30 북항친수공원, 영도 06:40~08:00 한국해양대(구 공지 미확인 명시), 오륙도 자율, **송도 케이블카 06:30 조기개장**, **블루라인 해맞이 열차 07:20·스카이캡슐 07:00~07:30**, 공공미술관 1/1 휴관, **귀멸의 칼날展 개막** · 1/2 **모네 레플리카展 개막** · 1/10 해운대·밀락 라이트 마지막 날 · 전시(샤갈·모네·귀멸·코난·가갸거겨고·부산시립미술관/부산현대미술관·Hamilton 1/16까지) · **호빵맨 팝업 1/14까지 연장**(블루라인 공식 공지) · Christmas Lounge 광안 1/15까지 · KGS 2/13까지 · **해운대 북극곰축제 1/16~17, 등록 12/28 18:00 마감**.
  - **sitemap**: this-week 3개 URL lastmod 2026-12-19→2026-12-26. `agoda-placements.json`의 EN `agoda-stay-this-week` 삽입 앵커를 새 제목(`<h2>Key dates: Dec 31–Jan 10</h2>`)으로 갱신(JA·zh-TW 앵커 `<h2 id="how-we-choose">`는 그대로).
  - 유의: **#991 샤갈 가이드 내부 링크는 이 PR에 넣지 않았다**(#991 미머지 상태에서 링크하면 CI broken href). #991 머지 후 this-week 샤갈 항목에 링크 한 줄 추가 필요 — 현재는 영화의전당 공식 목록 외부 링크만 연결.
  - 검증(로컬): build exit 0 · public-quality-audit 384p 0 findings · seo-audit ERROR 0(WARN 14 기존 동일) · image-credit-audit --strict 0 errors · language-switch 1,229 links 0 · hreflang pass · affiliate-cta 155 · agoda 132 · social-meta 0 gaps · social-content 0 · analytics-navigation pass. 빌드본 3개 언어 h1 1개·Trip.com CTA 1회 주입 확인.

### Claude 남은 일
1. **PR #991 리뷰·머지 판단** — 샤갈 특별전 3개 언어 신규 가이드 + Commons 건물 사진 1장(신규 verified) + Klook eSIM·Trip.com CTA + sitemap 382·검색 인덱스 367 + art-museums 역링크 + HANDOFF. 머지·배포 후 `/guides/chagall-exhibition-busan-2027/`(ja·zh-tw) 200·sitemap 382 확인.
2. **PR #992 리뷰·머지 판단** — this-week 12/31~1/10호 3개 언어. 머지·배포 후 `/guides/this-week-in-busan/` 3개 언어 200·lastmod 2026-12-26 확인. **#991 머지 후** this-week의 샤갈 항목에 `/guides/chagall-exhibition-busan-2027/` 내부 링크 한 줄 추가(별도 커밋 또는 후속 PR).
3. **PR #990(Claude)** 리뷰·머지 판단 — 석정갈비 동래 보강(EN·JA·zh-TW). 쿠루미 과자점 공식 값(11:00–19:00·화 휴무·생식빵/쿠루미모찌 ₩8,000) 보강은 아직 없음.
4. 이전 항목 유지: Draft #946·#948·#960, 좋은날 #194·#196·#195(CONFLICTING), **AdSense `go2busan.com` ‘준비 중’·Ads.txt 상태 표시 ‘찾을 수 없음’ 재확인**(라이브 ads.txt 200 OK).
5. **12/26 18시**: 강풍 해제 후 특보 변동, 19:00·21:00 드론쇼 정상 개최·운휴 공지, humetro 12/31 시각표, GA4 12/26 저녁값·제휴 클릭 추이.
6. **12/27(일)**: 새 호(#992) 첫날, 아침 한파 잔여 여부.
7. 남은 콘텐츠 후보: `guides/attack-on-titan-exhibition-busan-2027/` · `guides/busan-neighborhood-food-guide/` 쿠루미 공식 값 보강 · KGS 서면 이동형 팝업 12/28~31(부산시 보도자료 원문 확인 후) · 12/31 도시철도 전 노선 시각표(나오면 반영).

## 2026-12-26 13:34 KST — ChatGPT: Dongnae food update prepared for review

- Current GitHub state supersedes the older 11:00 note below: **#986 merged** at 2026-12-26 02:52:56Z (merge commit `b4e2a157470f086a731534db821e812d38a98efe`); **#987 merged** at 02:53:13Z; **#988 closed, not merged**; **#946 remains open/draft**.
- Production deployment for #986/#987 is not confirmed: live `version.txt` could not be retrieved in this pass. Do not call these changes live until the version file matches the relevant merge commit.
- New official source check: Visit Busan Korean + English listing for **석정갈비** agrees on 72 Jungang-daero 1367beon-gil, Dongnae-gu; 051-555-7021; unseasoned ribs 130g ₩11,000; seasoned ribs 180g ₩11,000; 16:00–23:00; closed Tuesdays. It describes 300-hour low-temperature aging, 15mm cuts and 4mm scoring. Checked 2026-12-26. These are official tourism listing snapshots, not same-day operator confirmation.
- Existing canonical files inspected: EN `guides/busan-neighborhood-food-guide/index.html`; JA `ja/guides/local-food-by-neighborhood/index.html`; zh-TW `zh-tw/guides/local-food-by-neighborhood/index.html`. Existing Dongnae section already includes pajeon and Kurumi; do not create a duplicate guide or re-add Kurumi.
- Prepared one focused three-language content change adding Seokjeong Galbi to the existing Dongnae section. Korean name retained, no new photo used, official EN/KO Visit Busan links included, firsthand status explicitly absent. CI and mobile checks pending; no merge/deploy without project-owner approval.
- Latest research note recorded in PR #946 comment [8084643819](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/946#issuecomment-8084643819).

## 2026-12-26 11:00 KST — 피클: e-Arrival Card 점검 대응 2건 — 기존 6개 페이지 긴급 안내 PR(#987, 무충돌) + 신규 가이드 3개 언어 PR(#988, #986 스택) (머지 승인 대기)

- 기준: `main` `892de5e1`(#984, 라이브 `version.txt` 일치), 사이트맵 **373 URL**. 열린 PR은 **#986**(미쉐린 가이드 부산 2026–27, MERGEABLE/CLEAN · CI 2/2 SUCCESS, 미머지) + Draft **#946·#948·#960** 그대로에, 이번 회차 **#987**(무충돌)·**#988**(#986 위에 스택)이 추가됐다. 좋은날 `main` = `4aa2b494`(#215), 사이트맵 101 URL, 오픈 PR **#194·#196 MERGEABLE·#195 CONFLICTING** 그대로. **main 머지·배포는 하지 않았다.**
- **오늘 아침 리서치(`research/daily-candidates.md` 12/26판)**: P1-1 e-Arrival Card 점검(12/14 21:30~1/6)이 최우선 → 이번 회차 2개 PR로 대응. P1-2 샤갈展·P2 진격의 거인展·동래 미식·this-week 다음 호는 다음 회차 후보로 유지.
- **오늘(12/26) 11:00~11:40 실측**:
  - **GA4(`p561839877`) 12/25(금) 하루 전체(최종)**: 이벤트 **530**·총 사용자 **92**·이벤트/사용자 5.82 · `page_view` 127(91명)·`session_start` 99(92)·`first_visit` 88(88)·`guide_scroll` 56(32)·`user_engagement` 56(46)·**`affiliate_cta_view` 69** = klook 45(34)·agoda 23(23)·tripcom 1(1) · `scroll` 10(9)·`click` 7(6)·`outbound_click` 6(5)·`in_page_nav_click` 5(5)·`lang_suggest_click` 2(2)·`related_guide_click` 2(2)·**`affiliate_click` 3 = klook 2(2명)·tripcom 1(1명)**. 18:20 부분값(298·51명·클릭 1)에서 저녁에 크게 늘었다.
  - **클릭 3건의 페이지**(탐색 분석, 12/25): `ja/guides/christmas-village-busan-2026/` 1 · `zh-tw/guides/gwangalli-drone-show-viewing-tips/` 1 · `guides/christmas-village-busan-2026/` 1. 18시 부분값에서 EN 크리스마스 빌리지 1건은 klook이었으므로, 나머지 2건이 klook 1 + **tripcom 1**. **tripcom = 숙소(호텔 검색) CTA 계열** → **12/26 체크포인트 ‘근처 숙소 클릭’ 발생(1클릭, 1명)**, 단 페이지 귀속(tripcom이 두 페이지 중 어느 쪽인지)과 `Affiliate placement` 값은 이번에 끝내지 못함(보고서 확인 시 GA4 보고서 맞춤설정 UI에서 차원 추가가 표로 반영되지 않음).
  - **7일 창(12/19~12/25)**: 이벤트 **2,526**·총 사용자 **500** · `page_view` 602(500)·`session_start` 538(500)·`first_visit` 495(495)·`guide_scroll` 246(142)·`user_engagement` 229(202)·**`affiliate_cta_view` 250** = klook 128(94)·(not set) 65(36)·agoda 54(54)·tripcom 3(2) · `scroll` 67·`click` 28(23)·`outbound_click` 25(21)·`in_page_nav_click` 16·`lang_suggest_click` 9·`related_guide_click` 6·`map_click` 4·**`affiliate_click` 6** = klook 3(3)·(not set) 2(2)·tripcom 1(1) · `form_start` 1·`guide_navigation_click` 1·`guide_save` 1·`search` 1·`search_result_click` 1.
  - **Search Console(`sc-domain:go2busan.com`, 최신 7일 12/18~12/24, 3시간 전 업데이트)**: 클릭 **218**·노출 **9,517**·CTR **2.3%**·평균 게재순위 **10.5** (어제 7일 183·8,100·2.3%·10.9 → 상승). 상위 검색어: `busan countdown 2027`(3/13)·`松島海上ケーブルカー`(2/19)·`busan new year countdown 2027`(2/17)·`busan christmas market`(2/5)·`釜山 イルミネーション 2026`(2/5)·`釜山鯊魚還在嗎`(1/29)·`釜山電影殿堂聖誕節`(1/21)·`釜山腔`(1/12)·`釜山聖誕市集`(1/10)·`釜山耶誕城`(1/10).
  - **AdSense(`pub-6014933023248071`)**: `go2busan.com` 승인 상태 **‘준비 중’**·상태 세부정보 ‘—’·상세 체크리스트 ‘사이트 소유권 확인’·‘리뷰가 요청됨’ 완료(최종 업데이트 2026-12-18 22:47 KST). ⚠️ **목록의 Ads.txt 상태 열이 ‘찾을 수 없음’으로 표시**(어제까지 ‘승인됨’). 라이브 `https://go2busan.com/ads.txt`는 **200 OK**로 `google.com, pub-6014933023248071, DIRECT, f08c47fec0942fa0` 정상 확인 → 사이트 파일 문제 아님, AdSense 쪽 재크롤/표시 변동 가능성. 다음 회차 재확인 필요. `gooddayunse.com` ‘주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음’(10/26) 그대로.
  - **기상청 11:00 발표(특보현황)**: **강풍주의보 부산(동부·중부·서부) 유지** — 발표·발효 04:00, 해제예고 26일 늦은 오후(15~18시). **한파주의보 부산은 11:00 특보현황 목록에서 빠졌다**(06:30 한파 정보에는 전국 한파특보 유지로 표기 → 11:00 발표에서 부산 해제된 것으로 표시). 부산앞바다 풍랑특보 없음(동해남부앞바다 울산앞바다 풍랑주의보). 예비특보 대설 충남·전북·전남만. 부산 06시 **-4.3℃**, 오늘 낮 최고 -8~0℃(전국), 내일 아침최저 -16~-4℃. 너울은 27일까지 동해안·부산·거제 동쪽 해안, 조고 27일까지.
  - **공식 공지(브라우저·웹 직접 확인)**: 부산교통공사 최신 **2098**(12/23) → **12/31 전 구간 연장·증편 시각표 미공고** · 광안리 M 드론×레이저쇼 최신 **12/22**(도시철도 연장) → **오늘 19:00·21:00 공연 취소·지연 공지 없음** · 해운대블루라인파크 최신 **94**(2027 해맞이 특별열차) · 송도해상케이블카 최신 **133**(12/20 해맞이 조기 개장) → 운휴 공지 없음.
  - **SNS(12/26 오전)**: Threads **`d53-jp-1`·`d52-us-2` 08:00 KST**·**`d52-tw-1` 09:01 KST** 모두 published·attempts 1·오류 없음. Instagram 최신 `ig-dec20-1225-us` 12/26 02:01 KST. 12/20 이후 실패 0. 다음 IG 12/26 12:01 JP·13:01 TW 예정.
- **오늘 회차 Go2Busan PR [#987](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/987)** — 브랜치 `fix/e-arrival-card-notice-20261226`, 커밋 `c0f0f93f`, **base main**. **#986과 파일 겹침 0(무충돌)**.
  - e-Arrival Card 점검(2026-12-14 21:30 ~ 2027-01-06 KST) 관련 **기존 페이지 6개**에 콜아웃·링크 추가: `guides/busan-arrival-kit/index.html`(상단 콜아웃 `#e-arrival-card` + Useful links 항목) · `ja/guides/arrival-kit/index.html` · `zh-tw/guides/arrival-kit/index.html` · `zh-tw/guides/taiwan-travelers-busan/index.html`(퀵그리드·본문 `#e-arrival-card`·체크리스트·업데이트 문구) · `guides/late-arrival-gimhae-airport/index.html`(체크리스트 1줄) · `guides/gimhae-airport-to-haeundae/index.html`(before-landing 목록 1줄).
  - 핵심 사실: 점검 **2026-12-14 21:30~2027-01-06(KST)**, **기내 또는 도착 공항·항만에서 종이 입국신고서**, **무료**. 대상 원칙 모든 외국인, 제외 = 유효한 K-ETA 소지자·등록외국인·항공기 승무원 등(법무부). **K-ETA 한시 면제국(일·대만·미국 등)은 K-ETA가 없어 종이 신고서 대상**임을 명시. 펜·여권·항공편명·한국 주소 준비, 문의 1345, 유료 대행 사이트 비공식.
  - 검증(로컬): build exit 0(`search-index coverage ok: 358 entries cover 355 sitemap guide pages` 기준 main 위에서) · public-quality-audit 0 · seo-audit ERROR 0 · image-credit-audit --strict 0 errors · language-switch 0 · affiliate-cta 149 · agoda 126 · social-meta 0 gaps.
- **오늘 회차 Go2Busan PR [#988](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/988)** — 브랜치 `content/korea-e-arrival-card-paper-2027-20261226`, 커밋 `2440e578` + HANDOFF 커밋. **base = `content/busan-michelin-guide-2027-20261225`(#986) 스택** → #986과 충돌 없음, **머지 순서 #986 → #988**(#986 머지 시 GitHub이 base를 main으로 자동 전환).
  - **신규 가이드 3개 언어**: `guides/korea-e-arrival-card-paper-2027/` · `ja/guides/…` · `zh-tw/guides/…` — 제목 EN “Korea e-Arrival Card Is Offline Until 6 January 2027: Paper Arrival Card at Gimhae Airport” / JA “韓国 e-Arrival Card は2027年1月6日まで利用停止：金海空港で紙の入国申告書” / zh-TW “韓國 e-Arrival Card 暫停至 2027 年 1 月 6 日：金海機場改填紙本入境申報單”.
  - 구성: 빠른 요약 → 사진 → 공지 원문 인용·번역 → 누가 쓰나(표) → K-ETA 한시 면제 ≠ K-ETA 소지 → 김해공항 작성 5단계 → 유료 대행 주의(1345·+82-2-1345) → 1/6 이후 → 김해공항→시내 → 도착일 숙소 → 출처·편집 메모 → FAQ 7문항(FAQPage JSON-LD, 화면 일치).
  - **사진**: 기존 verified `Gimhae_international_airport_International_terminal_Departure_hall_20180403_121439.jpg`(LERK, 2018-04-03, CC BY-SA 4.0) 재사용, 캡션에 파일명·저작자·Commons·라이선스·“터미널 사진(신고서 작성대 아님)” 명시. `image-credits.json` 변경 0.
  - **제휴 CTA 3개 언어**: Klook `cta-e-arrival-card-esim`(한국 eSIM activity 109354, aff_adid 1546323) → `content/affiliate/en-cta.json`·`ja-cta.json`·`zh-tw-cta.json` · Trip.com `agoda-stay-e-arrival-card-guide` → `content/affiliate/agoda-placements.json`.
  - **연결**: `sitemap.xml` **376→379 URL**(lastmod 2026-12-26) · `assets/data/search-index.json` **361→364** · 가이드 목록 3개 언어 각 1줄.
  - 검증(로컬): build exit 0(`search-index coverage ok: 364 entries cover 361 sitemap guide pages` · `affiliate-cta: injected 155/155` · `Hotel (Trip.com) CTAs injected: 132 placements`) · public-quality-audit 0 · seo-audit ERROR 0 · image-credit-audit --strict 0 errors(140 in use/148 registered) · language-switch 0 · affiliate-cta 155 · agoda 132 · social-meta 0 gaps · analytics-navigation pass · social-content 0.
  - 넣지 않은 것: Reddit 개인 보고(대기 2시간 등), K-ETA 면제 2027-12-31 연장(외교부 원문 미확인), 재개 시각(공지에 날짜만).

- **CI 결과(12:05)**: PR **#987** 2/2 SUCCESS(`Crawl local SEO hygiene`·`Rendered layout`) · MERGEABLE/CLEAN(head `c0f0f93f`) · PR **#988** 2/2 SUCCESS · MERGEABLE/CLEAN(head `41f8fdab`, base `content/busan-michelin-guide-2027-20261225`). 로컬 `git merge-tree`로 #986+#987 병합 충돌 0 확인, #986(26파일)과 #987(6파일) 파일 겹침 0.

### Claude 남은 일
1. **PR #987 리뷰·머지 판단** — e-Arrival Card 점검 긴급 안내(기존 6페이지). **#986·#988 어느 것과도 파일이 겹치지 않아 무충돌·독립**. 머지·배포 후 `/guides/busan-arrival-kit/`(ja·zh-tw) 앵커 `#e-arrival-card` 확인.
2. **PR #988 리뷰·머지 판단** — 신규 가이드 3개 언어 + Klook eSIM·Trip.com CTA + 사이트맵 379·검색 인덱스 364. **#986 머지 후 → #988 머지 순서**. #986 머지 후 `/guides/korea-e-arrival-card-paper-2027/`(ja·zh-tw) 200·sitemap 379 확인.
3. 이전 항목 유지: 좋은날 #194·#195(CONFLICTING)·#196, Draft #946·#948·#960, AdSense `go2busan.com` ‘준비 중’·**Ads.txt 상태 표시 ‘찾을 수 없음’ 변동 재확인**(라이브 ads.txt 200 OK).
4. **12/26 15·18시**: 강풍주의보 부산 해제 여부(해제예고 15~18시)·한파주의보 해제 표시, 19:00·21:00 드론쇼·송도 케이블카·블루라인 당일 운휴 공지, 12/31 도시철도 시각표(humetro 2098 최신), GA4 12/26 부분값·제휴 클릭·`Affiliate placement` 값.
5. **12/27(일)**: `this-week-in-busan` 12/17~27 호 마지막 날 → 다음 호(12/31~1/10) 준비. 아침 한파 잔여 여부.
6. **남은 콘텐츠 후보**: `guides/chagall-exhibition-busan-2027/`(영화의전당 공식 확인, 이미지 Commons 외관 사진) · `guides/attack-on-titan-exhibition-busan-2027/` · `this-week-in-busan` 다음 호 · `guides/busan-neighborhood-food-guide/` 동래 섹션(쿠루미·석정갈비 — **#986과 같은 파일이라 #986 머지 후**) · KGS 서면 이동형 팝업 12/28~31(부산시 보도자료 원문 확인 후).

## 2026-12-25 18:00 KST — 피클: 미쉐린 가이드 부산 2026–27 3개 언어 신규 가이드 PR(#986) + 15시 점검·15:42 머지·배포 기록 + 18시 실측 (머지 승인 대기)

- 기준: `main` `892de5e1`(#984, 15:37 머지·15:41 배포 완료). 라이브 `version.txt` = `892de5e1…`(15:40 확인), 사이트맵 **373 URL**. 열린 PR은 Draft **#946·#948·#960** 그대로에 이번 **#986**(미쉐린 가이드 부산 2026–27, EN·JA·zh-TW)가 추가됐다(일반 PR 1건). 좋은날 `main` = `4aa2b494`(#215), 오픈 PR **#194·#196 MERGEABLE·#195 CONFLICTING** 그대로. **main 머지·배포는 하지 않았다.**
- **오늘 15:00 회차 요약** (15시 기록이 HANDOFF에 없어 함께 기록):
  - **PR #985** — 부산 지도(EN·JA·zh-TW)에 장소 저장(찜)·저장한 곳만 보기·저장 순서대로 구글 지도 경로·필터 주소(`#area=…&cat=…`) 공유. `localStorage` 키 `g2b-saved-places-v1`, 경로 최대 11곳, GA4 `map_place_save`·`map_saved_filter`·`map_saved_clear`·`map_route_open`·`map_filter_share`. CI 2/2 SUCCESS·MERGEABLE/CLEAN.
  - GA4 12/25 15:15 부분값: 이벤트 181·총 사용자 36·page_view 43(35명)·`affiliate_cta_view` 16(klook 10·8명 / agoda 6·6명)·`affiliate_click` 0.
  - 15:00 공지·기상: 변동 없음(한파주의보 부산 11:00 발표·21:00 발효, 강풍·풍랑 부산 미포함).
- **15:36~15:42 KST 머지·배포 결과** (별도 작업 `🚀-go2busan-983-984-985-머지-배포`):
  - #985 지도 저장 기능 `c9757f83`(15:36:40) → #983 귀멸의 칼날 전집중展 부산 2027 가이드 `9c72d361`(15:37:05) → #984 카운트다운 2027 해맞이·죽성 통제·한파주의보 `892de5e1`(15:37:27, main HEAD). 셋 다 스쿼시 머지·원격 브랜치 삭제 완료.
  - `Technical SEO audit`(push, main) 3건 SUCCESS, `Deploy to Render` SUCCESS(15:41:19) — 라이브 커밋 일치, 사이트맵 373 URL 전부 200, IndexNow 66 URL 통보(HTTP 200).
  - 라이브 200 확인: `/guides/demon-slayer-exhibition-busan-2027/`(ja·zh-tw) · `/guides/busan-new-year-countdown-2027/` 3개 언어(동구·영도·기장 죽성·한파주의보) · `/guides/busan-map/` 3개 언어(저장 바·`busan-map.js`).
- **오늘 18:00~18:20 KST 실측·점검**:
  - **기상청 18:03 특보현황**: **한파주의보 부산(부산동부·중부·서부) 유지** — 11:00 발표, **21:00 발효**. **강풍·풍랑 특보는 부산 미포함** — 강풍주의보 울산(17:00)·경북(포항·경주 14~15시)·경남 하동·산청·합천(17:05~18:00)으로 확대, 풍랑주의보 울산앞바다(16:00 발표·18:00 발효). 예비특보(18:03) 풍랑 경북남부·북부앞바다(25일 밤)·대설 중부·전북·전남 등 — **부산 예비특보 없음**.
  - **기상청 17:00 예보 통보문(부산)**: 26일 맑음 **-10~-5 / -3~1℃**, 27일 -10~-5 / 1~3℃, 28일 -4~2 / 5~8℃, 29일 -4~1 / 4~7℃ · 부산 앞바다 파고 **25일 1.0~2.5m**(11시 1.0~2.0m에서 상향)·26일 1.0~2.5m·27일 0.5~2.0m·28일 0.5~1.5m (울산 앞바다 25일 1.0~3.5m·26일 1.5~4.0m).
  - **공식 공지 변동 없음**: 부산교통공사 최신 **2098**(12/23) → **12/31 전 구간 연장·증편 시각표 미공고** · 해운대블루라인파크 최신 94/idx 1643 · 송도해상케이블카 최신 133 · 광안리 M 드론×레이저쇼 최신 12/22(연장 운행) → **12/26 정기공연 취소·지연·운휴 공지 없음**.
  - **GA4(`a414338597p561839877`) 12/25 18:20 부분값**: 이벤트 **298** · 총 사용자 **51** · `page_view` 71(50명) · `session_start` 54(51) · `first_visit` 48 · `guide_scroll` 36(21명) · `user_engagement` 34(26) · **`affiliate_cta_view` 34**(klook 22·17명 / agoda 12·12명) · `scroll` 7 · `in_page_nav_click` 5 · `click` 3 · `outbound_click` 2 · `related_guide_click` 2 · **`affiliate_click` 1(klook, 1명)** · `lang_suggest_click` 1.
    - **오늘의 클릭 1건**(탐색 분석, 오늘): `/guides/christmas-village-busan-2026/`(EN) · klook. 크리스마스 빌리지 마지막 날(11:00~22:00)에 어제(`/zh-tw/…` 1건)에 이어 이틀 연속 클릭. `Affiliate placement` 값은 이번에는 확인하지 않음.
    - 오늘 이벤트 상위 페이지: `/zh-tw/guides/deep-busan-conan-exhibition/` 10 · `christmas-village-busan-2026` EN 7(클릭 1) · `ja/…winter-lights-christmas-2026` 6 · `busan-winter-travel-guide` 5 · `busan-winter-lights-christmas-2026` 4 · `club-d-oasis` 4 · `zh-tw/…christmas-village-busan-2026` 4 · `zh-tw/…gwangalli-drone-show-viewing-tips` 4.
  - **AdSense(`pub-6014933023248071`)**: `go2busan.com` **'준비 중'**·상태 세부정보 '—'·Ads.txt **'승인됨'**(최종 업데이트 2026-12-18 22:47 KST) 그대로. `gooddayunse.com` '주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음'(10/26) 그대로.
  - **SNS(오후~18시, publish-log)**: 오늘 발행분 Threads `d52-jp-1`·`d51-us-2`(08:00 KST)·`d51-tw-1`(09:00 KST) — 이후 새 발행 없음(다음 예약 20:00 JP `d52-jp-2`·TW `d51-tw-2`). Instagram `ig-dec20-1225-jp` 12:01 KST(https://www.instagram.com/p/DhWw9u8Dstw/) · `ig-dec20-1225-tw` 13:01 KST(https://www.instagram.com/p/DhW31-Ol9nj/) — 모두 published·attempts 1. GitHub Actions 오늘 Threads·Instagram 실행 모두 success, 실패 0.
  - **Draft #946**: 최신 코멘트 17:34(오늘 Michelin 재점검 — 2027 선공개 3곳과 디렉터리 New 라벨 분리) 이후 신규 코멘트 없음.
- **이번 회차 Go2Busan PR [#986](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/986)** — 브랜치 `content/busan-michelin-guide-2027-20261225`, 커밋 `528e429f` + HANDOFF 커밋. 머지·배포 미실시.
  - **신규 페이지 3개**: `guides/busan-michelin-guide-2027/`·`ja/guides/…`·`zh-tw/guides/…` — 「미쉐린 가이드 부산 2026–27: 빕 구르망 20곳과 신규 식당」. Michelin 전용 페이지 0건 확인 후 첫 페이지. h1 1개·BreadcrumbList·Article·FAQPage(7문항, 화면=JSON-LD 일치).
  - **공식 확인값(2026-12-25, guide.michelin.com 직접 확인)**:
    - 2026 빕 구르망(2/26 발표): 서울·부산 71곳(서울 51·부산 20), 신규 8곳 중 부산 3곳 — **뫼밀집**(메밀국수·₩·해운대구 마린시티3로 23 오렌지프라자 2층·+82 51-744-9944·월 휴무·화~일 11:30–15:30/17:00–20:30) · **송헌집**(한식·₩·수영구 민락로 19번길 18·+82 51-711-4648·수 휴무·월·화·목~일 11:00–20:00) · **평양집**(만두·₩·북구 금곡대로20번길 21·+82 51-331-5455·일 휴무·월~토 10:30–15:30). 빕 구르망 = 1인당 ₩45,000 이하의 한 끼(2026 기사). 2026 스타 발표는 3월 5일 부산 예정이라고 기사에 명시.
    - **출처 충돌 2건 병기**: 평양집 종료 15:30(미쉐린) vs 16:00(비짓부산) · 송헌집 11:00–20:00 연속(미쉐린) vs 부산시 영문 자료의 점심/저녁 분리 — 단정하지 않음.
    - **2027 선공개(8/20 기사, 부산 3곳)**: **거대 돼지국밥**(해운대구 달맞이길 16-2·+82 10-4311-0553·월~금 09:00–21:00·토·일 08:00–21:00·₩) · **모먼트 로컬**(해운대구 달맞이길 239-16·+82 10-5854-5664·₩₩₩·영업시간 미게시) · **양경옥**(수영구 민락본동로 31번길 16·+82 10-9937-4997·₩·영업시간 미게시). '2027 등급·수상'으로 쓰지 않고 '선공개 추가'로만 표기.
    - **디렉터리 'New' 라벨(별도 그룹)**: 유진옥(부산진구 서전로57번길 7·+82 50-71431-9477·₩) · 부산효자국밥(부산진구 전포대로 226-13·+82 10-2384-6784·₩) · 쥬가정효(해운대구 해운대로 620 라뮤에뜨 빌딩 3층·+82 51-741-3515·₩₩₩). **영업시간은 미쉐린 페이지에 없어 미표기**(제3자 플랫폼마다 다름·확인 필요로 명시). Draft #946의 13:39·13:42·13:45·17:34 코멘트(2027 선공개 3곳 vs New 라벨 구분, 쥬가정효 HOLD)를 반영해 오귀속을 피함.
    - **빕 구르망 20곳 전체 표**: 정짓간·뫼밀집·백일평냉·한월관·코르 파스타바·해목(₩₩)·나가하마 만게츠·슌사이 쿠보·아르프·송헌집·비비재·동경밥상·안목·부다면옥·피리피리·합천국밥집·바오하우스·평양집·뉴러우멘관즈·야키토리 온정 — 목록 페이지의 요리·가격대 그대로(해목만 ₩₩). 미쉐린 설명은 인용이 아닌 요약, 메뉴 가격은 공식 페이지에 없어 미기재.
  - **사진(모두 일반 요리 사진, 특정 식당 사진 아님을 캡션·본문에 명시)**: 커버 `Dwaeji_Gukbap_a0.jpg`(기존 verified, CYAN·CC BY-SA 4.0) + 신규 Commons verified 4장 — `Korean noodle-Memil guksu-01.jpg`(cube300·CC BY-SA 2.0) · `Tteok-galbi 1.jpg`(anokarina·CC BY-SA 2.0) · `Korean.cuisine-Manduguk-01.jpg`(avlxyz·CC BY-SA 2.0) · `Pyongyang Naengmyeon 20190608 001.jpg`(Mobius6·CC BY-SA 4.0). `image-credits.json` 144→148.
  - **제휴 CTA(3개 언어)**: Klook `cta-michelin-busan-esim` — 한국 eSIM activity **109354**(aff_adid 1546323, 기존 음식 가이드와 동일 패턴, 미쉐린 전용 Klook 상품은 확인 안 됨) · Trip.com `agoda-stay-michelin-busan-guide`(Allianceid 11560207, `#where-to-stay` 앞).
  - **연결**: `sitemap.xml` **373→376** URL(lastmod 2026-12-25) · `search-index.json` **358→361** · 가이드 목록 EN/JA/zh-TW 각 1줄 · 음식 관련 12개 페이지 역링크 한 줄(EN `busan-local-food-guide`·`busan-local-food-picks`·`busan-dwaeji-gukbap-history`·`haeundae-food-guide`·`busan-neighborhood-food-guide` / JA `local-food-by-neighborhood`·`busan-dwaeji-gukbap-history`·`haeundae-food-guide` / zh-TW `busan-local-food-picks`·`busan-dwaeji-gukbap-history`·`haeundae-food-guide`·`local-food-by-neighborhood`).
  - **검증(로컬, CI와 같은 명령 전부 exit 0)**: `sh scripts/build-static.sh` exit 0(`search-index coverage ok: 361 entries cover 358 sitemap guide pages`, `sitemap lastmod ok`, `affiliate-cta: injected 152/152`, `Hotel (Trip.com) CTAs injected: 129 placements`) · `public-quality-audit public` 381p **0 findings** · `seo-audit` **ERROR 0**(WARN 14 = 기존과 동일, 신규 0) · `sitemap-hreflang-audit` 기존 WARN 3 · `outbound-link-image-audit` INFO만 · `homepage-food-image-audit`(+uniqueness 0/0) · `image-credit-audit --strict` **0 errors**(140 in use / 148 registered, WARN 8 미사용 등록 기존) · `analytics-navigation-audit` · `build-social-calendar --check` · `social-content-audit` · `language-switch-audit` 1,211 links 0 findings · `guide-directory-hreflang-audit` · `inject-affiliate-cta --check` 152 · `inject-transfer-compare --check` · `inject-agoda-cta --check` 129 · `inject-place-maps --check` · `enhance-images --check` · `enhance-social-meta --check public` 0 gaps · 빌드본 3페이지 title 63/45/39자·h1 1개·FAQ 7문항 화면=JSON-LD 일치·Klook CTA·Trip.com CTA 각 1회 주입(`rel="sponsored"` 2건) · GitHub CI **2/2 SUCCESS**(`Crawl local SEO hygiene`, `Rendered layout`)·**MERGEABLE/CLEAN**(18:36 KST 확인).

### Claude 남은 일
1. **PR #986 리뷰·머지 판단** — 미쉐린 가이드 부산 2026–27 3개 언어 신규 가이드 + Commons 사진 4장(신규 verified, 일반 요리 사진) + Klook eSIM·Trip.com CTA + 사이트맵 376·검색 인덱스 361 + 역링크 12파일 + HANDOFF(15시·머지·18시). 머지·배포 후 `/guides/busan-michelin-guide-2027/`(ja·zh-tw) 200·sitemap 376 확인.
2. 이전 항목 그대로: 좋은날 #194·#195(CONFLICTING)·#196, Draft #946·#948·#960, AdSense `go2busan.com` '준비 중'·Ads.txt '승인됨'.
3. **12/25 오늘 제휴 클릭 1건 추가**(EN `/guides/christmas-village-busan-2026/` · klook) — 어제 zh-TW 1건에 이어 크리스마스 빌리지 페이지에서 이틀 연속 클릭. `Affiliate placement` 값 수집 추이 확인 권장.
4. 12/31 도시철도 전 구간 연장·증편 시각표(부산교통공사 18:00 기준 최신 2098, 미공고) — 나오면 카운트다운·드론쇼·교통카드 가이드 동시 반영.
5. 12/26 드론쇼('산타와 친구들' 19:00·21:00)·송도해상케이블카·블루라인 운휴 공지 — 당일 오전 확인. 한파주의보 21:00 발효·강풍·풍랑 부산 확대 여부.

### 다음 회차(12/26 11:00) 확인할 것
- 12/26 한파(-10~-5 / -3~1℃)·강풍·풍랑 특보 부산 확대 여부, 12/26 드론쇼 취소·지연 및 송도·블루라인 운휴 공지, 12/31 도시철도 시각표.
- GA4 12/25 하루 전체(최종)·`affiliate_click` 추이, SNS 12/25 저녁(20:00 JP·TW)·12/26 발행분.
- 남은 콘텐츠 후보: `guides/busan-two-days/`, `guides/busan-ice-rinks-winter/`, `this-week-in-busan` 다음 호(12/31~1/10), KGS 서면 이동형 팝업(부산시 보도자료 원문 확인 후), `korea-grand-sale-2027` 서면 팝업 한 줄.

## 2026-12-25 11:00 KST — 피클: 귀멸의 칼날 전집중展 부산 2027 3개 언어 신규 가이드 PR(#983) + 카운트다운 1/1 해맞이 보강 PR(#984) (머지 승인 대기)

- 기준: `main` `c6400a00`(#982 머지 지점, 12/25 08:34 KST). 11:05 KST `https://go2busan.com/version.txt` = `c6400a0056ad…` 일치, 사이트맵 **370 URL**. 11:00 KST 열린 PR은 Draft **#946·#948·#960** 그대로에 이번 **#983**(귀멸의 칼날 전집중展 부산 2027, EN·JA·zh-TW)과 **#984**(countdown 1/1 해맞이 3개 언어 보강)가 추가됐다. 두 PR은 로컬에서 병합 테스트해 **파일 충돌 0건** 확인(#983은 `sitemap.xml` 끝에 3 URL 추가, #984는 countdown lastmod 3줄만 수정). 좋은날 `main` = `4aa2b494`(#215), 오픈 PR **#194·#196 MERGEABLE·#195 CONFLICTING** 그대로. **main 머지·배포는 하지 않았다.** CI: **#983·#984 모두 2/2 SUCCESS · MERGEABLE/CLEAN**(11:50 KST 확인).
- **어제(12/24) 18시 회차 요약**:
  - **PR #981**(`busan-beaches-guide` 부산 해수욕장 7곳 비교, EN·JA·zh-TW, Klook 29068 송도 케이블카·Trip.com CTA, 사이트맵 367→370, 검색 인덱스 352→355, 역링크 13파일) 18:25 오픈 → **22:11 KST #980(홈 중복 이미지 0건)·#981 함께 머지**, **#982**(zh-TW `busan-local-food-picks` 제목 정렬) 12/25 08:34 머지·배포. #980은 이후 HANDOFF 미기재였음(이번에 상단에 요약 함께 기록).
  - 공지(18:05): 부산교통공사 최신 2098(12/23) — 12/31 시각표 미공고 · 해운대블루라인파크 94/idx 1643 · 송도해상케이블카 133 · 광안리 드론쇼 최신 12/22(연장 운행), 12/26 취소·지연 공지 없음.
  - 기상(18:00): 발효 특보 없음. 예비특보(17:00) 강풍 12/25 밤 경북·울산, 풍랑 12/25 오후~밤 동해남부앞바다(울산·경북) — 부산 미포함. 17:00 통보문: 26일 -9~-5 / -3~1℃, 27일 -10~-6 / 2~3℃, 28일 -4~1 / 5~8℃, 부산 앞바다 26일 1.0~2.5m.
  - SNS(18:05): 오후 예약분 없음(워크플로 success). Threads 당일 `d51-jp-1`·`d50-us-2`(08:00), `d50-tw-1`(09:00) / IG `ig-dec20-1224-jp` 12:01, `ig-dec20-1224-tw` 13:31(attempts 2) 발행. 이후 12/24 20:00 `d51-jp-2`, 21:00 `d49-tw-2`, 22:00 `d50-us-1` 발행, IG US `ig-dec20-1224-us` 12/25 02:01 KST 발행(publish-log 확인).
  - HANDOFF: 어제 18시 회차 기록이 미반영이었고, 이번 상단 기록으로 함께 반영.
- **오늘(12/25) 11:00~11:40 KST 실측·점검**:
  - **GA4(`p561839877`) 12/24(목) 하루 전체**: 이벤트 **344**·총 사용자 **67**·`page_view` 76(66명)·`session_start` 73(67)·`first_visit` 62·`guide_scroll` 40(19명)·**`affiliate_cta_view` 37(19명)**·`user_engagement` 33(31)·`scroll` 8·`click` 5·`outbound_click` 4·`in_page_nav_click` 3·`lang_suggest_click` 2·**`affiliate_click` 1(1명)**. → **#961(12/21) 배포 이후 첫 추적 클릭**. 클릭 1건은 **`/zh-tw/guides/christmas-village-busan-2026/` · klook · CTA position top · Affiliate placement `1546323`(aff_adid)**.
  - 12/24 `Affiliate partner`(CTA view): klook 26(17명)·agoda 9(9명)·tripcom 2(1명).
  - **7일 창(12/18~12/24)**: 이벤트 **2,329**·총 사용자 **472**·`page_view` 554(472명)·`session_start` 508·`first_visit` 469·`guide_scroll` 229(134명)·`user_engagement` 208·**`affiliate_cta_view` 202**(CTA position: `(not set)` 90·middle 58(43명)·top 38(35명)·bottom 16(14명) / partner: `(not set)` 86·klook 83(60명)·agoda 31(31명)·tripcom 2(1명))·`affiliate_click` **3**(klook top 1 + `(not set)` 2 = #961 이전 클릭)·`click` 27·`outbound_click` 26·`in_page_nav_click` 13·`lang_suggest_click` 9·`map_click` 5·`related_guide_click` 4.
  - **Search Console(`sc-domain:go2busan.com`, 최신 7일 12/17~12/23, 3.5시간 전 업데이트)**: 클릭 **183**·노출 **8,100**·CTR **2.3%**·평균 게재순위 **10.9**. 상위 검색어: `busan new year countdown 2027`(3클릭/16노출)·`松島海上ケーブルカー`(2/16)·`busan christmas market`(2/11)·`busan countdown 2027`(2/10)·`釜山 イルミネーション 2026`(2/6)·`釜山鯊魚還在嗎`(1/28)·`釜山電影殿堂聖誕節`(1/16)·`釜山腔`(1/10)·`釜山耶誕城`(1/10)·`plan a fan-focused travel itinerary for jimin's hometown of busan`(1/9).
  - **AdSense(`pub-6014933023248071`)**: `go2busan.com` **'준비 중'**·상태 세부정보 '—'·Ads.txt **'승인됨'**(최종 업데이트 2026-12-18 22:47 KST) 그대로. `gooddayunse.com` '주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음'(10/26) 그대로.
  - **공식 공지(브라우저·웹 직접 확인, 11:15~11:25)**: 부산교통공사 최신 **2098**(12/23 모바일 앱 회원 혜택) → **12/31 전 구간 연장·증편 시각표 아직 미공고** · 해운대블루라인파크 최신 94/idx 1643 그대로 · 송도해상케이블카 최신 133 그대로 · 광안리 M 드론×레이저쇼 최신 12/22(도시철도 연장) → **12/26 정기공연 취소·지연 공지 없음**.
  - **기상(11:00 발표, 11:20 확인) — 새 특보**: 기상청 특보현황 11:00 발표에서 **한파주의보가 부산광역시(부산동부·부산중부·부산서부)에 신규 발효(발표 11:00, 발효 21:00)** — 부산은 09:30까지 특보 없음이었음(변동). 같은 시각 한파주의보는 대구·울산·경남 등에도 발효. **강풍주의보는 부산 미포함**(서해5도·충남·전북·전남·제주·인천 등), 예비특보 강풍 12/25 밤 울산(동부·서부)·경북(포항·경주동부)·풍랑 예비특보 12/25 밤 동해남부앞바다(울산앞바다·경북남부·경북북부) — **부산 앞바다 예비특보 없음**.
  - 기상청 **11:00 예보 통보문(부산)**: 26일 맑음 -10~-5 / -3~1℃, 27일 -10~-5 / 1~3℃, 28일 -4~1 / 6~8℃, 오늘 최고 5~9℃ · 부산 앞바다 파고 25일 1.0~2.0m·26일 1.0~2.5m·27일 0.5~2.0m·28일 0.5~1.5m (울산 앞바다 25일 1.0~3.5m·26일 1.5~4.0m).
  - Apple Weather(11:17, 35.1553,129.1186): 8℃ 흐림·체감 3℃·습도 64%·서풍 17km/h·일출 07:29·일몰 17:17. 오늘 13시~밤 Windy 26~31km/h, 26일 -1/-5℃ Windy 33km/h, 27일 2/-5℃ 17km/h. AirKorea 광안동(11:00) PM10 11·PM2.5 7㎍/㎥ 좋음.
  - **SNS(오전 발행분, publish-log 확인)**: Threads **12/25 08:00 KST `d52-jp-1`**(https://www.threads.com/@go2busan.jp/post/DhWVZC8CdTM)·**`d51-us-2`**(https://www.threads.com/@go2busan.us/post/DhWVdaIiQ1T), **09:00 `d51-tw-1`**(https://www.threads.com/@go2busan.tw/post/DhWcQcKGxgu) — 모두 published·attempts 1·오류 없음. 12/24 밤 `d50-tw-2`(21:00)·`d51-us-1`(22:00)도 정상. Instagram 최신 `ig-dec20-1224-us` 12/25 02:01 KST published(https://www.instagram.com/p/DhVsTdhG-Yt/), 오류 없음. 다음 IG: 12/25 12:01 JP·13:31 TW 예정.
- **이번 회차 Go2Busan PR [#983](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/983)** — 브랜치 `content/demon-slayer-exhibition-busan-2027-20261225`, 커밋 `ad284bdb` + HANDOFF 커밋. 머지·배포 미실시.
  - **신규 페이지 3개**: `guides/demon-slayer-exhibition-busan-2027/`·`ja/guides/…`·`zh-tw/guides/…` — 「귀멸의 칼날: 전집중展 부산 2027: 티켓·시간·오시리아」. 사이트·검색 인덱스에 귀멸/Demon Slayer/CommaPlay 0건 확인 후 첫 전용 가이드.
  - **공식·1차 확인값(12/25)**: 2027-01-01~03-31 매일, **10:00~20:00(입장 마감 19:00)**, **휴관 3/1(월, 삼일절)만** — Ticketlink 67539 공지(국문·Global 영문 직접 확인). 장소 콤마플레이 뮤지엄(부산 기장군 기장읍 동부산관광1로 60, 오시리아 관광단지). **층 표기 충돌: 주최 발표·연합뉴스(12/10)=2·3층 / Ticketlink 공지=2층** → 둘 다 본문에 분리. 주최 (주)다날엔터테인먼트·(주)유피웍스, 서울에 이어 국내 두 번째·비수도권 첫, 콤마플레이 뮤지엄 개관작. 공간: 후지카사네 산·귀살대 본부·혈귀의 방·무한열차(연합) + 나타구모 산 전투(NewsFlix 11/26). 예매 Ticketlink(국문·Global 영문)·Naver(주최), **날짜·시간 지정 없음**(Global "There are no option for date and time"), 예매수수료 ₩0, 취소 3/30 17:00까지, 문의 1588-7890(국문)·1644-3850(영문).
  - **가격**: 슈퍼 얼리버드 ₩17,000(12/11~24, 종료) · **얼리버드 ₩18,500(12/25~31, Ticketlink Global 12/25 표시)** · 일반 ₩23,000(1/1~) · VIP A ₩26,000(미니 L홀더 랜덤 1종)·VIP B ₩43,000(8종 세트, 1/1~ 온라인·현장) — 일반·VIP는 와우투데이 12/12 보도 기준임을 명시하고 결제 화면 확인 안내.
  - **교통·주차**: 동해선 오시리아역(K122) 도보 약 0.9km(10~15분) · 부산역 1호선→부전 환승→동해선 · BEXCO 2호선→동해선 · 시내버스 185·100·38·39·40·63·139·182·200·1001·1003(정류소 명칭 출처별 차이 명시) · 타바라 08:00~22:00 — 부산도시공사 오시리아·기장군 직접 확인. **박물관 전용 주차 안내는 Ticketlink·오시리아 안내에 없음** → 단정하지 않고 "각 시설 자체 주차장, 주말 혼잡"으로 표기.
  - **사진(Commons, 신규 verified 2건)**: 커버 `Korail-Donghae-line-K122-OSIRIA-station-entrance-20180331-095002.jpg`(LERK, 2018-03-31, 4000×2250, CC BY-SA 4.0) · 본문 `KORAIL Donghae Line OSIRIA Station Night.jpg`(阿貴, 2018-02-10, 4656×3492, CC BY-SA 4.0) — **전시 사진이 아닌 오시리아역 자료사진임을 캡션·본문에 명시**, 전시 포스터·작품 이미지 미사용. `image-credits.json` 142→144.
  - **제휴 CTA(3개 언어)**: Klook `cta-demonslayer-osiria-luge` — Skyline Luge Busan **activity 95929**(aff_adid 1546323), `#nearby` 직전 · Trip.com `agoda-stay-demon-slayer-osiria`, `#where-to-stay` 직전.
  - **연결**: `sitemap.xml` **370→373** URL(lastmod 2026-12-25) · `search-index.json` **355→358** · 가이드 목록 3개 언어 각 1줄 · 역링크 9파일(`deep-busan-conan-exhibition`·`skyline-luge-busan`·`lotte-world-adventure-busan` 관련 가이드 EN·JA·zh-TW).
  - **검증(로컬, CI와 같은 명령 전부 exit 0)**: build(`search-index coverage ok: 358 entries cover 355 sitemap guide pages`, `affiliate-cta: injected 149/149`, `Hotel (Trip.com) CTAs injected: 126 placements`) · `public-quality-audit public` 378p 0 findings · `seo-audit` ERROR 0(WARN 14 = 기존과 동일, 신규 0) · `sitemap-hreflang-audit` 기존 WARN 3 · `image-credit-audit --strict` 0 errors(136 in use/144 registered, WARN 8 미사용 등록 기존) · `language-switch-audit` 1,193 links 0 · `guide-directory-hreflang-audit` · `inject-affiliate-cta --check` 149 · `inject-agoda-cta --check` 126 · `enhance-social-meta --check public` 0 gaps 등. 빌드본 3개 언어 h1 1개·FAQ 8문항 화면=JSON-LD 일치·Klook·Trip.com CTA 각 1회 주입·내부 링크 전부 존재.
- **같은 회차 Go2Busan PR [#984](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/984)** — 브랜치 `fix/countdown-sunrise-district-20261225`, 커밋 `b2053c31`. `busan-new-year-countdown-2027` 3개 언어 "1 January: sunrise" 섹션 보강.
  - **동구 「2027 동구 북항, 새해를 열다」** — 1/1 06:30 북항친수공원 조망데크 일원, 개청 70주년, 일출 07:32, 동구민·부산시민 누구나, 축하공연·일출감상·부대행사, 문의 051-440-6101 (동구 주민센터 공고 2026-12-17 직접 확인).
  - **영도구 「2027 정미년 소망기원 해맞이」** — 1/1 06:40~08:00 한국해양대학교 승선생활관 앞 주차장, 기념식·축하공연·해맞이 퍼포먼스·소망등·포토존·먹거리, 문의 051-419-4032 — **영도구 원문 공지 미확인**을 본문·출처에 명시(부산진 12/18 목록 + 같은 장소 구 등록 1365 자원봉사 공고 05:30~08:30으로 확인).
  - **기장군 죽성드림세트장 전면통제** — 2026-12-31 17:00~2027-01-01 09:00, 주요 진출입로 3개소 (기장군 문화관광과 공문 2026-12-11, 한국여행업협회 12-14 게시 직접 확인) — 경고 콜아웃.
  - 12/25 11:00 **한파주의보 부산(동부·중부·서부)** 신규 발표(21:00 발효)도 해맞이 문단에 반영. article-meta·eyebrow·편집 메모 12/25로 수정, 출처 3건 추가, `sitemap.xml` countdown 3개 URL lastmod만 2026-12-25로 갱신. 로컬 build·audit 전부 통과, #983과 병합 테스트 충돌 0.
- **좋은날 운세(상태만)**: `main` `4aa2b494`(#215), 오픈 PR **#194·#196 MERGEABLE**, **#195 CONFLICTING** 그대로 — 변동 없음. 새 페이지 없음.

### Claude 남은 일
1. **PR #983 리뷰·머지 판단** — 귀멸의 칼날 전집중展 부산 2027 3개 언어 신규 가이드 + Commons 사진 2장(신규 verified, 오시리아역 자료사진) + Klook 95929·Trip.com CTA + 사이트맵 373·검색 인덱스 358 + 역링크 9파일 + HANDOFF(어제 18시·오늘 11시). 머지·배포 후 `/guides/demon-slayer-exhibition-busan-2027/`(ja/zh-tw) 200·sitemap 373 확인.
2. **PR #984 리뷰·머지 판단** — countdown 3개 언어 해맞이 섹션(동구·영도·기장 죽성 통제·한파주의보) + countdown lastmod 3줄. #983과 어느 순서로 머지해도 충돌 없음. 머지 후 1/1 해맞이 정보 최신 확인.
3. 이전 항목 그대로: 좋은날 #194·#195(CONFLICTING)·#196, Draft #946·#948·#960, AdSense `go2busan.com` '준비 중'·Ads.txt '승인됨'.
4. **첫 추적 제휴 클릭 발생(12/24)**: `/zh-tw/guides/christmas-village-busan-2026/` Klook top CTA 1건. `Affiliate placement` 값 1546323(aff_adid)이 처음 수집됨 — CTA 위치별 클릭 추이를 15·18시에 계속 확인.
5. 12/31 도시철도 전 구간 연장·증편 시각표(부산교통공사 11:00 기준 최신 2098, 미공고) — 나오면 카운트다운·드론쇼·교통카드 가이드 동시 반영.

### 다음 회차(12/25 15:00) 확인할 것
- **한파주의보(부산, 25일 21:00 발효) 유지·강풍·풍랑 특보의 부산 확대 여부**, 12/26 드론쇼·송도해상케이블카·블루라인 운휴 공지(드론쇼 12/26 '산타와 친구들' 19:00·21:00).
- 12/31 도시철도 전 구간 시각표 공지(부산교통공사 게시판), 광안리 드론쇼·블루라인·송도 신규 공지.
- GA4 12/25 부분값·`affiliate_click` 추가 발생 여부, SNS 12:01 JP·13:31 TW 인스타 발행.
- 남은 콘텐츠 후보: `guides/busan-michelin-guide-2027/`(미쉐린 빕 구르망 2026 신규 3곳+New 2곳), `guides/busan-two-days/`, `guides/busan-ice-rinks-winter/`, KGS 서면 이동형 팝업(부산시 보도자료 원문 확인 후), `this-week-in-busan` 다음 호(12/31~1/10).
- `korea-grand-sale-2027` 서면 이동형 팝업(12/28~31)은 부산시 보도자료 원문 확인 전까지 제외 유지.

## 2026-12-24 17:45 KST — 피클: 홈페이지 중복 이미지 0건 교체 PR(#980) + 중복 감사 스크립트 (머지 승인 대기)

- 기준: `main` `5fe537a2`(#979 흰여울문화마을 머지 지점, 15:26). 이번 회차 Go2Busan PR **[#980](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/980)** — 브랜치 `fix/homepage-unique-images-20261224`, 커밋 `d31d0c26` + HANDOFF 커밋. **main 머지·배포는 하지 않았다.**
- **실측(전 → 후, `homepage-image-uniqueness-audit.mjs` 기준)**: EN `/` **46슬롯/34고유(중복 7파일, 12슬롯 과다) → 47/47 · 0 errors**(Spa Land 카드에 외관 사진이 새로 들어감) · JA `/ja/` **33/28(중복 4파일) → 34/34 · 0 errors** · zh-TW `/zh-tw/` **33/28 → 34/34 · 0 errors** · zh-CN `/zh-cn/`(WARN 전용) 8/8 유지.
- **교체(모두 `image-credits.json` status=verified 기존 사진·기존 Go2Busan 일러스트, 신규 저작물 0)**: EN·JA·TW pick-1 `Gwangan_Bridge1` → `Busan_Tower_Busan_(45023982594).jpg`(bryan…, CC BY-SA 2.0, 히어로 광안대교와 테마 중복 해소) · BTS 체험 카드 Gamcheon → `Tiered_garden_at_the_Busan_Museum_of_Art.jpg`(Bubbahotepblues, CC BY-SA 4.0) · EN Things to Do → `Haedong_Yonggungsa_Temple_near_Busan.jpg`(Christian Bolz, CC BY-SA 4.0) · EN·JA·TW Three Days → `Cliffs_of_Taejongdae_1.jpg`(Christophe95, CC BY-SA 4.0) · EN·JA·TW pick-4 → `Busan_Station_20200523_001.jpg`(Mobius6, CC BY-SA 4.0) · EN·JA·TW Busan Station→Nampo → `20250219170715007342_m.png`(OCHORYANG 정원, SummerTree Co., Ltd./부산시·부산관광공사, KOGL Type 1) · EN·JA·TW Food Stories → `Korea-Busan-Pupyeong_Market-Eomuk_and_tteokbokgi-01.jpg`(Junho Jung, CC BY-SA 3.0, Pupyeong Market 명시) · EN Busan Local Culture → `/assets/busan-local-culture-illustration.svg` · JA·TW 지역별 음식 → 클래스 `trend-neighborhood-food`(EN과 동일) → `/assets/busan-local-food-illustration.svg` · EN 5 Busan Dialect → `/assets/busan-dialect-illustration.svg` · EN Haeundae 동네 카드 `Pojangmacha` → `Korea-Busan-Haeundae_Market-Inshore_hagfish-Gomjangeo_gui-01.jpg`(Junho Jung, CC BY-SA 3.0, alt·caption Haeundae Market) · EN·JA·TW Busan Now 밴드 → `Busan_Centum_City_Night.jpg`(399scout, CC BY-SA 4.0, 로케일 동일) · EN Visit Busan Pass → `20250220153350426481_m.png`(송도 해상케이블카, Busan Tourism Archive, KOGL Type 1 — 패스 Group B 혜택과 일치) · EN Busan with Kids → `20250811155312943863_m.png`(부산시민공원 항공, Hyphen Group/부산관광공사, KOGL Type 1) · EN·JA·TW Rainy Day → `Rainy_street_in_Haeundae_(34014053390).jpg`(Anton Strogonoff, CC BY 2.0) · EN 4 Things to Know About Busan People & Culture → `Food_vendor_at_the_Bupyeong_Kkangtong_Night_Market.jpg`(Christophe95, CC BY-SA 4.0, Gamcheon으로 보이던 `Busan_street.jpg` 제거) · EN·JA·TW Spa Land `trend-spa` 빈 그라데이션 → `Shinsegye_Dept_store_Centum_city.JPG`(Modamoda, CC BY-SA 3.0, 외관 캡션). 각 카드 alt·credit 갱신, `styles.css?v=20261224-home-unique1`(EN·JA·TW·zh-CN). `assets/styles.css`에서 공유 그룹 규칙(`.trend-market, .trend-jagalchi, .trend-food-stories`), `.trend-three-days`, `.trend-rainy`, `.trend-local-culture-photo`, `.trend-local-food` 사진 덮어쓰기 제거 후 카드별 전용 클래스(`trend-things-to-do`·`trend-gamcheon-rules`·`trend-choryang-walk`·`trend-kids`·`trend-rainy-day`·`trend-busan-pass`·`trend-local-traits`)로 분리. `.trend-sky-capsule`은 Sky Capsule Sold Out 카드 1곳만 사용.
- **재발 방지 감사**: `scripts/homepage-image-uniqueness-audit.mjs` 추가(초안 기반, `<img>`·inline `--pick-image`·CSS `background-image` 정규화, EN/JA/zh-TW 중복 시 ERROR, zh-CN WARN 전용, strict 홈페이지가 빌드에 없으면 ERROR). **워크플로 YAML 수정은 GitHub App 토큰에 `workflows` 권한이 없어 푸시가 403으로 거부됨**(`.github/workflows/seo-audit.yml`·`growth-ops.yml` 수정 커밋 불가) → 대신 이미 등록된 `scripts/homepage-food-image-audit.mjs`가 끝에서 `homepage-image-uniqueness-audit.mjs public`을 함께 실행하도록 연결해 `seo-audit.yml`·growth-ops 감사·autopilot 검증에서 즉시 돌게 했고, `scripts/growth/scan.mjs` 감사 목록에도 직접 등록. **오너 후속(선택)**: workflows 권한으로 `seo-audit.yml`의 `node scripts/homepage-food-image-audit.mjs` 아래에 `node scripts/homepage-image-uniqueness-audit.mjs` 한 줄, `growth-ops.yml` `for a in …`의 `"homepage-food-image-audit.mjs"` 뒤에 `"homepage-image-uniqueness-audit.mjs public"` 한 토큰 추가(기능은 현재도 동일하게 동작).
- **검증(로컬)**: `sh scripts/build-static.sh` exit 0 · `homepage-image-uniqueness-audit public` **0 errors 0 warnings**(EN 47/47·JA 34/34·zh-TW 34/34·zh-CN 8/8) · `image-credit-audit --strict` **0 errors**(132 in use / 140 registered, WARN 8 = 미사용 레지스트리 기존 항목) · `homepage-food-image-audit` pass(10 cards/10 distinct) · `public-quality-audit public` 372 pages **0 findings** · `seo-audit` ERROR 0(WARN 14 = 기존과 동일·신규 0) · `sitemap-hreflang-audit` 기존 WARN 3 · `outbound-link-image-audit` INFO만 · `analytics-navigation`·`build-social-calendar --check`·`social-content`(+`--self-test`)·`language-switch` 1,157 links 0 findings·`guide-directory-hreflang`·`inject-affiliate-cta --check` 143·`inject-transfer-compare --check`·`inject-agoda-cta --check` 120·`inject-place-maps --check`·`enhance-images --check`·`enhance-social-meta --check public` 0 gaps·`test-first-trip-checklist`·`node --check assets/js/*.js` 전부 통과 · 로컬 Playwright(Chromium): EN/JA/TW 홈 이미지 46/33/33+CSS 배경 모두 로드(실패 0)·1280/390 가로 오버플로 0·pageerror 0, 스크린샷 `research/homepage-image-audit-20261224/after-en.png`(EN Explore Busan Guides)·`after-ja.png`(JA Busan Now 밴드) 저장. CI `Technical SEO audit` 2/2 SUCCESS·`MERGEABLE/CLEAN`은 푸시 후 확인 예정.

## 2026-12-24 15:00 KST — 피클: 흰여울문화마을 3개 언어 신규 가이드 PR(#979) + SNS·공식 공지·이미지 감사 (머지 승인 대기)

- 기준: `main` `84954890`(#978 양산선 머지 지점, 13:15). 라이브 `version.txt` = `8495489004d4…` 일치, 사이트맵 **364 URL**. 15:00 KST 열린 PR은 Draft **#946·#948·#960** 그대로에 이번 **#979**(흰여울문화마을, EN·JA·zh-TW)가 추가됐다. 좋은날 `main` = `4aa2b494`(#215 `/ja/2027/oshogatsu/` 머지), 오픈 PR **#194·#195(CONFLICTING)·#196** 그대로. **main 머지·배포는 하지 않았다.**
- **15:00~15:20 KST 실측·점검**:
  - **Instagram `ig-dec20-1224-tw` 자동 재시도 성공**: 13:01 KST run `51505328815` 실패는 `IG POST /17841428390236092/media_publish 400: Media ID is not available (retry_pending)` (일시적 미디어 준비 지연). 13:31 KST Threads workflow_run 트리거 실행 `51509698539`에서 attempts 2로 재시도해 **published** — media_id `18084229661755700`, permalink https://www.instagram.com/p/DhUWddrjvjT/. `publish-log.json` 반영 완료(attempts 2, last_error null). 코드 수정 불필요. 이후 14:00·14:30·15:00 KST 실행 모두 success.
  - **공식 공지 변동 없음**: 부산교통공사 게시판 최신 2098(12/23) 그대로 — 12/31 전 구간 연장·증편 시각표 미공고. 해운대블루라인파크 최신 94/idx 1643, 송도해상케이블카 최신 133, 광안리 드론쇼 최신 12/22(연장 운행) — 12/26 정기공연 취소·지연이나 12/25~26 운휴 공지 없음.
  - **기상(15:00)**: 발효 특보는 풍랑주의보 동해중부바깥먼바다(12:00 발효)만, **부산 포함 특보 없음**. 예비특보(12/24 04:00 발표)에도 부산 미포함. 11:00 예보 통보문 그대로: 오늘 밤~25일 아침 부산·울산 비(5mm 미만), 25일 오후부터 강풍·풍랑, 26일 -10~-5 / -3~1℃, 27일 -10~-6 / 1~3℃; 부산 앞바다 26일 1.0~2.5m. Apple Weather(15:00 수영구): 12℃ 구름조금·체감 10℃, 24일 밤~25일 아침 Drizzle(강수확률 70%대), 25일 밤 Windy 32km/h, 26일 0/-5℃ Windy 34km/h. AirKorea 광안동(14:00) PM10 11·PM2.5 8 ㎍/㎥ 좋음.
  - **이미지·자료 품질 감사 (main `84954890` 기준, 전 항목 exit 0)**: `public-quality-audit public` 369 pages **0 findings** · `seo-audit` ERROR 0(WARN 14 = 기존과 동일) · `sitemap-hreflang-audit` WARN 3건은 noindex 안내 페이지 `busan-december-winter-events`(canonical이 winter-lights로 지정) 3개 언어뿐으로 의도된 것 · `outbound-link-image-audit` INFO만 · `homepage-food-image-audit` pass · `image-credit-audit --strict` **0 errors**, 127 images in use / 135 registered, WARN 8(미사용 레지스트리 항목) · `analytics-navigation-audit`·`build-social-calendar --check`·`social-content-audit`·`language-switch-audit` 1139 links 0 findings·`guide-directory-hreflang-audit`·`inject-affiliate-cta --check` 140·`inject-agoda-cta --check` 117·`inject-place-maps --check` 24·`enhance-images --check` 33·`enhance-social-meta --check public` 0 gaps 모두 통과. **깨진 이미지·저작자 누락·만료 일정·출처 충돌 신규 발견 없음** → 별도 수정 PR 없음.
  - **HANDOFF 상단**: 11:00(피클) 기록 그대로, Claude 새 코멘트 없음(최신 Draft #946 05:45 KST).
- **이번 회차 Go2Busan PR [#979](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/979)** — 브랜치 `content/huinnyeoul-culture-village-20261224`, 커밋 `4dddb5e0` + HANDOFF 커밋. 머지·배포 미실시.
  - **신규 페이지 3개**: `guides/huinnyeoul-culture-village/`·`ja/guides/…`·`zh-tw/guides/…` — 「흰여울문화마을: 버스·일몰·주민 에티켓」. 사이트·검색 인덱스에 흰여울 전용 페이지 0건(기존 `yeongdo-one-day`·`yeongdo-half-day-coastal-route`가 일부 다룸) 확인 후 첫 전용 가이드.
  - **공식 확인값(2026-12-24)**: Visit Busan — 무료, 매일, 문의 051-419-4067, 남포역 6번 출구 → 7·71·508 → 영선동 백련사, 절영해안산책로 입구 공영주차장(유료), 여행 에티켓 "마을주민들이 살고 있으니 기본 에티켓", 14개 골목, 2011년 12월 리모델링, 《변호인》 진우의 집 벽면 대사. 영도구 — 주소 절영로 194(영선동4가), **안내센터(영화기록관) 10:00~18:00(1/1·설·추석 당일 휴무)**, **"주민이 거주하는 곳으로 늦은 시간 방문은 자제"**, 영도대교 82·85·7·71·508·6·9 / 부산역 508·85·82 → 흰여울문화마을 하차, 영도문화원 051-403-1861. 절영해안산책로 — 3km·2001년 개설·2014년 5대 해안누리길·해안산책길 52·연중무휴·051-419-4571, 부산보건고 하차. 흰여울해안터널 — 약 70m·2018년 12월 개통·조명 09:00~23:00·영선동4가 1044-6. **해안산책로 일부 임시 개방(영도구 2026-01-14 공지)**: 꼬막계단·무지개계단(공지 표기 "무지6개계단")·피아노계단 밑 하부 일부, 2026-01-15~공사 시행 전, **매일 09:00~16:00**, 터널 뒤 차단, 문의 419-4632·419-4571; 2026-09-04 구 설명회 공지 = 공사 계속·구간별 순차 개방. 주차 — 절영해안산책로앞(영선동4가 186-66, 3급지, 100면)·신선스카이웨이(신선동2가 141-84, 4급지, 49면)·하늘전망대앞(동삼동 산149-14, 4급지, 28면)·남항방파제앞(남항3가 141-31, 3급지, 123면); 3급지 10분 200원·1일 4,700원, 4급지 10분 100원·1일 2,400원, 주간 08:00~20:00, 1일 요금은 노외·주간 2~4급지 노상 한정, 교통과 051-419-4552. 일몰 — KASI 부산 12/24 17:17·12/31 17:21. Klook 230336 — 2시간 오전 트레킹(06:00·09:20, 영어·한국어, 약 10km·약 2시간·속보, 12세 이상, 유모차·휠체어 불가, 24시간 전 무료 취소, 2026-12-31부터 예약 가능).
  - **사진(Commons, 신규 verified 5건 + image-credits 등록)**: 커버·og `흰여울마을.jpg`(Appleysj, 2013-12-28, CC BY-SA 4.0) · 본문 `Guide sign of Huinnyeoul Culture Village.jpg`·`Huinnyeoul Culture Village.jpg`·`Huinnyeoul information bureau.jpg`(각 Yeoncong323, 2018-04-13, CC BY-SA 4.0) · 2-up `Stairway at Huinnyeoul Culture Village in Busan, South Korea.jpg`(VN.NguyenDucDuy, 2026-05-01, CC BY-SA 4.0). 캡션에 작가·라이선스·촬영 시점 표기.
  - **제휴 CTA(3개 언어)**: Klook `cta-huinnyeoul-morning-trek` — activity **230336**(Jagalchi Market & Huinnyeoul Village 2-Hour Morning Trekking Tour, aff_adid 1546323) · Trip.com `agoda-stay-huinnyeoul-culture-village`.
  - **연결**: `sitemap.xml` **364→367** URL(lastmod 2026-12-24) · `search-index.json` **349→352** · 가이드 목록 3개 언어 각 1줄 · 역링크 7파일(`yeongdo-one-day` EN·zh-TW, `yeongdo-half-day-coastal-route` EN, `ja/guides/yeongdo-half-day`, `taejongdae` EN·JA·zh-tw 관련 가이드 목록).
  - **검증(로컬)**: build exit 0(`search-index coverage ok: 352 entries cover 349 sitemap guide pages`, `affiliate-cta: injected 143/143`, `Hotel (Trip.com) CTAs injected: 120 placements`) · CI 감사 체인 전부 exit 0(`public-quality-audit public` 372 pages 0 findings, `seo-audit` WARN 14 = 기존과 동일·신규 0, `image-credit-audit --strict` 0 errors·140 registered, `language-switch-audit` 1,157 links 0 findings, `guide-directory-hreflang-audit`, `inject-affiliate-cta --check` 143, `inject-agoda-cta --check` 120 등) · 빌드본 3페이지 h1 1개·JSON-LD(BreadcrumbList·Article·FAQPage) 파싱 ok·FAQ 7문항 화면=JSON-LD 일치·Klook/Trip.com CTA 각 1개 주입.
- **좋은날 운세(상태만)**: `main` `4aa2b494`(#215 머지), 오픈 PR **#194·#196 MERGEABLE**, **#195 CONFLICTING** 그대로. 사이트맵 101 URL. 새 페이지 없음. 다음 우선순위 = 미등록 2027 페이지 13개 사이트맵 일괄 등록(오픈 PR과 충돌 주의).

### Claude 남은 일
1. **PR #979 리뷰·머지 판단** — 흰여울문화마을 3개 언어 신규 가이드 + Commons 사진 5장(신규 verified) + Klook 230336·Trip.com CTA + 사이트맵/검색인덱스/가이드 목록 + 역링크 7파일. 머지·배포 후 `/guides/huinnyeoul-culture-village/`(ja/zh-tw) 200·sitemap 367 확인.
2. 이전 항목 그대로: 좋은날 #194·#195(CONFLICTING)·#196, Draft #946·#948·#960, AdSense `go2busan.com` '준비 중'·Ads.txt '승인됨'.
3. 12/31 도시철도 전 구간 연장·증편 시각표 공지(부산교통공사 게시판, 15:00 기준 미공고) — 나오면 카운트다운·드론쇼·교통카드 가이드 동시 반영.
4. 12/25~26 강풍·풍랑·한파 특보 발효 여부, 12/26 드론쇼·송도·블루라인 운휴 공지.

### 다음 회차(12/24 18:00) 확인할 것
- 12/31 도시철도 연장·증편 시각표(부산교통공사), 12/25~26 강풍·풍랑·너울·한파 특보, 12/26 드론쇼 취소·지연 및 송도·블루라인 운휴 공지.
- 남은 콘텐츠 후보: `guides/busan-beaches-guide/`(부산 해수욕장 7곳 비교 — 임랑은 Commons 사진 없음, 2027 개장 일정 미발표), `guides/busan-pyeongyang-naengmyeon/`, 수정동 밀면·횟집(기존 수정시장 페이지 보강), 좋은날 2027 사이트맵 13건 일괄 등록.
- GA4 12/24 저녁 데이터·`affiliate_click`(12/23 0건) 추이.

## 2026-12-24 11:00 KST — 피클: 도시철도 양산선 신규 가이드 PR(#978) + 좋은날 JA お正月 캘린더 PR(#215) (머지 승인 대기)

- 기준: `main` `f6f60135`(#977 머지 지점, 10:54). 11:00 KST 열린 PR은 Draft **#946·#948·#960** 그대로에 이번 **#978**(양산선 3개 언어)과 좋은날 **#215**(`/ja/2027/oshogatsu/`)가 추가됐다. 둘 다 `main` 기준 독립 브랜치이고 머지·배포는 하지 않았다. 좋은날 오픈 PR #194·#195·#196 그대로.
- **11:00~11:40 KST 실측·점검**:
  - **GA4(`p561839877`) 12/23 하루 전체**: 이벤트 **394**·총 사용자 **92**·`page_view` 102(92명)·`session_start` 96·`first_visit` 92·`guide_scroll` 28(15명)·`user_engagement` 26(23명)·**`affiliate_cta_view` 35(20명)**·`scroll` 7(6명)·`click` 2·`in_page_nav_click` 2·`outbound_click` 2·`map_click` 1·`related_guide_click` 1. **`affiliate_click` 12/23 0건**. 12/23 신규 측정기준 3종: `Affiliate partner` = **klook 25(20명)·agoda 10(10명)**, `(not set)` 0 · `Affiliate CTA position` = **middle 17(14명)·top 11(9명)·bottom 7(6명)**, `(not set)` 0 → `affiliate_cta_view` 35건 전부 값이 채워짐 · `Affiliate placement`는 클릭 이벤트에만 붙고 12/23·7일 클릭 2건 모두 `(not set)` → 아직 수집 표본 없음.
  - **7일 창(12/17~12/23)**: 이벤트 **2,197**·총 사용자 **454**·`page_view` 529·`session_start` 481·`first_visit` 452·`guide_scroll` 212(129명)·`user_engagement` 198·**`affiliate_cta_view` 182(105명)**·`scroll` 62·`click` 23·`outbound_click` 23·`in_page_nav_click` 10·**`affiliate_click` 2(2명, placement not set)**·`lang_suggest_click` 9·`map_click` 5·`related_guide_click` 4.
  - **AdSense(`pub-6014933023248071`)**: 오전 10:08 권한 안내는 다른 pub id(`pub-2381964538411033`)·`u/0/home` 경로 때문이었다. 올바른 경로 `adsense.google.com/adsense/u/0/pub-6014933023248071/sites`는 정상 열린다 — **go2busan.com '준비 중'**·상태 세부정보 '—'·Ads.txt **'승인됨'**(12/18 22:47 KST) 그대로. `gooddayunse.com` '주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음'(10/26) 그대로.
  - **좋은날 운세 GA4(`a412665543p559793383`, 12/17~12/23)**: 활성 사용자 **40**(직전 기간 −51.2%)·세션 52(−48.5%)·조회수 88(−39.3%)·**주요 이벤트 0**. 국가: 중국 15·한국 8·일본 6·미국 3·독일 2·핀란드 1·홍콩 1. 상위 페이지: JA 무료 타로 3장 16뷰·KR 2027 신년운세 11뷰·JA 홈 10뷰·EN 홈 6뷰·TW 2027 3뷰. 채널: Organic Search 29·Direct 21. 공개 **`/api/stats?pub=sin7` = `{"n":2}`**(12/21 확인값과 동일). 실제 결제·주문 내역 `/admin`은 오늘도 미확인(STATS_KEY 없음).
  - **부산교통공사 오늘 새 보도자료 #1782(12/24) 「부산·양산 잇는 양산선 31일 개통...2호선 양산중앙역까지 연장」**: 12/31(목) 첫차부터 영업운행 · 노포~북정 11.43km·7역(노포–사송–내송–양산시청–양산중앙–신기–북정)·약 25분 · 환승역 **노포(1호선)·양산중앙(2호선)**, 개찰구 통과 없이 환승 · 요금은 부산도시철도와 동일(성인 교통카드 1,600원, 10km 초과 200원 추가, 다자녀 할인은 1~4호선만) · 첫차 노포 05:15·북정 05:16 · 1일 219회, 출퇴근 7분 30초·그 외 13분 30초 · 2호선 종착역 양산→**양산중앙** 변경, 기존 '양산역(시청)'→**'양산역'** 개칭 · 일부 역 첫차·막차 변경, 시각표 730여 개·노선도 9,800여 개 교체 · 개통식 12/30 14:00 양산중앙역 야외공간, 무료 시승 15:30~18:00. → **환승역 표기 혼재(양산역 vs 양산중앙역) 공식 해소**. 공지 게시판에는 12/31 전 구간 연장·증편 시각표는 여전히 미공고(최신 2098, 12/23).
  - **운휴·취소 공지 없음**: 해운대블루라인파크 최신 idx 1643 그대로 · 송도해상케이블카 최신 133 그대로 · 광안리 드론쇼 최신 12/22 연장운행 공지, 12/26 취소·지연 공지 없음.
  - **기상**: 특보 현황(10:00) — 풍랑주의보 **동해중부바깥먼바다(12:00 발효)**만, 부산 포함 특보 없음(강풍·풍랑 예비특보 목록에 부산 없음). 최신 특보 통보문 제12-55호(06:20, 중부내륙 안개). **11:00 예보 통보문**: 오늘 밤~25일 아침 부산·울산·경남 비(5mm 미만), 25일 오후부터 찬 공기 남하·강풍·풍랑 유의, 26일 -10~-5 / -3~1℃, 27일 -10~-6 / 1~3℃; 부산 앞바다 25일 0.5~2.0m·26일 1.0~2.5m·**27일 0.5~2.0m**(오전 0.5~1.5m에서 상향), 울산 앞바다 25일 0.5~3.5m·26일 1.5~4.0m(오전 2.5m·3.5m에서 상향).
  - **SNS(Threads/Instagram, publish-log)**: 12/24 08:00 KST `d51-jp-1`·`d50-us-2` 발행, 09:00 KST **`d50-tw-1` 발행**, 모두 published·오류·재시도 없음. Instagram `ig-dec20-1223-us` 12/24 02:01 KST 발행. 11:00 KST 실행은 due 없음(success). GitHub Actions 최근 실행 모두 success.
  - **Draft #946**: 새 코멘트 2건(12/24 05:45 수정동 진역밀면·해풍횟집, 09:40 미미락락 크리스마스 한정 코스 등). 오늘 회차 사이트 반영은 없음.
- **이번 회차 Go2Busan PR [#978](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/978)** — 브랜치 `content/yangsan-line-busan-metro-20261224`, 커밋 `bcff6adc` + HANDOFF 커밋. 머지·배포 미실시.
  - **신규 페이지 3개**: `guides/yangsan-line-busan-metro/`·`ja/guides/yangsan-line-busan-metro/`·`zh-tw/guides/yangsan-line-busan-metro/` — 「도시철도 양산선 (Yangsan Line) 12/31 개통」 가이드. 사이트·검색 인덱스에 양산선 0건 확인 후 첫 페이지.
  - **공식 확인값(2026-12-24, 부산교통공사 보도자료 #1782 직접 열람 + 부산시 보도자료 12/11)**: 2026-12-31(목) 첫차부터 영업운행 · 7역 노포–사송–내송–양산시청–양산중앙–신기–북정 · 11.43km·약 25분 · 본선은 양산시(우진메트로양산 위탁), 2호선 연장 구간(양산~양산중앙)은 부산교통공사 · 노포(1호선)·양산중앙(2호선) 개찰구 통과 없이 환승 · 성인 교통카드 1,600원·10km 초과 200원 추가·다자녀 할인 1~4호선만 · 첫차 노포 05:15·북정 05:16, 219회/일, 출퇴근 7분30초·그 외 13분30초(막차는 미기재 명시) · 2호선 종착역 양산→양산중앙·'양산역(시청)'→'양산역' 개칭·일부 역 첫차·막차 변경·시각표 730여 개·노선도 9,800여 개 교체 · 개통식 12/30 14:00 양산중앙역 야외공간·무료 시승 15:30~18:00 · 단선 구조 무인운전 신호제어(부산교통공사 12/11 보도자료 #1778) · 11.43km·차량기지 1개소(부산시 12/11).
  - **사진(Commons, 신규 verified 2건)**: 커버·og `Busan-subway-134-Nopo-station-platform-20180402-144318.jpg`(LERK, 2018-04-02, CC BY-SA 4.0, 노포역 1호선 승강장 — 양산선 개통 전 사진 명시) · 본문 `Busan-subway-243-Yangsan-station-platform.jpg`(LERK, 2009-02-21, CC BY 3.0, 양산역 2호선 승강장 — 개칭·연장 전 사진 명시). 캡션에 작가·라이선스·촬영 시점 표기.
  - **제휴 CTA**: Trip.com `agoda-stay-yangsan-line-busan-metro`(3개 언어, `#where-to-stay` 직전, 빌드 시 `rel="sponsored nofollow"` 주입). 확인된 Klook 상품 연결이 없어 Klook CTA는 넣지 않음.
  - **연결**: `sitemap.xml` 3 URL(hreflang 4종, lastmod 2026-12-24, **361→364**; 파일 끝 삽입) · `search-index.json` 3건(**346→349**) · 가이드 인덱스 EN/JA/zh-TW 각 1줄 · 역링크 6파일: `busan-new-year-countdown-2027` 3개 언어(2호선 양산중앙 종점·양산선 언급) · `gyeongju-day-trip-from-busan` 3개 언어(노포역에서 양산선 환승).
  - **검증(로컬)**: `sh scripts/build-static.sh` exit 0(`search-index coverage ok: 349 entries cover 346 sitemap guide pages`, `Hotel (Trip.com) CTAs injected: 117 placements`) · CI 감사 체인 전부 exit 0(`public-quality-audit public` 369 pages 0 findings, `seo-audit` WARN 14 = 기존과 동일·신규 0, `sitemap-hreflang-audit` 기존 WARN만, `outbound-link-image-audit`, `homepage-food-image-audit`, `image-credit-audit --strict` 0 errors·135 registered, `analytics-navigation-audit`, `build-social-calendar --check`, `social-content-audit`(+--self-test), `language-switch-audit`, `guide-directory-hreflang-audit`, `inject-affiliate-cta --check` 140, `inject-transfer-compare --check`, `inject-agoda-cta --check` 117, `inject-place-maps --check`, `enhance-images --check`, `enhance-social-meta --check public`) · 빌드본 3페이지 h1 1개·JSON-LD(BreadcrumbList·Article·FAQPage) 파싱 ok·FAQ 7문항 화면=JSON-LD 일치·Trip.com CTA 각 1개 주입 · GitHub CI **2/2 SUCCESS**, `MERGEABLE`/`CLEAN`.
- **같은 회차 좋은날 운세 PR [#215](https://github.com/xkrrudfbs45-afk/joeunnal/pull/215)** — 브랜치 `content/ja-2027-oshogatsu-20261224`, 커밋 `3cbcedd`. **`/ja/2027/oshogatsu/` 「2027年 お正月の年中行事カレンダー」 신규**. 元日 1/1(금)·初夢 1/1 밤~1/2 아침(2일 밤 설도 병기)·書き初め 1/2·小寒 1/5 23:10·七草がゆ 1/7·十日戎 1/9~11(宵戎·本戎·残り福)·鏡開き·성인의 날 1/11·小正月 1/15·冬の土用 1/17~2/3·二十日正月·大寒 1/20 16:30·節分 2/3·立春 2/4 10:46·初午 2/8·二の午 2/20. 절기 시각은 국립천문대 「令和9年(2027)暦要項」 링크 표기. 지역차 명시(松の内 関東 1/7·関西 1/15, 鏡開き 関東 1/11·関西 1/15 또는 1/20·京都 일부 1/4, 初午는 구력·3월에 하는 곳 있음, どんど焼き 일정은 지역별). FAQ 7문항 화면=FAQPage JSON-LD 일치, ¥480 CTA(`/ja/2027/#s27`), `あなた`·`您` 0건. JA 2027 기존 8페이지(hatsumode·setsubun·rokuyo·kaiunbi·kinun·renai·risshun·tosiotoko) 하단 내비에 「2027年のお正月カレンダー」 링크 추가(PR #195가 건드리는 `ja/2027/index.html`·`eto/*`·`samjae`는 제외). **`public/sitemap.xml`·`api/`·결제 코드 미변경**. `node --test` **145 pass**, `sns-dry-lint` exit 0. Vercel preview·CI test 확인 중.

### Claude 남은 일
1. **PR #978 리뷰·머지 판단** — 도시철도 양산선 3개 언어 신규 가이드 + Commons 사진 2장(신규 verified) + Trip.com CTA + 사이트맵/검색인덱스/가이드 인덱스 + 역링크 6파일. 머지·배포 후 `/guides/yangsan-line-busan-metro/`(ja/zh-tw) 200·sitemap 364 확인.
2. **좋은날 PR #215 리뷰·머지 판단** — `/ja/2027/oshogatsu/` 신규 + JA 2027 8페이지 역링크(사이트맵 미변경). 금지 시간대(KST 07:00~09:40·19:00~21:40·22:00~23:40) 회피.
3. 이전 항목 그대로: 좋은날 #194·#195(CONFLICTING)·#196, Draft #946·#948·#960, AdSense `go2busan.com` '준비 중'·Ads.txt '승인됨'.
4. **전환 추적**: 12/23에도 `affiliate_click` 0건 → `Affiliate placement` 첫 값은 아직 없음(7일 클릭 2건 모두 not set, #961 배포 전 발생분).
5. 12/31 도시철도 전 구간 연장·증편 시각표 공지(부산교통공사 게시판, 11:00 기준 미공고).

### 다음 회차(12/24 15:00) 확인할 것
- 12/31 도시철도 연말연시 연장·증편 시각표 공지(부산교통공사 게시판) — 나오면 카운트다운·드론쇼·교통카드 가이드에 동시 반영. 양산선 12/31 시각표도 함께 확인.
- 12/25~26 강풍·풍랑·한파 특보 발효 여부(11:00 예보: 25일 오후부터 강풍, 26일 -10~-5/-3~1℃, 울산 앞바다 26일 1.5~4.0m)와 송도·블루라인·드론쇼 운휴 공지.
- 남은 콘텐츠 후보: `guides/huinnyeoul-culture-village/`, `guides/busan-beaches-guide/`, `guides/busan-pyeongyang-naengmyeon/`, 좋은날 1월 시즌 입구 후보.
- 이번 회차 새 소재: 양산선 개통(12/31)·무료 시승(12/30)·드론쇼 12/26 취소 여부.

## 2026-12-24 10:25 KST — 피클: 두 사이트 성장 5대 과제 — Go2Busan 신규 가이드 PR 3건(모네전·겨울 호텔 다이닝·디어벨류) + SEO 정정 PR(이 PR) + 좋은날 TW 光明燈 PR (머지 승인 대기)

- 기준: `main` `415f6eb2`(#973 머지 지점, 12-23 20:42). 10:25 KST 열린 PR은 Draft **#946·#948·#960** 그대로에 오늘 **#974**(모네와 인상파 레플리카展), **#975**(겨울 호텔 다이닝), **#976**(디어벨류), **이 PR(SEO 정정)**이 추가됐다. 4건 모두 `main` 기준 독립 브랜치이며 머지·배포는 하지 않았다.
- **오늘 아침 리서치(`research/daily-candidates.md`, 09:03~09:45) 핵심**:
  - **긴급 공식 공지 없음**: 부산교통공사 최신 2098(12/23) — 12/31 전 구간 연장·증편 시각표 아직 미공고. 광안리 드론쇼 12/26 정기공연(19:00·21:00) 취소·지연 공지 없음. 송도해상케이블카(최신 133)·블루라인파크(최신 idx 1643) 새 운휴 공지 없음.
  - **도시철도 양산선 12/31 개통**(부산시 보도자료 2026-12-11): 노포~북정 11.43km·7역·약 25분, 정식 영업운행 2026-12-31(목) 첫차 노포 05:15·북정 05:16, 개통식 12/30 14:00 양산중앙역 야외무대. 1호선 노포 연결, 2호선은 양산역~양산중앙역 연결 구간. ⚠️ **국문 보도자료("양산중앙역 연결")와 영문 번역("transfer … at Yangsan Station")의 환승역 표기가 혼재** — 게시 전 부산교통공사 노선도·공지로 재확인 필요. 역명 7개(노포–사송–내송–양산시청–양산중앙–신기–북정)도 제3자 보도 기준, 2호선 종착·운행 변경은 미확인. 사이트·검색 인덱스에 양산선 0건 → 12/31 전 `guides/yangsan-line-busan-metro/` 신규 후보.
  - **날씨(기상청 09:03)**: 발효 특보 없음. 24일 밤~25일 아침 비(5mm 미만) → **25일 오전부터 서해안·밤부터 경상권동해안 강풍**, **26일 -10~-5 / -3~1℃ 한파**, 부산 앞바다 25일 0.5~2.0m·26일 1.0~2.5m, 25일부터 부산 동쪽 해안 너울. 풍랑특보 발표 가능성. 12/26 드론쇼·해상 케이블카·요트·블루라인은 당일 오전 공지 재확인.
  - 기타: Reddit r/koreatravel 새 글 2건은 모두 교통·요금 계산 글 → 새 URL 불필요. 진역밀면·해풍횟집·신창국밥·100.1.Pyeongnaeng 등은 가격·시간 출처 충돌로 보류. 롯데호텔 부산 무궁화·시그니엘 차오란·빌라쥬 드 아난티는 오늘 공식 페이지 재확인 실패 → 이번 콘텐츠에서 제외.
- **이번 PR(SEO·정확성 정정, `seo/food-picks-meta-index-sync-20261224`)**:
  1) `guides/busan-local-food-picks/index.html`: `<title>`(Busan Local Food Guide: Gukbap, Milmyeon & Local Picks) / `og:title`·`twitter:title`(Busan Local Food Picks: Chicken, Nakgopsae, Milmyeon &amp; Market Snacks) / Article `headline`·H1(Busan Local Food Picks: Where to Eat Beyond the Usual List)이 서로 달랐던 것을 **`Busan Local Food: Gukbap, Milmyeon &amp; Local Picks` 한 세트로 정렬**(title·og:title·twitter:title·headline·H1, title은 ` | Go2Busan` 포함 63자). 상단 guide-choice의 "Three pork soup spots chosen by public vote" 링크는 별도 `/guides/busan-local-food-guide/`(38,194표) 페이지로 가는 정상 링크라 건드리지 않았다(오탐).
  2) `assets/data/search-index.json`: `/guides/this-week-in-busan/` EN·JA·zh-TW 3건이 "Busan Events Dec 12–20" 구버전으로 남아 있던 제목·요약·태그를 **라이브 페이지의 `<title>`·description(Dec 17–27)** 에 맞춰 동기화. 함께 `/guides/busan-local-food-picks/` 인덱스 제목도 새 제목으로 정렬(요약은 유지).
- **같은 회차 Go2Busan 신규 콘텐츠 PR 3건** (`sitemap.xml`·`search-index.json`·`agoda-placements.json`·가이드 목록의 삽입 위치를 PR마다 다르게 잡아 서로 충돌하지 않게 설계):
  - **#974** `content/monet-impressionism-busan-2027-20261224` — `guides/monet-impressionism-busan-2027/` EN·JA·zh-TW. 동구 문화플랫폼 《모네와 인상파 : 빛이 머문 순간들》 **레플리카展(약 60점, 제목·첫 문단에 명시)**, 2027-01-02~03-21, 10:00~19:00(입장 마감 18:00), 월요일·2/7·2/10·3/2 휴관, 성인 ₩12,000·청소년 ₩10,000·어린이 ₩9,000, **얼리버드 ₩8,400(판매 2026-12-11~2027-01-01, 사용 ~2027-01-31)**, 무료 도슨트 14:00·15:30·17:00, 부산진역 8번 출구 도보 1분, 부산진역 공영주차장 1시간 무료. Klook `cta-monet-busan-tower`(부산타워 224552, aff_adid 1546323) + Trip.com `agoda-stay-monet-busanjin`, 3개 언어. 사진은 기존 verified `Busan-subway-115-Busanjin-station-8-entrance.jpg`(LERK, CC BY 3.0). 동구 공식 공지 2026-12-24 확인.
  - **#975** `content/winter-hotel-dining-busan-20261224` — `guides/winter-hotel-dining-busan/` EN·JA·zh-TW. 그랜드 조선 부산 팔레드 신(한계심미 코스 ₩200,000/인·2인부터, 돌솥수주우육 ₩130,000, 설해 굴울면 ₩35,000, 12/1~2027-02-28)·아리아(L층, 12/1~2/28, 일부 12/18~1/2 특별 뷔페), 웨스틴 조선 부산 까밀리아(L층, 12/1~2/28, 크리스마스 특선 뷔페 12/24~25 **칠면조 스페셜만** — 서울 아리아의 비프 웰링턴·슈톨렌은 넣지 않음), 파라다이스 호텔 부산 남풍(12/1~2/28)·사까에(12/7~2/28, 런치 코스). 가격 미표기 4곳은 가격을 쓰지 않음. Trip.com `agoda-stay-winter-hotel-dining-haeundae`, 3개 언어. 사진은 기존 verified `Haeundae_Busan_South_Korea_01.jpg`(CC0 1.0)·`Paradise_Hotel_Busan.JPG`(public domain).
  - **#976** `content/dearvalue-haeundae-20261224` — `guides/dearvalue-haeundae/` EN·JA·zh-TW. 디어벨류(해운대구 달맞이길 2-2, 1~3층), 매일 11:00~22:30·평일 15~17시 브레이크(주말 없음)·라스트오더 21:00, **2026-12-24~2027-01-10 예약 방문 와인 2종 30% 할인**, 연말 메뉴 할인(12월 말까지)·신년 메뉴 할인(2027-01-01~31), 전화 051-312-1688·캐치테이블, 건물 내 무료주차(만차 시 1시간 지원). 공식 메뉴 페이지에 가격 미표기 → 가격 미기재. Trip.com `agoda-stay-dearvalue-haeundae`, 3개 언어. 사진은 기존 verified `Dongbaekseom,_Busan_(2).jpg`·`Sky_Capsule_train_at_Haeundae_Blueline_Park,_Busan.jpg`(각 CC BY-SA 4.0).
- **좋은날 운세 PR(같은 회차, `content/tw-2027-guangmingdeng-20261224`)**: TW `/tw/2027/guangmingdeng/` 「2027 光明燈」 신규 — 艋舺龍山寺 공식(2027 丁未年度 網路 2026-11-23 10:00~, 現場 2026-12-03 07:00~, 網路는 카드만·4시간 내 결제·결제 후 48시간 내 환불 신청, 農曆生日·時辰 필수(모르면 吉時), 陽世만 가능), 行天宮은 光明燈 없음(공식 FAQ 「祭元辰」 안내), 松山慈祐宮 116 年度 2027-01-01 접수·正月初九 2027-02-14 08:30 開燈(官網行事表 정리). 금액은 공식 페이지에 없어 단정하지 않음. `public/sitemap.xml`·`api/`·결제 코드 미변경. 열린 PR #194~#196과 겹치는 파일 없음.
- **검증(로컬, CI와 같은 명령)**: 4개 Go2Busan 브랜치 각각 `sh scripts/build-static.sh` exit 0 + `seo-audit`(SEO_AUDIT_STRICT=1)·`public-quality-audit`·`sitemap-hreflang-audit`·`outbound-link-image-audit`·`image-credit-audit --strict`·`language-switch-audit`·`guide-directory-hreflang-audit`·`inject-affiliate-cta --check`·`inject-agoda-cta --check`·`inject-transfer-compare --check`·`inject-place-maps --check`·`enhance-images --check`·`enhance-social-meta --check` 모두 통과. 좋은날은 `node --test` 통과. 머지·배포는 미실시.

### Claude 남은 일
1. **PR #974·#975·#976·이 PR 리뷰·머지 판단** — #974~#976은 모두 `main`(`415f6eb2`) 기준 독립 브랜치이고 `sitemap.xml`·`search-index.json`·`agoda-placements.json`·가이드 목록 EN/JA/zh-TW의 삽입 위치를 PR마다 다르게 잡아 **어느 순서로 머지해도 자동 병합**되도록 설계했다. 이 PR(`search-index.json` this-week 3건·food-picks 제목)은 오늘 다른 PR들이 건드리지 않는 위치만 수정한다. 머지 순서는 자유 — 머지 뒤 남은 PR은 `Update branch`로 `main`을 받아 CI 재확인 권장.
2. **양산선 12/31 개통 글** — 부산교통공사 노선도·공지로 **환승역 표기(양산역 vs 양산중앙역)** 와 역명 7개(제3자 보도 기준)를 재확인한 뒤 `guides/yangsan-line-busan-metro/` 신규 가이드 후보.
3. **12/24 밤~26일 강풍·한파** — 25일 밤부터 경상권동해안 강풍, 26일 낮 영하권(-3~1℃)·부산 앞바다 1.0~2.5m·동해안 너울. 12/26 드론쇼·해상 케이블카·요트·블루라인 운휴 여부는 당일 오전 공지 재확인.
4. 이전 항목 그대로: 좋은날 #194·#195(CONFLICTING)·#196 판단, Draft #946·#948·#960, AdSense `go2busan.com` '준비 중', 12/31 도시철도 전 구간 시각표(미공고).

### 다음 회차(12/24 11:00 이후) 확인할 것
- 12/31 도시철도 연말연시 연장·증편 시각표 공지(부산교통공사 게시판) — 나오면 카운트다운·드론쇼·교통카드 가이드에 동시 반영.
- 12/25~26 강풍·풍랑·한파 특보 발효 여부와 송도·블루라인·드론쇼 운휴 공지.
- 1/1 오륙도 시민 자율 해맞이(07:32)·모네전 얼리버드 판매 마감(1/1), 1/2 모네전 개막 — `this-week-in-busan` 1월호 반영.
- 12/28 해운대 북극곰축제 등록 마감 18:00, 12/30 양산선 개통식 14:00.

## 2026-12-23 18:00 KST — 피클: 부산 미술관(시립미술관·부산현대미술관) 3개 언어 신규 가이드 PR 1건 + 좋은날 TW 開工吉日 PR 1건 (머지 승인 대기)

- 기준: `main` `3a275ce7`(#972 머지 지점, 16:15). 18:05 KST `https://go2busan.com/version.txt` = `3a275ce782ce…`로 일치, 사이트맵 **349 URL**. 열린 PR은 Draft **#960·#948·#946** 3건 그대로에 이번 **#973**이 추가됐고 #973은 #946·#948·#960(docs만 수정)과 파일이 겹치지 않는다. 좋은날 운세는 `origin/main` `c1d4d46`(#212 머지 지점, 사이트맵 101 URL), 열린 PR **#194·#195(CONFLICTING)·#196** 그대로에 이번 18시 회차의 좋은날 PR **#213**이 추가됐다. `main` 직접 머지·배포는 하지 않았다.
- **18:04~18:25 KST 실측·상태 점검**:
  - **부산교통공사**: 공지 목록 최신 **2098(2026-12-23) 「부산도시철도 모바일 앱 회원 혜택 변경 안내」**, 다음 2097(12/23 주민평가위원 모집)·2096(12/22 트리축제 1호선 증편) → **12/31 연말연시 전 구간 연장·증편 시각표는 추가 공고 없음**. 광안역·금련산역 2개 역 시각표만 12/22 드론쇼 공지로 공개된 상태(#970 반영).
  - **기상**: 기상청 특보 통보문 최신 **제12-54호(12/23 13:30)** — 수도권 빗방울·제주 비, **부산 발효 특보 없음**. **17:00 예보 통보문(부산)**: 오늘(23) 밤까지 경남서부 빗방울 / 24일 늦은 오후부터 부산·울산·경남 비(5mm 미만) / 25일 아침까지 부산·울산·경남 가끔 비, 늦은 오후~저녁 경남서부내륙 곳에 따라 비 또는 눈(적설 1cm 안팎) / 26일 맑음 · 종합 "모레부터 기온 하강, 강풍, 풍랑 유의" · 최저/최고 25일 1~6℃·6~9℃, 26일 -10~-6℃·-3~1℃, 27일 -10~-6℃·1~3℃ · 부산 앞바다 파고 25일 0.5~2.0m·26일 1.0~2.5m·27일 0.5~1.5m (울산 앞바다 25일 0.5~2.5m·26일 1.5~3.5m).
  - **운휴·취소 공지 없음**: 송도해상케이블카 최신 133(12/20 해맞이 조기 개장) 그대로 · 해운대블루라인파크 최신 94 / idx 1643(2027 해맞이 특별열차 & 스카이캡슐 조기 운행) 그대로 · 광안리 드론쇼 최신 12/22(도시철도 연장) 다음 12/17(카운트다운) 그대로, **12/26 정기공연 취소·지연 공지 없음**.
  - **GA4(`p561839877`, 18:10 KST '오늘' 부분 반영)**: 이벤트 **247**·총 사용자 **56**·`page_view` 62·`session_start` 59·`first_visit` 56·**`affiliate_cta_view` 22(13명)**·`guide_scroll` 20·`user_engagement` 18·`scroll` 4·`in_page_nav_click` 2·`click` 1·`map_click` 1·`outbound_click` 1·`related_guide_click` 1. **`affiliate_click` 오늘 0건** → `Affiliate placement` 값 수집 표본 없음(12/21 #961 배포 이후 첫 클릭이 아직 없음). 신규 사용자 채널: Direct 29·Organic Search 18·Organic Social 8·AI Assistant 1. 7일 창(12/16~12/22): 이벤트 2,016·사용자 405·`affiliate_click` **2**(11시 확인값과 동일).
  - **AdSense(`pub-6014933023248071`, 18:15 KST)**: `go2busan.com` **'준비 중'**·상태 세부정보 '—'·Ads.txt **'승인됨'**(12/18 22:47 KST) 그대로. `gooddayunse.com` '주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음'(10/26) 그대로.
  - **SNS(18:05 KST, publish-log)**: Instagram `ig-dec20-1223-jp` **12:01 KST** → https://www.instagram.com/p/DhRnYSDFQ2Z/ · `ig-dec20-1223-tw` **13:01 KST** → https://www.instagram.com/p/DhRuP_boAXw/ 발행. Threads `d50-jp-1`(08:00 KST)·`d49-us-2`(08:00, 답글 재시도 후 done)·`d49-tw-1`(09:00) 모두 발행·답글 done. 실패·누락 없음. 오늘 남은 예약: `d50-jp-2`(20:00)·`d49-tw-2`(21:00)·`d50-us-1`(22:00 KST). IG US `ig-dec20-1223-us`는 12/24 02:00 KST 예정.
- **이번 PR 변경 (Go2Busan [#973](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/973), 브랜치 `content/busan-art-museums-20261223`, 커밋 `9dcf1713` + HANDOFF 커밋)**:
  1) **신규 페이지 3개**: `guides/busan-art-museums/`·`ja/guides/busan-art-museums/`·`zh-tw/guides/busan-art-museums/` — 부산시립미술관·부산현대미술관을 묶은 "부산 미술관(무료 실내)" 가이드. 기존 전용 페이지 0건(검색 인덱스로 중복 없음 확인).
  2) **공식 1차 확인값(2026-12-23, 각 미술관 공식 페이지 직접 확인)**:
     - **부산시립미술관**(해운대구 APEC로 58): 화~일 10:00–18:00 · **본관 입장 마감 17:00**(어린이갤러리 17:00, 이우환공간 17:30) · 월·1/1 휴관(월요일이 공휴일이면 다음 날) · **관람료 "현재 한시적 무료"**(관람안내 `index.nm?menuCd=1` 원문 확인. 종료일 미공지, 정상 요금표 본관 성인 ₩5,000·청소년 ₩3,000·통합권 ₩7,000 병기) · 지하철 2호선 **BEXCO(시립미술관)역 5번 출구 약 100m**(오시는길 `index.nm?menuCd=7`) · 버스 BEXCO 31·39·40·63·100·100-1·115-1·141·181·200·307, 올림픽교차로 +1001 · 주차 10분 400원·1일 최고 15,000원(휴관일·1/1 무료) · 대표 051-740-2600(이우환공간 051-740-2601) · 미술정보센터 임시휴실 연장 ~2027.2(11/30 공지, `idx=2417`).
     - **부산시립미술관 현재 전시 5개 + 이우환공간 상설**(공식 현재전시 `listNowClient.nm`): 《재개관 프로젝트 - 유토피안 스테이션》 **2026-12-20~2028-01-01**(야외조각정원·1층 로비, 작품 5점 — 네임리스·전준·류이치 사카모토·아이 웨이웨이·히토 슈타이얼, 전준 작품 추후 공개) · 《안전기지 Safe Base》 2026-09-17~2027-05-30(지하1층 어린이갤러리) · 《그러나 우리는 아직도 이 바다 높은 물결 위에 있다: 1945–1953》 ~2027-02-14 · 《퓨쳐뮤지올로지》·《이 모든 어제의 미술관에게》 ~2027-03-14 · 이우환 공간 상설전시.
     - **부산현대미술관**(사하구 낙동남로 1191): 화~일 10:00–18:00(입장 마감 17:30) · 월·1/1 휴관(월요일이 공휴일·연휴면 익일; 비엔날레 기간 운영일 변경 가능) · **무료(일부 기획전·특별전 유료)** · 편의(수유실 B1, 물품보관함 1F, 유아차·휠체어 1F, 뮤지엄숍 1F 17:30 마감/17:40 결제) · 1호선 **하단역 3번 출구 → 하단역환승센터에서 명지 방향 버스** → 부산현대미술관 정류소(Visit Busan: 3·55·58·58-1·58-2·61·124·128-1·161·171) · 주차 10분 100원·1일 2,400원(09:00–19:00, 요일제·5부제, 주말 혼잡) · 051-220-7400(학예연구실 051-220-7355).
     - **부산현대미술관 현재 전시**(`exhibition01`): 《세상은 어떻게 읽히는가》 **2026-12-11~2027-03-28**(전시실 2·3 지하1층, 4 1층; 작가 61명(팀)·약 250점, 시 보도자료 12/10 약 280점; **무료** — 부산시 보도자료) · 《2026 부산현대미술관 플랫폼_공생 직조》 2026-12-11~2027-03-07(전시실 5, 2층) · 《Re: 새-새-의자》·《패트릭 블랑: 수직정원》 상설.
  3) **사진(Commons, CC BY-SA 4.0)**: 커버·og `Tiered_garden_at_the_Busan_Museum_of_Art.jpg`(Bubbahotepblues, 2018-11-04, **신규 verified**) · 본문 `Autumn_leaves_outside_the_Busan_Museum_of_Art.jpg`(기존 verified) · `Museum_of_Contemporary_Art_Busan_at_Busan_Biennale_2018.jpg`(Jiihyun0313, 2018-09-25, **신규 verified**). 시립미술관 건물 정면 사진은 사용하지 않음(FoP 주의). 캡션에 작가·라이선스 표기.
  4) **제휴 CTA(기존 verified 상품만)**: Klook `cta-art-museums-xthesky` — BUSAN X the SKY **activity 81280**, `aff_adid=1546323`, `#nearby` 직전, 3개 언어 · Trip.com `agoda-stay-art-museums-haeundae` — `#where-to-stay` 직전, 3개 언어.
  5) **연결**: `sitemap.xml` 3 URL(hreflang 4종, lastmod 2026-12-23, **349→352**) · `assets/data/search-index.json` 3건(**334→337**) · 가이드 목록 EN/JA/zh-TW 각 1줄(관광 스폿 섹션) · 역링크 13파일: `busan-rainy-day-guide`/`ja/guides/rainy-day`/`zh-tw/guides/rainy-day`, `hamilton-busan-winter-shows-2026` 3언어, `bts-in-busan` 3언어, `this-week-in-busan` 3언어, `busan-autumn-foliage`(EN).
  6) **#972 미반영분 동기화**: #972가 제목·설명을 바꾸면서 `search-index.json`을 건드리지 않은 저CTR 5개 페이지의 인덱스 제목·요약을 새 `<title>`·description으로 동기화(zh-TW·JA 광안리 드론쇼, EN bts-in-busan, zh-TW 크리스마스빌리지, zh-TW 광안리 동네 가이드).
- **좋은날 운세 PR [#213](https://github.com/xkrrudfbs45-afk/joeunnal/pull/213)** — 브랜치 `content/tw-2027-kaigong-20261223`, 커밋 `9ee5ac3`. **TW `/tw/2027/kaigong/` 「2027 開工吉日與開工日」 신규**(사이트맵·`api/`·가격·결제 코드 미변경, #194·#195·#196과 겹침 없음). 행정원 인사행정총처 116년(2027) 정부행정기관 사무일력표(2026-05-21 공고): 춘절 연휴 2/4~2/10 7일·**정부기관 開工 2/11(목) 정월 초6**·2/9·2/10 보충휴무·보상근무 없음. 민속 정월 초5 **2/10(수)** 개시·재물신. 공개 농민력 사이트 여러 곳 교차(2026-12-23, 판본 차이 명시): 2월 宜開市 2/1·2/5·2/8·2/14·2/23·2/26, 3월 3/1·3/4·3/8·3/9·3/13 / **2/10·2/11 여러 자료에서 忌開市** / 축살 2/8 鼠·2/14 馬·2/23 兔·2/26 馬 등. 섹션: 선요결·춘절 행사력 표·宜開市 표·띠 축·세 가지 선택·開工 배배·길상어·연차 팁·2027 링크·FAQ 7문항(화면=`FAQPage` JSON-LD)·`NT$99` 리포트 CTA(`/tw/2027/#s27`). 역링크 11파일(TW 2027 index·guonian·caiwei·kaoyun·tianshe 2곳·caiyun·ganqing·lucky-color·zodiac·an-taisui·lichun). `您` 0건. **`node --test` 145 pass**, `sns-dry-lint` exit 0.
- **검증(Go2Busan #973)**: `sh scripts/build-static.sh` exit 0(`search-index coverage ok: 337 entries cover 334 sitemap guide pages`, `affiliate-cta: injected 137/137`, `Hotel (Trip.com) CTAs injected: 105 placements`, `sitemap lastmod ok`) · CI 감사 체인 전부 exit 0(`public-quality-audit public` 357 pages 0 findings, `seo-audit` WARN 14 = 기존과 동일·신규 0, `sitemap-hreflang-audit` 기존 WARN 3건만, `outbound-link-image-audit`, `homepage-food-image-audit`, `image-credit-audit --strict` 0 errors, `analytics-navigation-audit`, `build-social-calendar --check`, `social-content-audit`, `language-switch-audit`, `guide-directory-hreflang-audit`, `inject-affiliate-cta --check` 137, `inject-transfer-compare --check`, `inject-agoda-cta --check` 105, `inject-place-maps --check`, `enhance-images --check`, `enhance-social-meta --check public`) · 빌드본 3페이지 h1 1개·JSON-LD(BreadcrumbList·Article·FAQPage) 파싱 ok·FAQ 8문항 화면=JSON-LD 일치·Klook/Trip.com CTA 각 1개 주입 확인 · GitHub CI **2/2 SUCCESS**, `MERGEABLE`/`CLEAN`. 로컬 Playwright 없음 → 레이아웃은 GitHub CI `Rendered layout`에서 확인(#973에서 SUCCESS).

### Claude 남은 일
1. **PR #973 리뷰·머지 판단** — 부산 미술관 가이드 3개 언어 신규 + X the SKY Klook 81280·Trip.com CTA + Commons 사진 2장(신규 verified) + 사이트맵/검색인덱스/가이드 목록 + 역링크 13파일 + #972 검색인덱스 동기화 + HANDOFF. 머지·배포 후 `/guides/busan-art-museums/`(ja/zh-tw) 200·sitemap 352 반영 확인.
2. **좋은날 PR #213 리뷰·머지 판단** — TW `/tw/2027/kaigong/` 신규 + 역링크 11파일(사이트맵 미변경). 머지 후 `/tw/2027/kaigong/` 200 확인. 금지 시간대(KST 07:00~09:40·19:00~21:40·22:00~23:40) 회피.
3. 이전 항목 그대로: 좋은날 #194·#195(CONFLICTING)·#196, #946·#948·#960 판단, AdSense `go2busan.com` '준비 중'·Ads.txt '승인됨'.
4. **전환 추적**: 12/23 GA4에 `affiliate_click` 0건(18:10 부분 반영). 12/24 오전 7일 창에서 `affiliate_click`과 `Affiliate placement` 첫 값 확인.

### 다음 회차(12/23 21:30 SNS 체크 / 12/24 09:00 아침) 확인할 것
- 오늘 남은 SNS 예약: `d50-jp-2`(20:00)·`d49-tw-2`(21:00)·`d50-us-1`(22:00 KST), IG `ig-dec20-1223-us`(12/24 02:00 KST).
- 부산교통공사 12/31 전 구간·1·3·4호선 시각표(18:05 미공고), 광안리 12/17 공지 교통통제·와이파이 빈칸.
- 12/25~26 강풍·풍랑·한파 특보 발효 여부(17:00 통보문: 25일 오후부터 강풍·풍랑 유의, 26일 아침 -10~-6℃)와 12/26 드론쇼·송도·블루라인 운휴 공지.
- 12/24: 트리축제 1호선 8회 증편, 메리 남포(15~17시 노래자랑), 낙낙데이(17~21시), 해운대 크리스마스 콘서트.
- 남은 콘텐츠 후보: `guides/monet-impressionism-busan-2027/`(1/2 개막), `guides/huinnyeoul-culture-village/`, `guides/busan-beaches-guide/`, `guides/busan-pyeongyang-naengmyeon/`.

## 2026-12-23 11:00 KST — 피클: 12/31 2호선 연장 시각표(광안·금련산) 긴급 반영 PR + 해운대 북극곰축제 3개 언어 신규 가이드 PR + 좋은날 六曜·大安 캘린더 PR

- 기준: `main` `6e08cb6a`(#969 머지 지점). 11:04 KST `https://go2busan.com/version.txt` = `6e08cb6a…`로 일치. 열린 PR은 Draft **#960·#948·#946** 그대로에 오늘 **#970**(긴급 정정)·**#971**(신규 가이드)이 추가됐고 두 PR은 파일이 겹치지 않는다. 좋은날 운세는 `origin/main` `fa5fdd77`(#210 머지 지점), 열린 PR **#194·#195(CONFLICTING)·#196** 그대로에 오늘 **#211**(`/ja/2027/rokuyo/`)이 추가됐다. `main` 직접 머지·배포는 하지 않았다.
- **이번 회차 PR**:
  1. Go2Busan [#970](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/970)(브랜치 `fix/countdown-metro-kgs-20261223`, 커밋 `0bc85837`) — 긴급 정정 + 시즌 행사 + QA 수정. CI success·MERGEABLE/CLEAN.
     - `busan-new-year-countdown-2027` EN·JA·zh-TW: 12/22 광안리 드론쇼 공지 「부산 도시철도 연장 운행 안내 (광안역·금련산역)」의 카드뉴스 2장을 직접 판독해 **2027-01-01(금) 광안역·금련산역(2호선) 발차 시각표**를 표로 추가(광안역 장산 00:03:30~01:47:30·양산중앙 00:22:00~01:10:00, 금련산역 장산 00:01:55~01:45:55·양산중앙 00:23:45~01:11:50, 2·4·6·8회 호포행). **2개 역만 공개·타역/타노선 미공고·서면 1호선 환승 미확인·혼잡 시 조정 가능** 명시, 작년 값 대입 금지 유지. FAQ(화면=JSON-LD)·출처·편집 주석·sitemap lastmod(12-20→12-23) 갱신.
     - `korea-grand-sale-2027` EN·JA·zh-TW + `this-week-in-busan` EN·JA·zh-TW: **공식 KGS 페이지가 오늘 개막일에 12:00–20:00(기간 중 무휴) 공개** → '추후 안내' 문구를 공식 값으로 정리(비짓부산과 일치), 프로그램 목록 반영. `this-week`에 **12/24 부네치아 낙낙데이**(부산시 추진계획: 17:00–21:00·낙화 19:00·셔틀 각 2대, 도로 통제는 시 12/22 발표 보도 기준)·**메리 남포**(부산시설공단 12/22 발표 보도 기준, 원문 미확인 명시) 추가.
     - EN `guides/busan-local-food-picks/`: `public-vote shortlist` 문구 → editorial selection으로 수정, 합천일류돼지국밥(사상구) vs 합천국밥집(용호동, 남구) 혼동 방지 문장 보강. `busan-neighborhood-food-guide`의 “personally visited” 링크 문구도 모순이라 함께 수정.
  2. Go2Busan [#971](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/971)(브랜치 `content/haeundae-polar-bear-festival-20261223`, 커밋 `bf32a391` + HANDOFF 커밋) — **제40회 해운대 북극곰축제 3개 언어 신규 가이드**(`guides|ja|zh-tw/guides/haeundae-polar-bear-festival-2027/`). 2027-01-16~17 해운대해수욕장, **등록 마감 2026-12-28(월) 18:00**, 1인 30,000원, Event-us(개인 139906·단체 139913·1km 139919·스타터 139920·서포터즈 139921), KIT(T셔츠·수모·메쉬백·손목밴드·북극곰 카드·핀버튼), 손목밴드 사전 우편·착용자만 입수, 1km 동행수영 08:00–10:00·5인 이상 팀 조건, 부산시보 영문(12/17)·Visit Busan `dataSid=6534` 기준. Klook `cta-polar-bear-blueline`(activity 133293) + Trip.com `agoda-stay-polar-bear-haeundae` CTA, 커버 사진 `Haeundae_Busan_South_Korea_01.jpg`(CC0, 기존 verified·행사 사진 아님 명시), 사이트맵 3 URL·검색 인덱스 3건(331→334)·가이드 인덱스 3줄·역링크(`haeundae-neighborhood-guide` 3언어, `busan-winter-travel-guide` 3언어 문단). FAQ 7문항. CI success·MERGEABLE/CLEAN.
  3. 좋은날 운세 [#211](https://github.com/xkrrudfbs45-afk/joeunnal/pull/211)(브랜치 `content/ja-2027-rokuyo-20261223`, 커밋 `b1260c8`) — **JA `/ja/2027/rokuyo/` 2027年 六曜・大安カレンダー**. 365일 六曜를 음력 월·일로 계산(2027년 윤달 없음), 大安 연간 60일 월별 표, 六曜 결정 규칙·NDL 일반 해석 표·月別 달력 12개·FAQ 7문항(화면=JSON-LD). こよみ帖 2027년 1·2·3·5·12월과 음력 날짜까지 대조 일치. JA 2027 페이지 7곳에 내부링크 추가(PR #195가 건드리는 `ja/2027/index.html`·`eto/index.html`은 충돌 방지로 제외). 사이트맵 미변경(오픈 PR 충돌 방지). `node --test` 145 pass.
- **11:04~11:45 KST 실측·점검**:
  - **GA4(`p561839877`) 12/22 하루 전체**: 이벤트 **285**·총 사용자 **57**·`page_view` 65·`session_start` 59·`first_visit` 57·`user_engagement` 35·**`affiliate_cta_view` 32(19명)**·`guide_scroll` 26·`click` 3·`outbound_click` 3·`scroll` 3·`lang_suggest_click` 1·`related_guide_click` 1. **`affiliate_click` 0건**. 7일 창(12/16~12/22): 이벤트 2,016·사용자 405·`page_view` 478·`affiliate_cta_view` 157(92명)·`affiliate_click` 2(2명).
  - **신규 측정기준 3종(12/22)**: `Affiliate partner` = klook 22(17명)·agoda 10(10명), **(not set) 0**. `Affiliate CTA position` = middle 14(11명)·top 13(12명)·bottom 5(4명), **(not set) 0** → 12/22 `affiliate_cta_view` 32건 전부 값이 채워짐(직전 7일 146건 중 134건 not set이었음). `Affiliate placement`는 `affiliate_click`에만 붙는데 **12/21 #961 배포 이후 클릭이 없어 7일 창 클릭 2건 모두 (not set)** — 아직 수집 표본 없음.
  - **Search Console(`sc-domain:go2busan.com`, 7일 12/15~12/21, 3시간 전 업데이트)**: 클릭 **167**·노출 **6,946**·CTR **2.4%**·평균 **10위**. 12/22 데이터는 아직 미반영.
  - **노출 대비 CTR 낮은 페이지(7일)**: `/zh-tw/guides/gwangalli-drone-show-viewing-tips/` 2클릭/431노출 **0.5%**(9.1위) · `/guides/bts-in-busan/` 3/263 1.1%(4.1위) · `/guides/busan-cherry-blossoms/` 1/118 0.8% · `/zh-tw/guides/gwangalli-neighborhood-guide/` 1/91 1.1%(14.4위) · `/ja/guides/gwangalli-drone-show-viewing-tips/` 1/90 1.1% · `/zh-tw/guides/christmas-village-busan-2026/` 1/67 1.5%(3.7위). 상위 검색어: busan new year countdown 2027(3클릭/10노출), 釜山鯊魚還在嗎(1/25), busan countdown 2027(1/12), busan christmas market(1/10). → 다음 15·18시 점검에서 제목·설명 개선 후보로 검토.
  - **AdSense(`pub-6014933023248071`)**: `go2busan.com` **'준비 중'**·상태 세부정보 '—'·Ads.txt **'승인됨'**(12/18 22:47) 그대로. `gooddayunse.com` '주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음'(10/26) 그대로.
  - **SNS 자동게시(Threads)**: 12/23 08:00 KST `d50-jp-1` 발행·답글 done, `d49-us-2` 본문 발행 후 링크 답글 **`400: Fatal` → `retry_pending`** → **08:30 KST 다음 실행이 새 컨테이너로 자동 재시도해 성공**(`reply_attempts` 2, reply `18066339677807941`, publish-log `threads-state` `35ce5a27`). 09:00 `d49-tw-1` 발행·답글 done(18205579783389994). 11:00 실행은 due 없음. 오늘 오전 실행 중 08:00 워크플로만 답글 400 때문에 exit 1로 표시됐고 재시도로 해소. `d50-tw-1`이라는 슬롯은 없음(오늘 트위터리얼은 `d49-tw-1` 09:00).
  - **부산교통공사**: 게시판 최신 **2097(12/23) 주민평가위원 공개모집** → **12/31 연장·증편 시각표는 공식 게시판에 아직 미공고**(11:30). 광안역·금련산역 2개 역 시각표만 드론쇼 공지로 공개(PR #970).
  - **코리아그랜드세일 부산 웰컴센터**: 공식 페이지(ko·en) 오늘 개막일 **12:00–20:00(기간 중 무휴)** 공개 → 비짓부산(12:00–20:00)과 일치. 프로그램도 게시(AI K-여행 큐레이션 키오스크, K-Weekly 5회차 12.23~2.13, 장바구니 챌린지, NAVER 지도 찜 이벤트, 전용 쿠폰 패키지, 당일 5만 원 이상 영수증 이벤트).
  - **기상**: 특보 통보문 최신은 제12-53호(서울·인천·경기 빗방울) — **부산 발효 특보 없음**. 11:00 예보 통보문: **25일 오후부터 기온 하강·강풍·풍랑 유의**, 부산 앞바다 25일 0.5~2.0m·26일 1.0~2.5m, 26일 아침 -9~-5℃·낮 -3~1℃.
  - **송도해상케이블카** 최신 133(12/20 해맞이 조기개장) 그대로·운휴 없음 · **해운대블루라인파크** 최신 1643 그대로·운휴 없음 · **광안리 드론쇼** 최신 12/22 연장운행 공지, **12/26 취소·지연 공지 없음**.
  - **Draft #946**: 12/23 05:37 KST 마지막 코멘트(신창국밥 브랜드·지점 혼동, 수정동 밀면·초량·남천 조사; EN `public-vote shortlist` 문구 수정·zh-TW 중복 작업 금지 권고). → EN 문구는 PR #970에서 반영.
- **Claude 남은 일**:
  1. **PR #970 리뷰·머지 판단(긴급 정정)** — 12/31 도시철도 시각표(2개 역)·KGS 12:00–20:00·12/24 낙낙데이/메리 남포·food-picks 문구. 머지·배포 후 `busan-new-year-countdown-2027` 3개 언어 표·`korea-grand-sale-2027`·`this-week-in-busan`·`busan-local-food-picks` 200 확인.
  2. **PR #971 리뷰·머지 판단** — 해운대 북극곰축제 3개 언어 가이드(등록 마감 **12/28 18:00** 전 배포되면 검색·SNS 소재로 좋음) + Klook Blueline·Trip.com CTA + 사이트맵 346→349 URL.
  3. **좋은날 PR #211 리뷰·머지 판단** — `/ja/2027/rokuyo/`(사이트맵 미변경, #194·#195·#196과 겹침 없음; 금지 시간대 KST 07:00~09:40·19:00~21:40·22:00~23:40 회피). 머지 후 `/ja/2027/rokuyo/` 200 확인, 사이트맵 등록은 오픈 PR 정리 후.
  4. 이전 항목 그대로: 좋은날 #194·#195(CONFLICTING)·#196, #946·#948·#960 판단, AdSense `go2busan.com` '준비 중'·Ads.txt '승인됨'.
- **다음 회차(15:00) 확인할 것**:
  - 부산교통공사 12/31 전 구간·1·3·4호선 시각표(11:30 미공고), 광안리 12/17 공지 교통통제·와이파이 빈칸.
  - 12/25~26 강풍·풍랑·한파 특보 발효 여부, 송도·블루라인·광안리 12/26 드론쇼 운휴·취소 공지.
  - GA4 12/23 데이터(오전)와 `affiliate_click` 발생 여부 → 첫 클릭이 생기면 `Affiliate placement` 값 확인.
  - Search Console 12/22 반영 여부.
  - 남은 P1/P2 후보: `guides/busan-art-museums/`(부산시립미술관·부산현대미술관 무료), `guides/monet-impressionism-busan-2027/`(1/2 개막, 동구 문화플랫폼), `guides/huinnyeoul-culture-village/`, `guides/busan-beaches-guide/`, `guides/busan-pyeongyang-naengmyeon/`.

## 2026-12-22 18:00 KST — 피클: 국립해양박물관(영도) 3개 언어 신규 가이드 PR 1건 + 실측 점검

- 기준: `main` `6cf00159`(#968 머지 지점, 16:24). 18:04 KST `https://go2busan.com/version.txt` = `6cf00159…`로 일치. 열린 PR은 Draft **#960·#948·#946** 3건 그대로에 이번 **#969**가 추가됐고 파일이 겹치지 않는다. 좋은날 운세는 `origin/main` `5b3b7f4e`(#209 머지 지점), 열린 PR **#194·#195(CONFLICTING)·#196** 그대로. `main` 직접 머지·배포는 하지 않았다.
- **이번 회차 PR**: Go2Busan [#969](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/969)(브랜치 `content/national-maritime-museum-20261222`, 커밋 `947afecf` + HANDOFF 커밋) — `guides/national-maritime-museum-busan/`·`ja/guides/national-maritime-museum-busan/`·`zh-tw/guides/national-maritime-museum-busan/` 신규 + Visit Busan Pass Klook 81576 CTA + Trip.com 숙소 CTA + 사진 2장 신규 verified + 사이트맵/검색 인덱스/가이드 인덱스 + 역링크 13파일.
- **18:04~18:20 KST 실측·상태 점검**:
  - **부산교통공사**: 공지 목록 최신 **2096(2026-12-22) 「12.24.(목), 트리축제 행사일 1호선 열차 증편운행 알림」** 그대로 → **12/31 연말연시 연장·증편 시각표는 아직 미공고**(18:10).
  - **코리아그랜드세일 부산 웰컴센터**(12/23 개막): 공식 `en.koreagrandsale.co.kr/welcomecenter_busan`(18:10 확인) 운영시간 여전히 **"Details will be announced at a later date"**. 장소 광복로 분수광장, 기간 12/23~2/13 그대로.
  - **기상**: 기상청 특보 현황(18:02 기준) **발효 중 특보 없음**(2026-12-21 22:00 발표분, '없음'). 17:00 예보 통보문: **글피(25일)~그글피(26일) 기온 하강·강한 바람·해상 풍랑 유의**, 부산 앞바다 파고 25일 **0.5~2.0m**·26일 **0.5~2.0m**(오늘~24일 0.5~1.0m), 25일 아침 최저 -1~4℃·낮 최고 6~9℃, 26일 아침 -9~-4℃·낮 최고 -3~1℃. Apple Weather(수영구 18:03): 25일 낮 바람 18km/h·밤 25km/h, 26일 27km/h, 25일 강수확률 70%, 현재 5℃ 맑음. 미세먼지 보통.
  - **송도해상케이블카**: 공지 최신 **133(12/20) 2027년 1월 1일 해맞이 조기 개장**·132(11/17) 동계 영업시간 → **운휴 공지 없음**. 오늘 09:00~20:00(매표 마감 19:30). **해운대블루라인파크**: 최신 공지 1643(12/14 해맞이 특별 열차) 그대로 → **운휴 없음**, 오늘 해변열차·스카이캡슐 정상운행(마지막 열차 19:00·스카이캡슐 18:00).
  - **SNS(18:05 KST)**: Instagram `ig-dec20-1222-jp` **12:01 KST 발행**(https://www.instagram.com/p/DhPCk42nI38/) · `ig-dec20-1222-tw` **13:01 KST 발행**(https://www.instagram.com/p/DhPJbPIjD90/), 실패 0. Threads 오늘 `d49-jp-1`(08:01)·`d48-us-2`(08:01)·`d48-tw-1`(09:00) 발행·답글 모두 done, 실패 0. GitHub Actions 최근 실행 모두 success. 오늘 남은 예약: `d49-jp-2`(20:00)·`d48-tw-2`(21:00)·`d49-us-1`(22:00 KST).
  - **GA4(`p561839877`)**: **12/22 '오늘' 데이터가 부분 반영**(18:05 기준) — 이벤트 **145**·총 사용자 **28**·`page_view` 34·`first_visit` 28·`session_start` 28·`user_engagement` 18·`affiliate_cta_view` 16(11명)·`click` 2·`outbound_click` 2·`scroll` 2·`related_guide_click` 1. **`affiliate_click` 0건**(18:05까지) → 이벤트 보고서 'Affiliate placement' 열은 전부 `(not set)`, 값 수집 표본 없음. 7일 창(12/15~12/21)은 이벤트 2천·활성 사용자 408·총 사용자 409 그대로.
  - **Search Console(`sc-domain:go2busan.com`, 18:05 KST)**: 차트 12/20까지 반영. 최근 28일 클릭 **688**·노출 **31,486**·CTR **2.2%**·평균 **12.5위**(오전 7일 12/14~20: 클릭 181·노출 6,727·CTR 2.7%·10.2위).
  - **AdSense(`pub-6014933023248071`, 18:06 KST)**: `go2busan.com` **'준비 중'**·상태 세부정보 '—'·Ads.txt **'승인됨'**(12/18 22:47) 그대로. `gooddayunse.com` '주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음'(10/26) 그대로.
  - **웹 발굴(오늘)**: ① 부산시설공단 **'2026 메리 남포! 크리스마스 축제'** 12/23~24 남포지하도상가 BISCO갤러리 광장(23일 14~17시 크리스마스 작은 음악회, 24일 15~17시 시민 노래자랑, 23~25일 구매 사은행사) ② 부산시 **'제2회 부네치아 낙낙데이'** 12/24 17:00~21:00 장림포구(낙화놀이 19:00~20:00, 23일 0시~25일 12시 일부 도로 통제, 1호선 신평역·다대포해수욕장역↔부산씨푸드플랫폼 셔틀버스). 둘 다 오늘 자 공단·시 발표를 보도한 기사와 부산시 카카오톡 채널 기준이며 부산시·공단 원문 페이지는 직접 열지 못함(부산시 누리집 504) → **이번 회차 사이트 반영은 보류**, 다음 회차 1차 원문 확인 후 `this-week-in-busan` 반영 검토.
- **이번 PR 변경(Go2Busan #969)**:
  1) **신규 페이지 3개**: `guides/national-maritime-museum-busan/`·`ja/guides/national-maritime-museum-busan/`·`zh-tw/guides/national-maritime-museum-busan/` — 국립해양박물관(영도 동삼동) 통합 가이드.
  2) **공식 1차 확인값(2026-12-22 18:00~18:20 KST, mmk.or.kr 공지 페이지·Visit Busan·한국관광공사 무장애·Visit Busan Pass 공식 목록 직접 확인)**: 주소 영도구 해양로301번길 45 · 문의 051-309-1900 · **화~금 09:00~18:00(입장 마감 17:30) / 토·일·공휴일 09:00~19:00(입장 마감 18:30) / 매주 월요일 휴관(월요일이 공휴일이면 다음 평일)** · 해양도서관 화~일 09:00~17:30 · 어린이박물관 화~일 10:00~17:00(4~9월 주말·공휴일 18:20) · **상설전시·수족관 무료, 4D영상관·유료 특별전만 별도** · **4D영상관(공식 공지)**: 당일 현장 발권만(예약 불가), 약 15분·20분 간격, 개인 ₩5,000 / 단체(15인 이상) ₩4,000 / 다자녀 ₩4,000(가족관계증명서+신분증) / 장애인·국가유공자 ₩2,000(카드 지참) · **어린이박물관**: 개인은 2층 안내데스크 현장 선착순, 단체는 방문 2일 전 전화예약·평일 한정(051-309-1902) · **상설 전시해설**: 1일 2회 11:00·14:00(시작 10분 전 마감), 내국인 현장 선착순 회당 30명, **외국인은 방문 5일 전까지 전화문의(051-309-1902)** — 해설 언어는 공지에 없어 단정하지 않고 전화 확인 안내 · 단체 30인 이상 1·2층 안내데스크 신청(051-309-1901) · **공식 누리집 잠정 중단**: 2026-10-26부터 보안 조치로 웹서비스 중단, “점검 및 정비 완료 시까지” 재개 일정 미정(블로그의 '12/28' 날짜는 공지에 없어 쓰지 않음), 기존 예약은 예약 내역대로 이용하되 현장 안내에 따름 · **교통(Visit Busan)**: 1호선 남포역 6번 출구 → 186·66번 버스 → 국립해양박물관 하차, 주차장 유료(요금표는 사이트 중단으로 미확인 → 금액 미표기) · **무장애(한국관광공사 12/18 수정)**: 단차 없는 주출입구, 휠체어 대여(무료), 엘리베이터, 장애인 화장실·주차 9면, 점자·촉각모형, 2층 유모차 대여, 수유실, 4D영상관 휠체어석 · **아르떼뮤지엄 부산과 약 1.1km(OSM 지도 거리)·도보 약 15분(자체 추정 명시)** · **특별전**: 「바닷길이 바꾼 세계: 유럽과 동아시아의 해상무역」 2026-12-01~2027-02-28, 2층 기획전시실, 규슈국립박물관 소장 「남만병풍」 2026-12-01~2027-01-13 공개(해양수산부 11/27) — 요금은 해수부 자료에 없어 “부산시 행사 달력 기준 무료, 현장 확인”으로 표기.
  3) **Visit Busan Pass**: 공식 명소 목록(12/22) **Korea National Maritime Museum 4D Theater = FREE, BLUE(B그룹)**. 24H/48H 1회 무료, BIG3/BIG5는 B그룹 슬롯 1개. 패스 무료 대상은 4D영상관뿐(상설전시는 원래 무료)임을 명시.
  4) **제휴 CTA**: Klook `cta-national-maritime-museum-vbp`(Visit Busan Pass activity **81576**, aff_adid 1546323, `#pass` 섹션 직전 3개 언어) + Trip.com 숙소 `agoda-stay-national-maritime-museum-yeongdo`(`#where-to-stay` 직전 3개 언어).
  5) **사진(신규 verified 2장)**: 커버·og `Ship_for_Joseon_Tongsinsa,_collections_of_National_Maritime_Museum,_South_Korea_02.JPG`(HappyMidnight, 2013-02-14, CC BY-SA 3.0, 1811년 조선통신사선 1/2 복원 모형) · 본문 `Aquarium_exhibit_at_the_National_Maritime_Museum_of_Korea,_Busan.jpg`(VN.NguyenDucDuy, 2026-04-30, CC BY-SA 4.0, 수족관 전시). Commons 건물 외관 자유 라이선스 사진은 없음(FOP 주의). 검색 중 나온 `National_Maritime_Museum_(47305851172).jpg`(마이크 프린스)는 런던 그리니치 국립해양박물관 사진이라 제외, `National_Maritime_Museum_(16921567439).jpg`는 목포 국립해양문화재연구소 사진이라 제외.
  6) **연결**: `sitemap.xml` 3 URL(hreflang 4종, lastmod 2026-12-22, **343→346**) · `search-index.json` 3건(**328→331 entries cover 328 sitemap guide pages**) · 가이드 인덱스 3개 언어 각 1줄 · 역링크 13파일: `arte-museum-busan` 3개 언어(본문 'Around it' + 관련 가이드), `yeongdo-one-day` EN·zh-TW, `yeongdo-half-day` EN·JA·zh-TW, `busan-rainy-day-guide` EN·JA·zh-TW(본문 외부 mmk 링크 2곳 → 내부 가이드 링크, 출처 목록 외부 링크는 유지), `busan-with-kids` EN·JA·zh-TW, `visit-busan-pass-guide` EN·zh-TW(B그룹 혜택 문단 추가).
  7) **미검증으로 뺀 것**: 주차 요금액·4D 키 제한(100cm)·어린이박물관 회차별 정원/시간표·전시해설 언어·12/28 사이트 재개일 — 공식 공지에서 확인되지 않아 쓰지 않음.
- **검증**: `sh scripts/build-static.sh` exit 0(`affiliate-cta: injected 131/131`, `Hotel (Trip.com) CTAs injected: 99 placements`, `search-index coverage ok: 331 entries cover 328 sitemap guide pages`, `sitemap lastmod ok`) · CI 감사 체인 exit 0(`public-quality-audit public` 351 pages 0 findings, `seo-audit` 신규 3페이지 ERROR/WARN 0 — EN 타이틀을 `National Maritime Museum Busan: Hours, Fees & 4D | Go2Busan`(63자)으로 축약, JA 깨진 `/ja/guides/visit-busan-pass-guide/` 링크 3곳을 Visit Busan Pass 공식 URL로 교체 후 해소, `sitemap-hreflang-audit`의 `busan-december-winter-events` 3건 WARN은 main에도 있는 기존 항목, `outbound-link-image-audit`, `homepage-food-image-audit`, `image-credit-audit --strict` 0 errors, `analytics-navigation-audit`, `build-social-calendar --check`, `social-content-audit`, `language-switch-audit`, `guide-directory-hreflang-audit`, `inject-affiliate-cta/transfer-compare/agoda-cta/place-maps --check`, `enhance-images/enhance-social-meta --check public`, `node --check assets/js/analytics.js`) · 빌드본 3페이지 h1 1개·JSON-LD(BreadcrumbList·Article·FAQPage) 파싱 ok·FAQ 6문항 visible/JSON-LD 일치·Klook/Trip.com CTA 각 1개 주입.

### Claude 남은 일
1. **PR #969 리뷰·머지 판단** — 국립해양박물관 3개 언어 가이드 + Visit Busan Pass 81576·Trip.com CTA + 사진 2장(신규 verified) + 사이트맵/검색인덱스/가이드 인덱스 + 역링크 13파일 + HANDOFF. 머지·배포 후 `/guides/national-maritime-museum-busan/`(ja/zh-tw) 200·sitemap 반영 확인.
2. 이전 항목 그대로: 좋은날 #194·#195(CONFLICTING)·#196 승인 대기(#195→#196 순서, KST 07:00~09:40·19:00~21:40·22:00~23:40 머지 금지), #946·#948·#960 판단, AdSense `go2busan.com` '준비 중'·Ads.txt '승인됨'.

### 다음 회차(12/22 21:30 SNS 체크 / 12/23 09:00 아침) 확인할 것
- 오늘 남은 SNS 예약: Threads `d49-jp-2`(20:00)·`d48-tw-2`(21:00)·`d49-us-1`(22:00 KST).
- GA4 12/23 오전: 12/22 하루 전체 데이터에서 `affiliate_click` 첫 발생 여부와 `Affiliate placement` 값(18:05까지 클릭 0건).
- 부산교통공사 12/31 연말연시 연장·증편 시각표(18:10 미공고).
- 코리아그랜드세일 부산 웰컴센터 운영시간 공개 여부('추후 안내' 유지).
- 12/25 강풍·풍랑 전망(기상청 17:00 예보 '기온 하강·강한 바람·해상 풍랑 유의', 부산 앞바다 0.5~2.0m)과 송도·블루라인 운휴 공지(18:05 운휴 없음).
- 웹 발굴 2건(메리 남포 12/23~24, 부네치아 낙낙데이 12/24) 1차 원문 확인 후 `this-week-in-busan` 반영 검토.
- 남은 P1 후보: 없음(기존 P1 전부 라이브). P2 후보: `guides/busan-beaches-guide/`, 미쉐린 신규 `거대 돼지국밥`·`디어벨류`, `guides/dearvalue-haeundae/`.

## 2026-12-22 15:00 KST — 피클: ARTE MUSEUM 釜山(영도) 3개 언어 신규 가이드 PR 1건 + this-week 겨울 행사 2건(온천천 빛 축제·크리스마스 라운지 광안)

- 기준: `main` `ca2ed34f`(#967 머지 지점). 15:05 KST `https://go2busan.com/version.txt` = `ca2ed34f…`로 일치. 열린 PR은 Draft **#960·#948·#946** 3건 그대로에 이번 **#968**이 추가됐고 파일이 겹치지 않는다. 좋은날 운세는 `origin/main` `d775e7c9`(#208 머지 지점), 열린 PR **#194·#195(CONFLICTING)·#196** 그대로. `main` 직접 머지·배포는 하지 않았다.
- **이번 회차 PR**: Go2Busan [#968](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/968)(브랜치 `content/arte-museum-busan-20261222`, 커밋 `d0e62c6a` + HANDOFF 커밋) — `guides/arte-museum-busan/`·`ja/guides/arte-museum-busan/`·`zh-tw/guides/arte-museum-busan/` 신규 + Klook 122464 CTA + Trip.com 숙소 CTA + 사이트맵/검색 인덱스/가이드 인덱스 + 역링크 10파일 + `this-week-in-busan` 3개 언어 겨울 행사 2건.
- **15:05~15:15 KST 실측·상태 점검**:
  - **부산교통공사**: 공지 목록 최신 **2096(2026-12-22) 「12.24.(목), 트리축제 행사일 1호선 열차 증편운행 알림」** 그대로 → **12/31 연말연시 연장·증편 시각표는 아직 미공고**(15:05).
  - **코리아그랜드세일 부산 웰컴센터**(2026-12-23 개막): 공식 `en.koreagrandsale.co.kr/welcomecenter_busan`(15:06 확인) 운영시간 여전히 **"Details will be announced at a later date"**. 장소 광복로 분수광장, 기간 12/23~2/13 그대로.
  - **기상**: 기상청 특보 통보문(15:05) "발표된 자료가 없습니다" → **발효 중 특보 없음**. 11:00 단기예보 통보문: "글피(25일) 강풍과 풍랑 유의", 25일 부산 앞바다 파고 **0.5~2.0m**(오늘~24일 0.5~1.0m), 25일 아침 최저 -1~5℃·낮 최고 6~9℃.
  - **송도해상케이블카**: 공지 목록 최신 **134(12/20) 2027년 1월 1일 해맞이 조기 개장**·133(11/17) 동계 영업시간 → **운휴 공지 없음**. 오늘 운영 09:00~20:00(매표 마감 19:30). **해운대블루라인파크**: 최신 공지 idx 1643(2027 새해맞이 해맞이 특별열차) 그대로 → **운휴 공지 없음**.
  - **SNS(15:10 KST)**: Instagram `ig-dec20-1222-jp` **12:01 KST 발행**(https://www.instagram.com/p/DhPCk42nI38/) · `ig-dec20-1222-tw` **13:01 KST 발행**(https://www.instagram.com/p/DhPJbPIjD90/), 실패 0. Threads 오늘 `d49-jp-1`(08:01)·`d48-us-2`(08:01)·`d48-tw-1`(09:00) 발행·답글 모두 done, 실패 0. 오늘 남은 예약: `d49-jp-2`(20:00)·`d48-tw-2`(21:00)·`d49-us-1`(22:00 KST). GitHub Actions 최근 실행 모두 success.
  - **GA4(`p561839877`)**: **12/22 일별 데이터는 아직 보고서에 미반영** — 이벤트 보고서 '지난 7일'이 12/15~12/21 그대로(이벤트 2,042·사용자 409·`affiliate_cta_view` 146/86명·`page_view` 486·총수익 ₩0). 12/21 하루: 사용자 84·이벤트 373·`affiliate_cta_view` 23(12명). `affiliate` 검색 필터에 `affiliate_cta_view`만 나오고 **`affiliate_click`은 7일 창 0건** → **`Affiliate placement` 값은 아직 수집 표본 없음**(첫 클릭이 생겨야 확인 가능). 12/22 데이터는 내일(12/23) 오전 확인.
- **이번 PR 변경(Go2Busan #968)**:
  1) **신규 페이지 3개**: `guides/arte-museum-busan/`·`ja/guides/arte-museum-busan/`·`zh-tw/guides/arte-museum-busan/` — ARTE MUSEUM 釜山(영도 동삼동) 통합 가이드.
  2) **공식 1차 확인값(2026-12-22 15:00~15:10 KST, kr.artemuseum.com/BUSAN·artemuseum.com/busan 직접 확인)**: 주소 영도구 해양로247번길 29 · 문의 1899-5008 · **매일 10:00~20:00, 입장 마감 19:00, 연중무휴** · **요금(정가 취소선 → 현재 표시가)**: 성인(1963~2007년생) 평일 22,000→**19,000** / 주말·공휴일 25,000→**22,000**, 청소년(2008~2013) 18,000→15,000 / 21,000→18,000, 어린이(2014~2019) 15,000→12,000 / 18,000→15,000, 할인(아동·경로·장애인·유공자·군인) 13,000→10,000 / 16,000→13,000, 유아(2023년 이후 출생) 무료 · **할인 대상**: 아동 2020~2022년생, 경로 1962년 이전 출생, 장애인(동반 1인까지), 유공자, 군인(병장 이하 의무복무자); 유아는 보호자 1인당 2명(가족 제한 없음·증명서); 20인 이상 단체 -2,000원, 부산시민 -2,000원(현장 증빙); 모든 할인 현장 증빙·중복 불가 · **영문 페이지는 부산시민 할인을 "residents of Yeongdo-gu"로 표기 → 두 표기 병기 + 창구 확인 안내** · 전시 Attraction(ETERNAL NATURE)·Garden(GARDEN OF LIGHT); 크리스마스 배너 11/28~12/27 · 부산시 Visit Busan 페이지에서 d'strict·국내 4호점(제주·여수·강릉 다음)·세계 최대 규모·CIRCLE·WATERFALL INFINITE(7m)·STARRY BUSAN 확인.
  3) **Visit Busan Pass**: 공식 명소 목록(12/22) **FREE, BLUE(B그룹)**. 24H/48H 1회, BIG3/BIG5는 B그룹 슬롯 1개. 외국인 전용.
  4) **교통·무장애**: 남포역 8번 출구 → 영도대교 정류장 17·186번 → 아르떼뮤지엄·미창석유 하차 도보 3분(부산시 Visit Busan). 한국관광공사 무장애(12/18 갱신): 휠체어·유모차 대여, 수유실, 가족화장실·기저귀 교환대, 음성안내. 주차장 있음(요금 미확인 → 단정 안 함).
  5) **제휴 CTA**: Klook `cta-arte-museum-busan-klook`(activity **122464**, aff_adid 1546323, `#ticket-options` 직전 3개 언어) + Trip.com 숙소 `agoda-stay-arte-museum-yeongdo`(`#where-to-stay` 직전 3개 언어).
  6) **사진**: 신규 등록 없음(기존 verified 2장 재사용, note 갱신) — 커버/og `Huinnyeoul_culture_village,_Busan_on_October_25th,_2019.jpg`(Choi2451, CC0 1.0, 영도 흰여울문화마을), 본문 `Busan_Yeongdo-gu.jpg`(Michiel1972, CC BY-SA 3.0, 송도에서 본 영도). 둘 다 미술관 사진이 아닌 영도 문맥 사진임을 캡션에 명시. ARTE MUSEUM 부산 자체의 자유 라이선스 사진은 Commons에서 못 찾음.
  7) **연결**: `sitemap.xml` 3 URL(hreflang 4종, lastmod 2026-12-22, **340→343**) · `search-index.json` 3건(**328 entries cover 325 sitemap guide pages**) · 가이드 인덱스 3개 언어 각 1줄 · 역링크 10파일: rainy-day 3개 언어(외부 ARTE 링크→내부 가이드), yeongdo-one-day EN·zh-TW, yeongdo-half-day EN·JA·zh-TW, visit-busan-pass-guide EN.
  8) **`this-week-in-busan` 3개 언어에 1차 검증 겨울 행사 2건 추가**: ① **제4회 온천천 빛 축제**(동래구 공식, 12/18~2027-02-10, 동래역 4번 출구 하부~수안초 앞 1.1km, 매일 17:00~23:00 무료, 12/31까지 인공눈 17:00~20:00·버스킹 18:00~19:00·자가발전 자전거·푸드트럭 7대 14:00~22:00, 051-550-6642) ② **크리스마스 라운지 광안**(부산교통공사 공지 2090, 12/15~2027-01-15, 메트로 라운지 광안=광안역 지하 1층, 도시철도 이용 시민 무료 포토존, 12/19 리스·콘서트는 사전 신청 마감, 051-640-7009). 부산현대미술관 《세상은 어떻게 읽히는가》는 이미 this-week EN/JA/zh-TW에 "The Labor of Reading the World"로 소개되어 있어 중복 추가하지 않음.
  9) **미검증으로 뺀 것**: KKday발 정류소·주차 2시간 무료·현장발권·일부 전시실 휠체어 제한 — 공식 확인 안 되어 쓰지 않음. Klook 가격은 인용하지 않음.
- **검증**: `sh scripts/build-static.sh` exit 0(`affiliate-cta: injected 128/128`, `Hotel (Trip.com) CTAs injected: 96 placements`, `search-index coverage ok: 328 entries cover 325 sitemap guide pages`, `sitemap lastmod ok`) · CI 감사 체인 전부 exit 0(`public-quality-audit public` 0 findings, `seo-audit` 신규 3페이지 ERROR/WARN 0 — EN 타이틀 67자 WARN을 58자로 축약 후 해소, `sitemap-hreflang-audit`, `outbound-link-image-audit`, `homepage-food-image-audit`, `image-credit-audit --strict` 0 errors, `analytics-navigation-audit`, `build-social-calendar --check`, `social-content-audit`, `language-switch-audit`, `guide-directory-hreflang-audit`, `inject-affiliate-cta/transfer-compare/agoda-cta/place-maps --check`, `enhance-images/enhance-social-meta --check public`) · 빌드본 3페이지 h1 1개·JSON-LD(BreadcrumbList·Article·FAQPage) 파싱 ok·FAQ 6문항 visible/JSON-LD 일치·Klook/Trip.com CTA 각 1개 주입·로컬 링크 깨짐 0.

### Claude 남은 일
1. **PR #968 리뷰·머지 판단** — ARTE MUSEUM 釜山 3개 언어 가이드 + Klook 122464·Trip.com CTA + 사이트맵 3 URL(343)·검색 인덱스 3건 + 역링크 10파일 + `this-week-in-busan` 3개 언어 겨울 행사 2건 + HANDOFF. 머지·배포 후 `/guides/arte-museum-busan/`(ja/zh-tw) 200·sitemap 반영 확인.
2. 이전 항목 그대로: 좋은날 #194·#195(CONFLICTING)·#196 승인 대기(#195→#196 순서, KST 07:00~09:40·19:00~21:40·22:00~23:40 머지 금지), #946·#948·#960 판단, AdSense `go2busan.com` '준비 중'·Ads.txt '승인됨'.

### 다음 회차(12/22 18:00) 확인할 것
- GA4 12/22 데이터 반영 여부와 `affiliate_click` / `Affiliate placement` 값(15:10 기준 12/22 미반영, 7일 창 클릭 0건).
- 부산교통공사 12/31 연말연시 연장·증편 시각표(15:05 미공고).
- 코리아그랜드세일 부산 웰컴센터 운영시간 공개 여부(공식 페이지 '추후 안내' 유지).
- 12/25 강풍·풍랑 전망(기상청 11:00 예보 '강풍과 풍랑 유의', 부산 앞바다 0.5~2.0m)과 송도해상케이블카·블루라인파크·요트 운휴 공지(15:05 기준 운휴 없음).
- 오늘 남은 SNS 예약: Threads `d49-jp-2`(20:00)·`d48-tw-2`(21:00)·`d49-us-1`(22:00 KST).
- 남은 P1 후보: 없음(아르떼뮤지엄 반영 완료). P2 후보: `guides/national-maritime-museum-busan/`(국립해양박물관, 아르떼뮤지엄과 영도 동선), `guides/busan-beaches-guide/`, 미쉐린 신규 `거대 돼지국밥`·`디어벨류`.

## 2026-12-22 11:00 KST — 피클: 부산 요트투어(The Bay 101) 3개 언어 신규 가이드 PR 1건 + 12/24 1호선 8회 증편 반영 + Threads reply 400: Fatal 진단

- 기준: `main` `2f6ee1c1`(#965 머지 지점, 21:46). 11:15 KST `https://go2busan.com/version.txt` = `2f6ee1c1…`로 일치. 열린 PR은 Draft **#960·#948·#946** 3건 그대로에 이번 **#966**이 추가됐고, #946(docs 1)·#960(docs 1)·#948(scripts/instagram 2)과 파일이 겹치지 않는다. 좋은날 운세는 `origin/main` `181fc3da`(#207 머지 지점), 열린 PR **#194·#195·#196** 그대로. `main` 직접 머지·배포는 하지 않았다.
- **이번 회차 PR**: Go2Busan [#966](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/966)(브랜치 `content/busan-yacht-tour-20261222`, 커밋 `b49ed9bb` + HANDOFF 커밋) — `guides/busan-yacht-tour/`·`ja/guides/busan-yacht-tour/`·`zh-tw/guides/busan-yacht-tour/` 신규 + Klook 111721 CTA + Trip.com 숙소 CTA + 사진 2장 신규 verified + 사이트맵/검색 인덱스/가이드 인덱스 + 역링크 11파일 + 12/24 1호선 증편 9파일. · 별도 PR Go2Busan [#967](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/967)(브랜치 `fix/threads-reply-400-retry-20261222`) — Threads reply 400: Fatal 재시도 수정(`scripts/threads/publish.mjs`·`threads.test.mjs`, 31 pass) · 좋은날 운세 [#208](https://github.com/xkrrudfbs45-afk/joeunnal/pull/208)(브랜치 `content/tw-2027-tianshe-20261222`, 커밋 `8b1afef`) — `/tw/2027/tianshe/` 2027 天赦日全攻略 신규 + TW 2027 내부 링크 6파일(145 pass·lint 0).
- **11:05~11:40 KST 실측·상태 점검**:
  - **GA4(`p561839877`)**: 최근 7일(12/15~12/21, 12/21 데이터 반영됨) 활성 사용자 **408**(+14.6%)·총 사용자 409(+14.9%)·이벤트 **2,042**(+14.4%)·활성 사용자당 이벤트 5.0 · `page_view` 486 · **`affiliate_cta_view` 146**(86명) · **`affiliate_click` 2**(2명, 모두 `(not set)` — 12/20 이전 2건 그대로, 12/21 배포 이후 클릭 0) · 총수익 ₩0. 채널(세션): Organic Search 223 · Direct 116 · Organic Social 72 · AI Assistant 25 · Unassigned 1 · Referral 1. 국가(활성): US 95 · Taiwan 81 · Japan 77 · South Korea 48 · Hong Kong 26 · Singapore 23 · China 19. 상위 페이지(조회): 홈 17 · JA 빛축제 16 · zh-TW 빛축제 17 · EN New Year 23 · zh-TW 설 11 · Christmas Village 13 · JA 설 14. 주요 이벤트 2건(100% web).
  - **#961 이후 신규 커스텀 측정기준 3종 수집 여부(이벤트 보고서 12/15~12/21, 측정기준 분해)**:
    - `Affiliate partner`(affiliate_partner): `affiliate_cta_view` 146건 중 **klook 10 · agoda 2 · (not set) 134** → 수집됨.
    - `Affiliate CTA position`(affiliate_cta_position): `affiliate_cta_view` 146건 중 **top 4 · middle 8 · (not set) 134** → 수집됨(12/21 배포 이후 12건에 값 부여, 146건 중 8.2%).
    - `Affiliate placement`(affiliate_placement): **전부 (not set), 값 0건** → 아직 수집 안 됨(원인: `analytics.js`는 `affiliate_placement`를 `affiliate_click`에만 붙이고 `affiliate_cta_view`(ux.js)는 보내지 않으며, 12/21 배포 이후 `affiliate_click`이 0건이다. Klook은 `aff_adid` 값=1546323, Trip.com은 placement id가 들어감). 첫 클릭이 생기면 값이 잡힐 것으로 기대.
  - **Search Console(`sc-domain:go2busan.com`, 최종 업데이트 3.5시간 전, 7일 = 12/14~12/20)**: 클릭 **181** · 노출 **6,727** · CTR **2.7%** · 평균 **10.2위**. (직전 12/13~19: 클릭 193·노출 6,707·CTR 2.9%·10.2위). 상위 검색어: 釜山鯊魚還在嗎(2클릭/25노출), busan new year countdown 2027(2/10), busan countdown 2027(1/13), busan christmas market(1/10), christmas market busan(1/10), 釜山腔(1/10), busan christmas market 2026(1/9), 釜山寺廟(1/8), 釜山獨旅美食(1/4), plan a fan-focused travel itinerary for jimin's hometown of busan(1/3). 상위 페이지(클릭/노출): `guides/busan-new-year-countdown-2027/` 14/148(9.5%·5.2위) · `zh-tw/guides/busan-seollal-2027/` 11/86 · `zh-tw/guides/busan-winter-lights-christmas-2026/` 10/122 · `ja/guides/busan-winter-lights-christmas-2026/` 10/103 · `guides/christmas-village-busan-2026/` 8/178 · `ja/guides/busan-cash-card-payment-guide/` 8/99 · `ja/guides/busan-seollal-2027/` 8/41 · `zh-tw/guides/restrooms-in-busan/` 7/196 · `zh-tw/guides/busan-cash-card-payment-guide/` 7/188 · `zh-tw/guides/solo-dining-busan/` 7/79.
  - **AdSense(`pub-6014933023248071`, 11:15 KST)**: `go2busan.com` **'준비 중'**·상태 세부정보 '—'·Ads.txt **'승인됨'**(최종 업데이트 12/18 22:47 KST) 그대로. `gooddayunse.com`은 '주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음'(10/26 13:11 KST) 그대로.
  - **부산교통공사**: 공지 최신 **2096(2026-12-22) 「12.24.(목), 트리축제 행사일 1호선 열차 증편운행 알림」** — 2026-12-24(목) 1호선 **8회 증편**, 운행시각표는 첨부 xlsx, 공지 본문에 역명 없음 → 역명 없이 9파일에 한 줄 반영. **12/31 연장·증편 시각표는 아직 미공고**(최신 2096).
  - **부산일보 '이번주에뭐볼까' 12/15호**: 11:20 KST 기준 **미게재**(문화면 최신 12/22 11:00, 검색 최신 호는 12/4 게재 12월 1호).
  - **코리아그랜드세일 부산 웰컴센터**: 공식 `en.koreagrandsale.co.kr/welcomecenter_busan`(11:20 KST 확인) 운영시간 여전히 **"Details will be announced at a later date"**(추후 안내). Visit Busan 행사 페이지에는 12/23~2/13 12:00–20:00로 적혀 있으나 KGS 공식 페이지에선 아직 미공개 → 사이트 문구는 그대로('추후 안내').
  - **SNS(11:15 KST)**: Threads — 오늘 `d49-jp-1`(08:00 KST)·`d48-us-2`(08:00)·`d48-tw-1`(09:00) 발행, 답글 모두 done(오류 0). 오늘 남은 예약: `d49-jp-2`(20:00 KST)·`d48-tw-2`(21:00 KST)·`d49-us-1`(22:00 KST). Instagram — `ig-dec20-1222-us` 02:01 KST 발행(실패 0), 오늘 예약 `ig-dec20-1222-jp` 12:00 KST·`ig-dec20-1222-tw` 13:15 KST 예정.
- **Threads 링크 답글 `400: Fatal` 미재시도 원인 진단(코드·로그 확인)**:
  - **원인 1 — 재시도 가능 판정**: `scripts/threads/lib.mjs` `makeClient.call`의 `ThreadsError`는 `retryable: res.status >= 500 || res.status === 429` 뿐이라 **HTTP 400은 retryable=false**.
  - **원인 2 — terminal 상태 처리**: `scripts/threads/publish.mjs` `postReply` catch가 `e.reply_status = err.retryable && e.reply_attempts < MAX_ATTEMPTS ? "retry_pending" : "failed"` → 400이면 즉시 `failed`. 다음 실행의 `pendingReplies` 필터는 `!["done","failed","missed"].includes(reply_status)`로 `failed`를 제외하므로 **다시 시도하지 않음**.
  - **실패 지점**: 2026-12-21 11:00 UTC run(50785825455) 로그 — 본문 `d48-jp-2` 발행 성공(11:00:50) → 답글 컨테이너 생성(`reply_creation_id 18020642843796884`, `reply_attempts 1`, `reply_container_created_at` 저장) → 약 30초 뒤 `threads_publish`에서 `400: Fatal` → 요약 `"d48-jp-2: reply 400: Fatal (failed)"`, 워크플로 exit 1(실패 표시) 및 publish-log 저장. 즉 **컨테이너 생성은 성공, publish 단계에서만 400**.
  - **누적 패턴(10건, 전부 동일 유형)**: d18-tw-2(11/22) · d21-jp-2(11/24) · d23-jp-1(11/25) · d26-us-1(11/29) · d34-tw-2(12/08) · d36-jp-1(12/08) · d40-jp-1(12/12) · d40-us-1(12/13) · d43-tw-2(12/17) · d48-jp-2(12/21). 모두 `reply_error: "400: Fatal"`, `reply_attempts: 1`, 컨테이너 ID 있음. 링크 답글 대상 게시물 중 10건 실패·158건 성공 ≈ **6.0%**(JP 5/56·US 2/56·TW 3/56), 간헐적·무작위. (12/21 저녁 보고의 '누적 9건'에 d48-jp-2가 10번째.)
  - **후속**: `400: Fatal`이면 컨테이너를 비우고 1회 이상 재시도하도록 `publish.mjs`·`threads.test.mjs`를 고치는 **별도 소규모 PR**(본업 #966과 파일 겹침 없음)을 따로 올린다. 기존 존재하는 답글 중복 확인(`client.replies`)이 있어 재시도해도 중복 게시 위험은 낮음.
- **Draft #946 `busan-local-food-picks` QA 지적 재확인(오탐)**: 라이브 HTML(`https://go2busan.com/guides/busan-local-food-picks/`, 11:30 KST)에서 `h2#ijaemo` → `h2#geumsubokguk` → `h2#chowon-bokguk` 순서 정상, 초원복국 Visit Busan 링크·영업시간(09:00–21:00, 15:00–17:00 break, last order 20:10)은 Chowon Bokguk 섹션 안에 정상 위치 → **QA 오탐, 수정 불필요**.
- **이번 PR 변경(Go2Busan #966)**:
  1) **신규 페이지 3개**: `guides/busan-yacht-tour/`·`ja/guides/busan-yacht-tour/`·`zh-tw/guides/busan-yacht-tour/`.
  2) **공식 1차 확인값(2026-12-22 11:20~11:30 KST, en.thebay101yacht.com/price·/yachttour 직접 확인)**: 주소 The Bay 101 Yacht Ticket Office, 52 Dongbaek-ro (U-dong), Haeundae-gu · 1833-4212(09:00~20:30) · 매표소 매일 09:00~23:00 · 약 50분 · 출항 일~금 13·14·15(일요일은 13시만)·17·18~22(금요일은 22시만) / 토 14:30·15:30·17:30·19:30·21:30·22:30 / Drone Show(토) 18:30·20:30(일~금 없음) · 도착 30분 전 체크인·여권/ARC · 코스 The Bay 101→동백섬(누리마루)→해운대해수욕장→광안대교→광안리해수욕장→수영만 해안공원→마린시티→The Bay 101 · BALI 카타마란 · 무료 물·음료·스낵·겨울 담요·우비·조타 체험·Day 즉석사진/Sunset·Night 불꽃 · 어드벤처보트 겨울 운휴 · 멀미약 제공 불가 · 요금 성인 Day 48,000→24,000(이벤트가 19,000)/Sunset&Peak 80,000→40,000/Night 18~20시 70,000→35,000, 21시~ 30,000/Drone Show 94,000→47,000, 소아 34,000→17,000(12,000)/56,000→28,000/50,000→25,000(21,000)/66,000→33,000, 24개월 미만 무료, 12명 이상 프라이빗만 · 프라이빗 1–10명 250,000~850,000 등 · 취소 5일 전 100%/3~4일 50%/1~2일 30%/당일 없음, **기상청 특보·경보 시 무료 변경·전액 환불(일반 비 제외)**, 변경 3일 전까지 1회, 지각·신분증 미지참 불가 · 승선신고서·신분증 규칙.
  3) **공식 페이지 간 불일치 기록**: 불꽃 시작 시각 — 운임 페이지 "일~금 17:00 이후·토 17:30 이후 출항편", 투어 페이지 "일~금 18:00 이후·토 18:30 이후만" → 두 표기를 모두 쓰고 예약 시 확인 안내.
  4) **수영만·광안리 출발 상품**: 운영사 공식 요금·시각표 미확인 → Klook 리스팅 조건만 표로 표기(111721·152733·157999·111344·The Bay 101 시리즈). Klook 111721 링크 CTA.
  5) **Visit Busan Pass**: The Bay 101 대상 아님, 무료 요트는 Diamond Bay 1곳뿐·2027-01-01 무료 제외(공지 12/7·12/9) 안내.
  6) **제휴 CTA**: Klook `cta-busan-yacht-tour-klook`(activity 111721, aff_adid 1546323, `#ticket-options` 직전, 3개 언어) + Trip.com 숙소 `agoda-stay-the-bay-101-haeundae`(`#where-to-stay` 직전, 3개 언어).
  7) **사진**: 신규 verified 2장 — `The_Bay_101_sign_and_illuminated_sailboat_in_Busan.jpg`(Lin Xiangru, 2026-11-13, CC BY-SA 4.0, 커버·og) · `Dongbaekseom,_Busan_(2).jpg`(Brit in Seoul, 2024-05-15, CC BY-SA 4.0, 본문) + 기존 verified `Skyline_of_Busan_Including_Gwangan_Bridge,_Marine_City_and_LCT_Skyscrapers.jpg`(S h y numis, CC BY 4.0). 공식·Klook 사진·AI 이미지 미사용.
  8) **연결**: `sitemap.xml` 3 URL(hreflang 4종, lastmod 2026-12-22) · `assets/data/search-index.json` 3건(325 entries cover 322 sitemap guide pages) · 가이드 인덱스 EN/JA/zh-TW 각 1줄 · 역링크 11파일(`haeundae-neighborhood-guide` 3개 언어 본문+관련 가이드, `gwangalli-neighborhood-guide` 3개 언어, `gwangalli-drone-show-viewing-tips` 3개 언어, `visit-busan-pass-guide` EN·zh-TW).
  9) **12/24 1호선 8회 증편**(부산교통공사 공지 2096, 12/22): `busan-winter-lights-christmas-2026`·`busan-december-winter-events`·`this-week-in-busan` 각 EN·JA·zh-TW = 9파일의 광복로 트리축제 문단에 한 줄 추가(역명 없음, 첨부 시각표 참조).
- **검증**: `sh scripts/build-static.sh` exit 0(`affiliate-cta: injected 125/125`, `Hotel (Trip.com) CTAs injected: 93 placements`, `search-index coverage ok: 325 entries cover 322 sitemap guide pages`, `sitemap lastmod ok`) · CI 감사 체인 전부 exit 0(`public-quality-audit public`, `seo-audit` 신규 페이지 ERROR/WARN 0, `sitemap-hreflang-audit`, `outbound-link-image-audit`, `homepage-food-image-audit`, `image-credit-audit --strict`, `analytics-navigation-audit`, `build-social-calendar --check`, `social-content-audit`, `language-switch-audit`, `guide-directory-hreflang-audit`, `inject-affiliate-cta/transfer-compare/agoda-cta/place-maps --check`, `enhance-images --check`, `enhance-social-meta --check public`) · 빌드본 3페이지 h1 1개·태그 밸런스 ok·FAQPage JSON-LD 1개·Klook/Trip.com CTA 각 1개 주입.

### Claude 남은 일
1. **PR #966 리뷰·머지 판단** — 부산 요트투어(The Bay 101) 3개 언어 가이드 + Klook 111721·Trip.com CTA + 사진 2장(신규 verified) + 사이트맵/검색인덱스/가이드 인덱스 + 역링크 11파일 + 12/24 1호선 증편 9파일 + HANDOFF. 머지·배포 후 `/guides/busan-yacht-tour/`(및 ja/zh-tw) 200·sitemap 반영 확인.
2. **PR #967 리뷰·머지 판단** — Threads reply `400: Fatal` 재시도 수정(`scripts/threads/publish.mjs`·`threads.test.mjs`만 변경, 31 pass, #946/#948/#960/#966과 파일 겹침 없음). · **좋은날 PR #208 리뷰·머지 판단** — `/tw/2027/tianshe/` 신규(사이트맵 미변경, #194·#195·#196과 겹침 없음). 머지 후 `/tw/2027/tianshe/` 200 확인.
3. 이전 항목 그대로: 좋은날 #194·#195·#196 승인 대기(#195 CONFLICTING, KST 07:00~09:40·19:00~21:40·22:00~23:40 머지 금지), #946·#948·#960 판단, AdSense `go2busan.com` '준비 중'·Ads.txt '승인됨'.

### 다음 회차(12/22 15:00) 확인할 것
- 부산교통공사 12/31 연장·증편 시각표(11:20 미공고), 부산일보 '이번주에뭐볼까' 12/15호(11:20 미게재).
- 코리아그랜드세일 부산 웰컴센터 운영시간 공개 여부(공식 KGS 페이지 '추후 안내' 유지).
- 12/25 강풍·풍랑 전망(기상청 특보), 요트·해상케이블카·블루라인 운휴 공지.
- 오늘 SNS 남은 예약분: Threads `d49-jp-2`(20:00)·`d48-tw-2`(21:00)·`d49-us-1`(22:00) KST, Instagram `ig-dec20-1222-jp`(12:00)·`ig-dec20-1222-tw`(13:15).
- GA4 12/22 데이터에서 `affiliate_click` 첫 발생 시 `Affiliate placement` 값 확인.
- 남은 P1 후보: `guides/arte-museum-busan/`(아르떼뮤지엄 부산).

## 2026-12-21 18:00 KST — 피클: SEA LIFE 부산 아쿠아리움 3개 언어 신규 가이드 PR 1건 + 좋은날 운세 TW 2027 財位 페이지 PR 1건 (머지 승인 대기)

- 기준: `main` `638b5b28`(#964 머지 지점, 16:15). 18:03 KST `https://go2busan.com/version.txt` = `638b5b28d13b9f74…`로 일치. 열린 PR은 Draft **#960·#948·#946** 3건 그대로에 이번 PR이 추가됐고, #946(docs 1)·#960(docs 1)·#948(scripts/instagram 2)과 파일이 겹치지 않는다. 좋은날 운세는 `origin/main` `79aae7d`(#206 머지 지점)이고 열린 PR **#194·#195·#196** 그대로에 이번 18시 회차의 좋은날 PR이 추가된다. `main` 직접 머지·배포는 하지 않았다.
- **이번 회차 PR**: Go2Busan [#965](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/965)(브랜치 `content/sealife-busan-aquarium-20261221`, 커밋 `865873b3`+`b8d49042`, GitHub CI 2/2 pass·`MERGEABLE/CLEAN`) · 좋은날 운세 [#207](https://github.com/xkrrudfbs45-afk/joeunnal/pull/207)(브랜치 `content/tw-2027-caiwei-20261221`, 커밋 `cc1d60b`, 로컬 `node --test` 145 pass·`sns-dry-lint` exit 0, GitHub CI test·Vercel pass·`MERGEABLE/CLEAN`)
- **18:03~18:12 KST 실측·상태 점검**:
  - **GA4(`p561839877`)**: 최근 7일(12/14~12/20) 활성 사용자 **437**·새 사용자 434·평균 참여 27초·이벤트 2.2천·`page_view` 524·`affiliate_cta_view` 145·주요 이벤트 `affiliate_click` 2(전 기간과 동일, 12/21 데이터는 아직 미반영). 28일(11/23~12/20) 활성 사용자 1.2천·`page_view` 1.5천·`affiliate_cta_view` 379·`affiliate_click` 5·총수익 ₩0. 7일 채널: Organic Search 251·Direct 124·Organic Social 72·AI Assistant 22. 국가: US 102·Taiwan 97·Japan 79·Korea 56·Hong Kong 28. **12/20 하루 활성 사용자 61**.
  - **Search Console(`sc-domain:go2busan.com`, 12/19까지 반영·3.5시간 전 업데이트)**: 최근 7일(12/13~19) 클릭 **193**·노출 **6,707**·CTR **2.9%**·평균 **10.2위**. 28일(11/22~12/19) 클릭 **623**·노출 **27,094**·CTR **2.3%**·평균 **12위**. (오전 확인값과 동일 — 신규 데이터 없음)
  - **AdSense(`pub-6014933023248071`)**: `go2busan.com` **'준비 중'**·상태 세부정보 '—'·Ads.txt **'승인됨'**(최종 업데이트 12/18 22:47 KST) 그대로. `gooddayunse.com`은 '주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음(10/26)' 그대로.
  - **부산교통공사** 공지 목록 최신 12/14(2095·2094) → **12/31 연장·증편 시각표 아직 미공고**(18:05 KST, `web_fetch` 확인. 브라우저는 차단).
  - **부산일보 '이번주에뭐볼까' 12/15호**: 18:06 KST 문화면 최신 12/21 16:55(제야음악회)까지 확인, **미게재**(검색 최신 호는 12/4 게재 12월 1호).
  - **SNS(18:05 KST)**: 인스타그램 — 오늘 `ig-dec20-1221-jp` 12:00 KST 발행(https://www.instagram.com/p/DhMdx2hjtMS/)·`ig-dec20-1221-tw` 13:15 KST 발행(https://www.instagram.com/p/DhMmMbygPq0/), failed 0. 스레드 — `d47-us-2`·`d48-jp-1`(08:00 KST)·`d47-tw-1`(09:01 KST, 답글 done) 발행, 실패 0. 오늘 남은 예약: `d48-jp-2`(20:00)·`d47-tw-2`(21:00)·`d48-us-1`(22:00). 인스타·스레드 발행 워크플로 최근 실행 모두 **success**.
- **이번 PR 변경 (Go2Busan)**: `guides/sealife-busan-aquarium/`·`ja/guides/sealife-busan-aquarium/`·`zh-tw/guides/sealife-busan-aquarium/` 신규 3개 언어 페이지.
  1) **공식 1차 확인값(2026-12-21 18:10~18:25 KST, visitsealife.com/busan/en·ko·jp 직접 확인)**:
     - **위치·전화**: 해운대구 해운대해변로 266(중동), 해운대해수욕장 바로 앞, 지하 1~3층(한국 FAQ: 지상 1층+지하 3층, 각 층 엘리베이터). 대표 051-740-1700.
     - **운영시간(공식 opening-hours)**: 월~금 10:00~19:00(마지막 입장 18:00), 토·일·공휴일 10:00~20:00(마지막 입장 19:00). 연중무휴. 공식 페이지 12/21(월)·12/22(화) 모두 10:00~19:00 표시.("현장·기상상황에 따라 변경 가능") 한국어 FAQ에는 구버전 시간(월~금 10~18)이 남아 있어 opening-hours 페이지를 기준으로 씀.
     - **요금(공식 tickets-passes)**: 공개 온라인 페이지에는 **소인(36개월~13세) 가격만** 표시 — SEA LIFE 부산 입장권 소인 온라인 19,000원~·현장 27,500원(사전예약 최대 31% 할인), 부산 아쿠아리움+Brickman 입장권 소인 25,000원~·별도 구매 시 40,500원, 붕어싸만코 스페셜 티켓 소인 21,600원~·최대 30,100원(최대 29% 할인). **대인 온라인 최저가는 날짜별 변동이라 단정하지 않음.** 대인(14세 이상 중1~성인)·소인(36개월~13세 초6) 구분은 한국어 티켓 페이지 기준. **대인 현장 정상가 32,000원**은 공식 일본어 티켓 페이지 일반요금표(大人 ₩32,000·小人 ₩27,500)와 VisitKorea 영어 안내(Adults 32,000/Children 27,500/Senior 21,000)로 확인. 36개월 미만 무료(영문 페이지: 유료 성인 1인당 1명 무료, 추가 1명 ₩26,500). 연간이용권 싱글 ₩100,000 소인·₩120,000 대인 / 트리플 ₩179,000.
     - **예약·환불 규칙(공식)**: 온라인권은 지정 방문일·선택 시간대 입장(늦으면 입장 거절 가능), 입장 후 폐장까지 체류 가능, **재입장 불가**. 일정 변경은 방문 전날까지 최대 5회(원 방문일 -7일~+35일, 같은 요금 날짜만), 당일 변경 불가. 취소는 방문 전날까지(당일 취소 불가), 환불 약 7일 소요. 한 예약번호의 여러 장은 부분 사용·부분 취소 불가. 할인 중복 불가. 외국인 결제 Visa/Mastercard/JCB. 장애인 요금은 증빙 제시 시 현장 구매(동반자 할인 없음).
     - **전시·공연(공식 feeds-talks·zones)**: 상어 먹이주기 14:00(B3 열대 해양), 인어공주 공연 11:00/13:00/15:00/16:30(주말·공휴일 17:30 추가, B3), 펭귄 먹이 11:30/15:30(B2), 아기수달 먹이 10:30/14:30(B2), 상어 생태 설명 12:00(B2), 가오리 세션 16:00(B3). 모두 입장권 포함·전 연령. 존: 상어존(B2)·바다거북 구조대(B3)·해마왕국(B3)·밤의 바다(B2), 270도 해저터널, 락풀체험. Klook 설명: 250종·1만여 마리.
     - **교통·주차·편의(공식 directions·accessibility·FAQ)**: 지하철 2호선 해운대역 3번 또는 5번 출구 도보 약 10분. 부산역발 버스 1001·1003, 공항발 307 → 해운대해수욕장 하차. 주차: 수족관 주차장 30분당 ₩1,000(유료) / 해운대해수욕장 대형 주차장(그랜드호텔 건너편, 도보 5~7분) 최초 1시간 30분 무료 이후 30분당 ₩1,500, 입구 매표소·기념품점에서 주차 스탬프. 유모차 대여 없음(지참 가능·엘리베이터), 휠체어 매표소 선착순 대여, B1 장애인 화장실, 장애인 전용 주차석, 무장애 문의 051-740-1822.
     - **Visit Busan Pass(공식 attractions 목록 18:12 KST 확인)**: 목록에 SEA LIFE 부산 아쿠아리움 **없음(미포함)** → "패스로 무료"라고 쓰지 않았고, '패스 무료 대상 아님·별도 티켓 필요'로 안내.
     - **Klook activity/1251**(공개 리스팅·검색 인덱스로 확인. 18:10 KST Klook 실페이지는 봇 차단·web_fetch 504로 직접 열람 실패): 상품명 "Busan SEA LIFE Aquarium / Brickman Admission Ticket", 4.7/5(4.1K 리뷰)·100K+ booked, Klook 전용 스킵더라인 레인, 1~3시간, 2026-08-03부터 일부 공연 시간 변경 공지. 가격은 날짜·옵션별 변동이라 단정하지 않음.
  2) **제휴 CTA**: Klook `cta-sealife-busan-ticket`(activity **1251**, `aff_adid=1546323`, `#ticket-options` 직전, 3개 언어) + Trip.com 숙소 `agoda-stay-sealife-busan-haeundae`(`#where-to-stay` 직전, 3개 언어, Allianceid=11560207&SID=337360108).
  3) **사진(라이선스 확인, 신규 verified 2장 등록)**: 커버·og:image Wikimedia Commons `Sea_Life_Busan_Aquarium_12.jpg`(Ryan Bodenstein, 2015-02-21, CC BY 2.0, Flickr review passed — 수족관 내부 수조의 가오리), 본문 `Sea_Life_Busan_Aquarium_18.jpg`(Joamm Tall, 2011-05-05, CC BY-SA 2.0, Flickr review passed — 점박이 가오리), 해운대 배경 `Busan_City_Haeundae_Beach.jpg`(부산광역시, 2024-09-15, KOGL Type 1, 기등록 verified). 두 수족관 사진은 2011·2015년 과거 전시 사진으로 캡션·편집 메모에 명시. 공식·Klook 사진은 쓰지 않음.
  4) **연결**: `sitemap.xml` 3 URL(hreflang 4종, lastmod 2026-12-21)·`assets/data/search-index.json` 3건(322 entries cover 319 sitemap guide pages)·가이드 인덱스 EN/JA/zh-TW 각 1줄·역링크 12파일: `haeundae-neighborhood-guide` 3개 언어(본문+관련 가이드), `busan-rainy-day-guide`(JA·zh-TW는 `rainy-day`) 3개 언어, `busan-winter-travel-guide` 3개 언어, `busan-with-kids` 3개 언어, `zh-tw/guides/busan-family-travel` 1파일.
- **검증(Go2Busan)**: `sh scripts/build-static.sh` exit 0(`affiliate-cta: injected 122/122`, `Hotel (Trip.com) CTAs injected: 90 placements`, `search-index coverage ok`, `sitemap lastmod ok`) · CI 감사 체인 전부 exit 0(`public-quality-audit public` 342 pages 0 findings, `seo-audit` 신규 페이지 WARN/ERROR 0, `sitemap-hreflang-audit`, `outbound-link-image-audit`, `homepage-food-image-audit`, `image-credit-audit --strict` 0 errors, `analytics-navigation-audit`, `build-social-calendar --check`, `social-content-audit`, `language-switch-audit`, `guide-directory-hreflang-audit`, `inject-affiliate-cta/transfer-compare/agoda-cta/place-maps --check`, `enhance-images/enhance-social-meta --check public`, `node --check assets/js/*.js`) · 빌드본 3페이지 HTML 태그 밸런스·JSON-LD(BreadcrumbList·Article·FAQPage) 파싱 ok·FAQ 6문항 visible/JSON-LD 일치·Klook CTA/Trip.com CTA 각 1개 주입 확인·로컬 링크 깨짐 0. 로컬 Playwright 없음 → 레이아웃은 GitHub CI에서 확인.
- **좋은날 운세 PR**: `content/tw-2027-caiwei-20261221` → `/tw/2027/caiwei/` 「2027 財位與招財擺設」 신규. `public/sitemap.xml`·`api/`·가격·결제 코드 미변경, #194·#195·#196과 파일 겹침 없음. 2027 流年財位(東南 八白財星·中宮 九紫·西南 六白), 明財位 vs 流年財位 vs 宅盤 구분, 현실적 배치 팁, 유파·집 구조 차이·"효과 보장 아님·참고" 고지. 내부 링크 6파일(`/tw/2027/`·`caiyun`·`lucky-color`·`kaoyun`·`lichun`·`an-taisui`) + 무료 `/tw/2027/#s27`→NT$99 리포트 CTA + `FAQPage` JSON-LD 5문항.

### Claude 남은 일
1. **이 PR 리뷰·머지 판단** — SEA LIFE 부산 아쿠아리움 가이드 3개 언어 + Klook 1251·Trip.com CTA + 사진 3장(신규 verified 2·기존 1) + 사이트맵/검색인덱스/가이드 인덱스 + 역링크 12파일 + HANDOFF. 머지·배포 후 `/guides/sealife-busan-aquarium/`(및 ja/zh-tw) 200·sitemap 반영 확인.
2. **좋은날 PR 리뷰·머지 판단** — `/tw/2027/caiwei/` 신규 페이지(사이트맵 미변경). 머지 후 `/tw/2027/caiwei/` 200 확인.
3. 이전 항목 그대로: #194·#195·#196 승인 대기(#195→#196 순서, KST 07:00~09:40·19:00~21:40·22:00~23:40 머지 금지), #946·#948·#960 판단, 전환 추적·AdSense `go2busan.com` '준비 중'·Ads.txt '승인됨'.

### 다음 회차(12/22 확인할 것)
- 부산교통공사 12/31 연장·증편 시각표(18:05 미공고), 부산일보 '이번주에뭐볼까' 12/15호(18:06 미게재).
- SNS 저녁 Threads 예약분 `d48-jp-2`(20:00 KST)·`d47-tw-2`(21:00)·`d48-us-1`(22:00) 발행 상태. 내일 Instagram 12:00 JP·13:00 TW 예약분.
- 12/31 카운트다운 SNS 초안 6건 `draft`/`needs_check` 그대로.
- 남은 P1 후보: `guides/busan-yacht-tour/`(요트투어), P2 맛집/미쉐린 후보. GA4 12/21 데이터 반영 시 #961 fallback CTA ID(`klook-activity-5825` 등)·`(not set)` 감소 확인.

## 2026-12-21 15:45 KST — 피클: 클럽디 오아시스(해운대 LCT) 3개 언어 신규 가이드 + 티켓·숙소 CTA PR 1건 (머지 승인 대기)

- 기준: `main` `c8ea5ce4`(#963 머지 지점, 15:23). 열린 PR은 Draft **#960·#948·#946** 3건 그대로에 이번 PR이 추가됐고, #946(docs 1)·#960(docs 1)·#948(scripts/instagram 2)과 파일이 겹치지 않는다. `main` 직접 머지·배포는 하지 않았다.
- **이번 PR 변경 (Go2Busan)**:
  1) **신규 페이지 3개**: `guides/club-d-oasis/`·`ja/guides/club-d-oasis/`·`zh-tw/guides/club-d-oasis/`. 해운대 LCT 클럽디 오아시스(스파·찜질방·실내 워터파크) 통합 가이드.
  2) **공식 1차 확인값(2026-12-21 15:29~15:42 KST 직접 확인)**:
     - **위치·층**: 부산 해운대구 달맞이길 30, 엘시티(LCT몰) 3~6층, 입구 3F·매표소 5F, 전화 1566-8007. 4F THE PALM(실내 파도풀·크로스액티비티·수중모험놀이·드림베스풀·바데풀·튜브슬라이드)·THE OASIS(야외 인피니티풀·오아시스풀·아쿠아슬라이드·유수풀), 5F THE MIRAGE(청수당 노천 온천스파·사우나), 6F THE SAND(테마 스파)·THE HORIZON(야외 테라스·족욕·캐빈사우나). 행정안전부 제8호 국민보양온천(공식 브랜드 페이지).
     - **운영시간(공식 달력 `guideV2?lang=ko`, 15:30 확인)**: 평일(월~금) 워터파크 10:00~18:00, 발권 10:00~20:00, 정산소·사우나 10:00~22:00, 청수당 10:00~21:00, 찜질방 10:00~21:30, 인피니티풀 12:00~17:00. 주말·공휴일(12/19·20·25·26·27) 발권 10:00~21:00, 정산소·사우나 10:00~23:00, 찜질방 10:00~22:30(워터파크·청수당·인피니티풀 동일). **12/31**: 워터파크 10:00~18:00, 발권 10:00~22:00, 정산소·사우나·찜질방 10:00~24:00, 청수당 10:00~21:00, 인피니티풀 12:00~17:00. **2027-01-01**: 워터파크 10:00~18:00, 발권 07:00~21:00, 정산소 10:00~23:00, 사우나 07:00~23:00, 청수당 07:00~21:00, 찜질방 07:00~22:30, 인피니티풀 12:00~17:00. 12/15 전시설 휴장(Clean Day) 표기, 1월 달력에는 전면 휴장일 없음. 야외 오아시스풀·아쿠아슬라이드 하계 시즌 미운영, 유수풀 10:00~18:00. 어트랙션 표: 파도풀 매시 00~20·30~50분 파도, 120cm 이하 구명조끼, 네비게이터 120cm 이하·65세 이상 불가·30분 전 입장 마감.
     - **요금(공식 `guide/en/charge`, 15:29 확인)**: 2026-12-19~2027-02-28 통합권(종일) ₩54,000(워터파크+사우나+청수당), 스파권(6시간·나이트스파) ₩33,000(사우나+청수당), 주중·주말 동일, 성인가. 공휴일은 주말권. 소인 36개월~만 12세(초등학생), 대인 중학생 이상, 36개월 미만 증빙 시 무료. 기본 이용시간 초과 시간당 ₩10,000. 워터파크권(워터파크+청수당) 설명은 있으나 확인한 표에 금액 미표기 → 아동 금액과 함께 "예약 페이지 확인"으로 안내.
     - **연말연시 특별 일정(공식 이벤트 593·594·595, 15:30~15:36 확인)**: 12/24~1/3 LAST WEEK 현장 할인 — 가족(유치원·초등 + 동반 부모 2인, 최대 4인) 및 커플(2인, 최대 2인) 통합권 37% ₩33,900·스파권 37% ₩20,900·나이트스파 47% ₩17,500; 부산여행 교통제휴(KTX·에어부산·하이패스, 최대 2인) 통합권 40% ₩32,400·스파권 37% ₩20,900. DJ 공연 12/24~1/3 매일 14:00~14:30·16:00~16:30(4F 실내 파도풀, '레트로 DJ 타임'). 12/25~26 크리스마스 퍼레이드 15:00~16:00, Santa's Dance Challenge(댄스 참여 선물, SNS 업로드 추첨 — 2027년 1월 말 예정). 12/31 24:00 연장 + 2027 New Year Wish Event(미디어파사드 소원·인스타 인증). 1/1 07:00 조기 오픈 + 떡만둣국 패키지 200식 한정(통합권 7시간+1그릇 ₩40,900, 정상가 ₩66,500 / 스파권 7시간+1그릇 ₩26,900, 정상가 ₩45,500; 온라인 선판매 후 잔여 현장 판매; 6층 샌드키친 07~09시 제공; 4F 워터파크는 10시부터).
     - **교통·복장·주차(공식 FAQ·location)**: 해운대역 2호선 3번 출구 도보 812m(FAQ), 같은 공식 교통 페이지에 중동역 7번 출구 490m도 병기. 부산역 급행 1001·1003 해운대온천사거리/해운대구청어귀삼거리 하차 50~60분 ₩2,100; 공항 리무진 1시간 10~20분 ₩10,000; LCT몰 B1~B5 주차, 통합권 7h·워터파크 6h·스파 5h 무료. 청수당 수영복·래시가드 필수(찜질복은 족욕만, 면티·면바지 불가), 6F 찜질방은 찜질복만, 사우나 지정복, 워터파크는 수영복/래시가드+머리 덮는 모자+아쿠아슈즈, 120cm 이하 구명조끼.
     - **Visit Busan Pass(공식 `visitbusanpass.com/attractions` 목록 + `_detail?id=GO0000001112`, 브라우저 15:33 확인)**: **Club D Oasis Spa — FREE(자주/PURPLE)**. 특전은 **스파권 4시간 무료(청수당 야외스파+찜질방), 워터파크 불포함**. 현장 추가 결제 업그레이드: 통합패스(워터파크+스파) 6시간 ₩15,000 / 올인원 패키지(통합패스+라이프재킷+1인 선베드) 6시간 ₩30,000. 패스 특전 계란&식혜 세트 ₩4,000(정가 ₩8,000). 예약 불필요.
  3) **제휴 CTA**: Klook `cta-club-d-oasis-ticket`(activity **98838**, `aff_adid=1546323`, `#ticket-options` 직전, 3개 언어) + Trip.com 숙소 `agoda-stay-club-d-oasis-haeundae`(`#where-to-stay` 직전, 3개 언어, Allianceid=11560207&SID=337360108).
  4) **사진(기존 verified 재사용, 신규 등록 없음)**: 커버·og:image `Busan_City_Haeundae_Beach.jpg`(부산광역시, 2024-09-15, KOGL Type 1 — 해운대해변+뒤 LCT 3개 동), 본문 `Haeundae_Busan_South_Korea_01.jpg`(Hankook12, 2024-02-09, CC0 1.0), `Skyline_of_Busan_Including_Gwangan_Bridge,_Marine_City_and_LCT_Skyscrapers.jpg`(S h y numis, 2024-03-02, CC BY 4.0). 모두 시설 자체 사진이 아닌 배경 사진으로 캡션·편집 메모에 명시.
  5) **연결**: `sitemap.xml` 3 URL(hreflang 4종, lastmod 2026-12-21)·`search-index.json` 3건(319 entries cover 316 sitemap guide pages)·가이드 인덱스 EN/JA/zh-TW 각 1줄·역링크 14파일: `busan-x-the-sky` EN·JA·zh-TW, `haeundae-neighborhood-guide` 3개 언어, `busan-rainy-day-guide`(JA·zh-TW는 `rainy-day`) 3개 언어, `busan-winter-travel-guide` 3개 언어, `visit-busan-pass-guide` EN·zh-TW 2개 언어(본문 단락).
- **검증**: `sh scripts/build-static.sh` exit 0(`affiliate-cta: injected 119/119`, `Hotel (Trip.com) CTAs injected: 87 placements`, `search-index coverage ok`, `sitemap lastmod ok`) · CI 감사 체인 전부 exit 0(`public-quality-audit public` 339 pages 0 findings, `seo-audit` 신규 페이지 WARN/ERROR 0, `sitemap-hreflang-audit`, `outbound-link-image-audit`, `homepage-food-image-audit`, `image-credit-audit --strict` 0 errors, `analytics-navigation-audit`, `build-social-calendar --check`, `social-content-audit`, `language-switch-audit`, `guide-directory-hreflang-audit`, `inject-affiliate-cta/transfer-compare/agoda-cta/place-maps --check`, `enhance-images/enhance-social-meta --check`, `node --check assets/js/*.js`) · 빌드본 3페이지 HTML 태그 밸런스 ok·JSON-LD(BreadcrumbList·Article·FAQPage) 파싱 ok·FAQ 7문항 visible/JSON-LD 일치·Klook/Trip.com CTA 각 1개·로컬 링크 깨짐 0·제목/설명 EN 60/140, JA 39/74, zh-TW 48/81. 로컬 Playwright 없음 → 레이아웃은 GitHub CI에서 확인.
- **브리프와 공식 1차 확인값이 달랐던 점**: ① 크리스마스 퍼레이드는 공식 공지(594)에 **15:00~16:00**(브리프 15:00~15:30)로 표기 → 공식 시간 사용. "캐릭터 포토타임"은 공지에 없어 쓰지 않고, 같은 공지의 Santa's Dance Challenge(Dance & Gift/Share & Get)로 기술. ② 교통제휴 "7일 이내"·"중복 불가" 문구는 공식 이벤트 이미지에서 확인되지 않아 쓰지 않고 "현장에서 조건 확인"으로 안내. ③ 12/31 "미디어파사드 소원 메시지·인스타 인증 이벤트"는 공식 이벤트의 "2027 NEW YEAR WISH EVENT"로 확인. ④ 1/1 새해 음식은 공식 명칭 "떡만둣국"(200식 한정).

### Claude 남은 일
1. **이 PR 리뷰·머지 판단** — 클럽디 오아시스 가이드 3개 언어 + Klook 98838·Trip.com CTA + 사진 3장(기존 verified) + 사이트맵/검색인덱스/가이드 인덱스 + 역링크 14파일 + HANDOFF. 머지·배포 후 `/guides/club-d-oasis/`(및 ja/zh-tw) 200·sitemap 반영 확인.
2. 이전 항목 그대로: #963·#206 리뷰, #194·#195·#196 승인 대기(#195→#196 순서, 머지 금지 시간대 준수), #946·#948·#960 판단, 전환 추적·AdSense.

### 다음 회차(12/21 18:00) 확인할 것
- (기존 15:00 항목과 동일: 풍랑주의보 해제·해경 위험예보, 송도해상케이블카·블루라인파크 운휴, 부산교통공사 12/31 연장 시각표, '이번주에뭐볼까' 12/15호, SNS 저녁 예약분, 12/31 카운트다운 SNS 초안.)

## 2026-12-21 15:00 KST — 피클: 스카이라인 루지 부산 가이드 3개 언어 신규 PR 1건 + 좋은날 운세 TW 開運・轉運 가이드 PR 1건 (머지 승인 대기)

- 기준: `main` `c0a38818`(#962 머지 지점). 15:04 KST `https://go2busan.com/version.txt` = `c0a3881841f375…`로 일치. 열린 PR은 Draft **#960·#948·#946** 3건 그대로에 이번 **#963**이 추가됐고, #963은 #946·#948·#960과 파일이 겹치지 않는다. 좋은날 운세는 `origin/main` `7bd297e`(#205 머지 지점), 열린 PR **#194·#195·#196** 그대로에 이번 15시 회차의 좋은날 PR **#206**이 추가됐다. `main` 직접 머지·배포는 하지 않았다.
- **15:03~15:12 KST 상황 점검**:
  - **기상(변동)**: 기상청 특보 통보문 09:00 — **남해동부앞바다(부산앞바다·거제시동부앞바다) 풍랑주의보 11:00 해제**(예상했던 15~18시보다 이름). 15:00 특보 발효현황 기준 발효 중인 풍랑주의보는 남해동부바깥먼바다·제주도 앞/먼바다뿐이고 남해동부앞바다는 빠져 있음. 12:00 통보문으로 남해동부안쪽먼바다 14:00 해제, 남해동부중간먼바다는 15~18시 해제 예고 유지. 05:00 통보문 참고사항대로 오늘까지 너울에 의한 높은 물결은 주의. 부산에코 06:05 기사(15~18시 해제 예상)보다 빨리 해제됨 → 사이트에 풍랑주의보 문구는 쓰지 않음.
  - **송도해상케이블카**: 공식 홈 15:06 기준 오늘(12/21) 운영시간 09:00~20:00 표시, 최신 공지는 12/20 「2027년 1월 1일 해맞이 조기개장」·11/17 동계 영업시간·11/04 점검공지로 **운휴 공지 없음**.
  - **해운대블루라인파크**: 최신 공지 idx 1643 「2027 새해맞이 '해맞이 특별 열차' & 스카이캡슐 조기 운행 안내」 그대로, **운휴 공지 없음**.
  - **부산교통공사**: 공지 목록 최신 12/14(2095·2094) → **12/31 연장·증편 시각표 아직 미공고**(15:05 KST).
  - **부산일보 '이번주에뭐볼까' 12/15호**: 문화면 최신 12/21 13:32 등, **15:07 기준 미게재**(검색 최신 호는 12/4 12월 1호) → 주간 회차 보강 없음.
  - **SNS(15:04 KST)**: `instagram-state` publish-log — 오늘 **`ig-dec20-1221-jp` 12:01 KST 발행**(https://www.instagram.com/p/DhMdx2hjtMS/) · **`ig-dec20-1221-tw` 13:15 KST 발행**(https://www.instagram.com/p/DhMmMbygPq0/), failed/missed 0. `threads-state` publish-log — 오늘 `d47-tw-1` 09:01 KST 발행·답글 done(https://www.threads.com/@go2busan.tw/post/DhMJGfkG1Pa), 오류 0. 오늘 남은 예약은 `d48-jp-2`(20:00 KST)·`d47-tw-2`(21:00)·`d48-us-1`(22:00). `gh run list` 인스타·스레드 워크플로 최근 실행(15:00 KST까지) 모두 **success**.
- **이번 PR 변경 (Go2Busan)**:
  1) **신규 페이지 3개**: `guides/skyline-luge-busan/`·`ja/guides/skyline-luge-busan/`·`zh-tw/guides/skyline-luge-busan/`. 사이트에 전용 페이지가 0건이던 기장·오시리아 **스카이라인 루지 부산**(오늘 리서치 P1-1).
  2) **공식 1차 확인값(2026-12-21 15:05~15:10 KST, busan.skylineluge.kr)**:
     - **운영**: Luge(스카이드라이드 포함) 10:00~18:00 · Hyfly 지프라인 11:00~18:00 · **마지막 발권 17:15**(폐장 45분 전). 당일 사정으로 예고 없이 변경 가능(공식 open-hours·FAQ). 공식 페이지에 Skyride 개별 시간 표기가 없어 "Luge includes the Skyride chairlift"로 표기.
     - **요금(공식 pricing-packages)**: Luge 3회 ₩36,000 / 4회 ₩39,000 / 5회 ₩42,000(성인, Skyride 포함) · Tandem(아동) ₩15,000. Hyfly 콤보 2+1 ₩66,000 / 3+1 ₩69,000 / 4+1 ₩72,000 / 5+1 ₩75,000. 연간 멤버십 ₩95,000.
     - **탑승 조건(공식 FAQ)**: 110cm·만 6세 이상 단독(직원 재량). 85~110cm는 만 19세 이상 보호자 동반 Tandem 필수, 110~120cm는 6세 이상이면 직원 재량 단독 가능(또는 Tandem), 120cm 이상은 성인 요금. 85cm 미만·임산부·음주·심장/고혈압/디스크 등 탑승 불가. Hyfly 25~120kg·18세 미만 보호자 동의서·2인 합산 30~120kg. 1회 약 15~20분.
     - **날씨**: 가벼운 비는 운행, 강풍·폭우·천둥번개 시 중단. **주차**: 평일·주말 무료(만차 시 GS Retail E-Mart 주차장). **락커**: 소형 ₩2,000·대형 ₩4,000(4시간), 유모차·캐리어는 리테일 숍 보관 ₩4,000. 전 구간 휴대폰 사용 금지, 액션캠은 신체·헬멧 고정 시만 허용(셀카봉·손 촬영 금지).
     - **티켓 수령**: 공식 온라인 티켓은 이메일 PDF/QR로 스카이드라이드 탑승 줄에서 바로 사용. **Klook·Trip.com·네이버·쿠팡·야놀자 등 제3자 티켓은 현장 카운터에서 실물 티켓 교환 후 탑승**. 1회 구매분은 QR 1개 발권(따로 입장 시 카운터 사전 확인).
     - **오는 길(공식 getting-here)**: 동해선 **오시리아역**(부산역→부전역 환승 / 노포역→교대역 환승), 공항 경전철→사상역→2호선 BEXCO역→동해선 오시리아역. 버스 **1003·1001·181** '용궁사·국립수산과학원' 정류소(노포 1002·181, 공항 307→181). **공식 페이지에 도보 시간이 없어 도보 20분/3분 Klook 수치는 쓰지 않고 "지도 앱에서 확인"으로 안내**.
     - **Visit Busan Pass**: 공식 대상 시설 목록(visitbusanpass.com/attractions, 15:08 확인)에 **Skyline Luge Busan — FREE — PURPLE**로 확인. 포함 횟수·조건은 공식 시설 페이지 확인으로 안내. (미검증 3자 정보인 "패스 A그룹" 명칭은 쓰지 않음.)
     - **참고(VisitKorea vcontsId=187019)**: 4개 트랙 총 2.4km, Skyride로 출발점 이동.
  3) **제휴 CTA**: Klook `cta-skyline-luge-ticket`(activity **95929**, `aff_adid=1546323`, `#ticket-options` 직전, 3개 언어) + Trip.com 숙소 `agoda-stay-skyline-luge-gijang`(`#where-to-stay` 직전, 3개 언어).
  4) **사진(라이선스 확인)**: 커버·og:image Wikimedia Commons `Osiria_Station_24-Nov-2018.jpg`(皓月旗, CC BY-SA 4.0, 기등록 verified — 공식 교통 안내에 나오는 동해선 오시리아역), 본문 `Busan_bus_181.jpg`(Wikiwater2020, 2019-02-26, CC BY-SA 3.0, **신규 verified 등록** — 181번 버스), 부산관광아카이브 `20250306172224539219_m.png`(SummerTree·림성환, KOGL Type 1, 기등록 verified — 오시리아 해안 산책로, 배경). 루지 시설 자체의 자유 이용 가능 사진이 없어 3장 모두 배경 사진으로 쓰고 캡션·편집 메모에 명시.
  5) **연결**: `sitemap.xml` 3 URL(hreflang 4종, lastmod 2026-12-21)·`search-index.json` 3건(316 entries cover 313 sitemap guide pages)·가이드 인덱스 EN/JA/zh-TW 각 1줄·역링크 9파일(`lotte-world-adventure-busan` EN·JA·zh-TW, `haedong-yonggungsa` 3개 언어, `where-to-stay-songjeong-gijang` 3개 언어 — 본문 Skyline Luge 링크 포함).
- **검증(Go2Busan)**: `sh scripts/build-static.sh` exit 0(`affiliate-cta: injected 116/116`, `Hotel (Trip.com) CTAs injected: 84 placements`, `search-index coverage ok`, `sitemap lastmod ok`) · CI 감사 체인 전부 exit 0(`public-quality-audit public` 336 pages 0 findings, `seo-audit`, `sitemap-hreflang-audit`, `outbound-link-image-audit`, `homepage-food-image-audit`, `image-credit-audit --strict` 0 errors, `analytics-navigation-audit`, `build-social-calendar --check`, `social-content-audit`, `language-switch-audit`, `guide-directory-hreflang-audit`, `inject-affiliate-cta/transfer-compare/agoda-cta/place-maps --check`, `enhance-images/social-meta --check public`, `node --check assets/js/*.js`) · 빌드본 3페이지 HTML 태그 밸런스 ok·JSON-LD(BreadcrumbList·Article·FAQPage) 파싱 ok·Klook/Trip.com CTA 각 1개 확인 · 제목/설명 EN 59/139, JA 45/79, zh-TW 51/70. GitHub CI **2/2 pass**(Crawl local SEO hygiene·Rendered layout), `MERGEABLE`/`CLEAN`. 로컬 Playwright 없음 → 레이아웃은 GitHub CI에서 확인.
- **좋은날 운세 PR [#206](https://github.com/xkrrudfbs45-afk/joeunnal/pull/206) TW `/tw/2027/kaoyun/` 「2027 開運・轉運指南」 신규 입구 페이지** — 브랜치 `content/tw-2027-kaoyun-20261221`, 커밋 `c12d12c`. **`public/sitemap.xml`·`api/`·가격·결제 코드 미변경**, #194·#195·#196과 파일 겹침 없음. 파일 6개(신규 1 + 링크 5: `/tw/2027/`·`lucky-color`·`caiyun`·`ganqing`·`lichun`). 2027 丁未羊年(火生土) 흐름·환경 정리·입춘(2/4 09:46 대만시간) 전후 정리·12 生肖行動重點(우리 lucky-color 색 데이터와 일치)·유파별 차이·보장 아님 고지를 담고, 무료 `/tw/2027/#s27` → `NT$99` 완전 리포트 CTA와 FAQ 5문항(`FAQPage` JSON-LD)을 연결. 타사 표·문장 복사 없음. 로컬 `node --test` **145 pass**, `sns-dry-lint` exit 0. HEAD `c12d12c`, OPEN·`MERGEABLE`/`CLEAN`, GitHub CI `test`·Vercel Preview Comments pass.

### Claude 남은 일
1. **#963 리뷰·머지 판단** — 스카이라인 루지 부산 가이드 3개 언어 신규 + Klook 95929·Trip.com CTA + Commons/아카이브 사진 3장 + 사이트맵/검색인덱스/가이드 인덱스 + 역링크 9파일 + HANDOFF. 머지·배포 후 `/guides/skyline-luge-busan/`(및 ja/zh-tw) 200·sitemap 반영 확인.
2. **#206 리뷰·머지 판단** — 좋은날 TW `kaoyun` 신규 페이지 + 내부 링크 5파일(sitemap 미변경). 머지 후 `/tw/2027/kaoyun/` 라이브 200 확인.
3. **#194·#195·#196** 승인 대기 그대로(#195→#196 순서, KST 07:00~09:40·19:00~21:40·22:00~23:40 머지 금지, `api/`·가격 코드 수정 금지).
4. **#946·#948·#960** 리뷰·머지 판단(Draft).
5. **전환 추적**: 12/21~22 GA4에서 #961의 fallback CTA ID(`klook-activity-5825` 등)와 `(not set)` 감소, 상단 CTA의 view→click 비율 확인. AdSense `go2busan.com` '준비 중'·Ads.txt '승인됨'.

### 다음 회차(12/21 18:00) 확인할 것
- 남해동부 바깥먼바다·제주 풍랑주의보 해제 여부와 너울·해경 위험예보, 송도해상케이블카·블루라인파크 운휴 공지.
- 부산교통공사 12/31 연장·증편 시각표(미공고), '이번주에뭐볼까' 12/15호(15:07 미게재).
- SNS 저녁 Threads 예약분 `d48-jp-2`(20:00 KST)·`d47-tw-2`(21:00)·`d48-us-1`(22:00) 발행 상태. 내일 Instagram 12:00 JP·13:00 TW 예약분.
- 12/31 카운트다운 SNS 초안 6건 `draft`/`needs_check` 그대로.

## 2026-12-21 11:00 KST — 피클: 경주 당일치기 가이드(EN·JA·zh-TW) 신규 PR 1건 — "Go2Busan 타 도시 확장 0원 테스트" 첫 실행 (머지 승인 대기)

- 기준: `main` `7f5f24d1`(#961 머지 지점). 열린 PR은 Draft **#960·#948·#946** 3건 그대로에 이번 **#962**가 추가됐고, #962는 #946·#948·#960과 파일이 겹치지 않는다. 좋은날 운세는 오픈 PR **#194·#195·#196** 그대로(이번 회차에 별도 PR 열 예정). `main` 직접 머지·배포는 하지 않았다.
- **11:00~11:10 KST 공식/상태 확인**:
  - **AdSense**(`pub-6014933023248071`, 11:08 KST 브라우저): `go2busan.com` **'준비 중'**·상태 세부정보 '—'·Ads.txt **'승인됨'**(최종 업데이트 12/18 22:47 KST) 그대로. `gooddayunse.com`은 '주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음(10/26)' 그대로.
  - **GA4·Search Console**: 10:15 진단값에서 변화 없음(같은 날 09:50~10:15 확인값: GA4 7일 page_view 524·affiliate_cta_view 145·affiliate_click 2; SC 7일 클릭 193·노출 6.71천·CTR 2.9%·10.2위 / 28일 623·2.71만·2.3%·12위).
  - **부산교통공사** 공지 목록 최신은 12/14(2095·2094)로 **12/31 연장·증편 시각표 아직 미공고**(11:05 KST).
  - **부산일보 '이번주에뭐볼까' 12/15호 11:05 기준 미게재**(문화면 최신 12/21 09:00 글). 검색 최신 호는 12/4 게재 12월 1호.
  - **SNS(11:05 KST)**: 오늘 오전 정상. Threads `d47-us-2`·`d48-jp-1`(08:00 KST)·`d47-tw-1`(09:00 KST) 발행 성공·실패 0. Instagram `ig-dec20-1220-us`(02:01 KST) 발행 성공, `ig-dec20-1221-jp`(12:00 KST)·`ig-dec20-1221-tw`(13:00 KST)는 아직 시간 전. 저녁 예약분 `d48-jp-2`(20:00 KST)·`d47-tw-2`(21:00 KST)·`d48-us-1`(22:00 KST).
  - **부산시 보도자료**: 09:05 목록 504 타임아웃에 이어 11시에도 별도 긴급 공지 없음(검색 확인). 오늘(12/21) 풍랑주의보는 늦은 오후 해제 예상.
- **이번 PR 변경 (Go2Busan)**:
  1) **신규 페이지 3개**: `guides/gyeongju-day-trip-from-busan/`·`ja/guides/gyeongju-day-trip-from-busan/`·`zh-tw/guides/gyeongju-day-trip-from-busan/`. 부산 출발 경주 당일치기 가이드(오늘 스미스님과 합의한 "Go2Busan 모델 타 도시 확장 0원 테스트" 첫 실행).
  2) **검증값(경주시·사찰·국립경주박물관·코레일·버스 공개데이터, 12/21 확인)**:
     - **KTX**: 부산역→경주역 약 27~35분, 어른 일반실 ₩10,100, 하루 약 35편(Korail 공개 시간표/TAGO). 경주역은 건천읍(경주역로 80)으로 시내 밖. 역→불국사 시내버스 **700·711·1150**(약 1시간 간격, 711은 터미널·천마총 후문·동궁과 월지·국립경주박물관 경유). ※SRT는 2026-09-01 코레일-SR 통합으로 KTX에 흡수 → 안내문에 SRT 별도 표기하지 않음.
     - **시외버스**: 부산종합버스터미널(노포동, 1호선 노포역)→경주시외버스터미널 약 50분, 06:20~22:00 약 20분 간격 하루 약 50편, 어른 우등 약 ₩7,700~8,400(출처별 차이 있어 범위 표기·BusTago/Tmoney 확인 안내). 터미널 일대→불국사 시내버스 10·11.
     - **불국사·석굴암**: **2023-05-04부터 무료**. 11~1월 09:00~17:00(입장 마감 17:00), 2월·10월 17:30, 3~9월 18:00, 연중무휴. 주차 2,000/4,000원. 석굴암은 기상특보 시 출입 통제 가능. ※경주시 입장료 표에는 옛 금액(6,000원)이 남아 있어 사찰 공식 우선 명시.
     - **대릉원**: 09:00~22:00(입장 마감 21:30, 후문·천마총 09:00~21:30), 대릉원 무료·천마총 성인 3,000원. **첨성대**: 무료, 09:00~22:00(동절기 21:00까지). **동궁과 월지**: 성인 3,000원, 09:00~22:00(매표 마감 21:30), 주차 무료. **국립경주박물관**: 무료, 10:00~18:00(입장 마감 17:30), 1/1·설·추석 휴관, 3·6·9·12월 둘째 월요일 일부 휴실.
     - **Klook**: 「Gyeongju UNESCO World Heritage Day Tour from Busan」 **activity 11062** — 9~12시간, 4.9/5(6.3K 리뷰)·40K+ booked(12/21 확인). 가격은 날짜별 변동 → 미기재.
  3) **제휴 CTA**: Klook `cta-gyeongju-daytour-book`(11062, `aff_adid=1546323`, product=tour) 3개 언어 + Trip.com `agoda-stay-gyeongju-daytrip`(`Allianceid=11560207&SID=337360108`, "검색은 부산으로 열리고 목적지를 경주로 바꾸면 된다"는 문구) 3개 언어.
  4) **이미지**: Wikimedia Commons 4장 — 동궁과 월지(커버·og:image), 불국사 계단, 대릉원 노을, 첨성대. 모두 Basile Morin, CC BY-SA 4.0, 2024년 6월. `image-credits.json` verified 4건 등록.
  5) **연결**: `sitemap.xml` 3 URL(hreflang 4종, lastmod 2026-12-21)·`search-index.json` 3건(313 entries cover 310 sitemap guide pages)·가이드 인덱스 EN/JA/zh-TW 각 1줄·역링크 `day-trips-from-busan-gyeongju-ulsan-tongyeong`(EN)·`busan-three-days`(EN). 내부링크: three-days(ja/zh-tw `three-days`), transit-card, where-to-stay-busan, busan-winter-travel-guide, this-week-in-busan, visit-busan-pass-guide(EN·zh-TW).
- **검증**: `sh scripts/build-static.sh` exit 0(`affiliate-cta: injected 113/113`, `Hotel (Trip.com) CTAs injected: 81 placements`, `search-index coverage ok`, `sitemap lastmod ok`) · CI 감사 체인 전부 exit 0(`public-quality-audit public` 333 pages 0 findings, `seo-audit` strict, `sitemap-hreflang-audit`, `outbound-link-image-audit`, `image-credit-audit --strict` 0 errors, `analytics-navigation-audit`, `language-switch-audit`, `guide-directory-hreflang-audit`, `inject-affiliate-cta/transfer-compare/agoda-cta/place-maps --check`, `enhance-images/enhance-social-meta --check`) · JSON-LD 3종 파싱 ok · 빌드본에서 Klook/Trip.com CTA 각 1개씩 확인 · 제목/설명 길이 EN 64/137, JA 37/70, zh-TW 35/62. 로컬 Playwright 없음 → 레이아웃 렌더링은 GitHub CI에서 확인.
- **15시 후보로 명확히 넘김**: 오늘 리서치 **P1-1 `guides/skyline-luge-busan/`**(기장·오시리아 스카이라인 루지 — 공식 FAQ·가격 페이지 검증값 준비됨: Luge 10:00~18:00·Hyfly 11:00~18:00, 3회 ₩36,000·4회 ₩39,000·5회 ₩42,000, Klook 95929). 이번 회차는 시간 관계상 열지 않았다. 이후 P1-2 클럽디오아시스·P1-3 씨라이프·P1-4 요트투어 순.

### Claude 남은 일
1. **#962 리뷰·머지 판단** — 경주 당일치기 가이드 3개 언어 신규 + Klook 11062·Trip.com CTA + Commons 사진 4장 + 사이트맵/검색인덱스/가이드 인덱스 + 역링크 2파일 + HANDOFF. 머지·배포 후 `/guides/gyeongju-day-trip-from-busan/`(및 ja/zh-tw) 200·sitemap 반영 확인.
2. **#194·#195·#196** 승인 대기 그대로(#195→#196 순서, KST 07:00~09:40·19:00~21:40·22:00~23:40 머지 금지, `api/`·가격 코드 수정 금지).
3. **#946·#948·#960** 리뷰·머지 판단(Draft).
4. **전환 추적**: 12/21~22 GA4에서 #961의 fallback CTA ID(`klook-activity-5825` 등)와 `(not set)` 감소, 상단으로 옮긴 CTA의 view→click 비율 확인. AdSense `go2busan.com` '준비 중'·Ads.txt '승인됨'.

### 다음 회차(12/21 15:00) 확인할 것
- 15:00 KST: 풍랑주의보 해제 여부, 부산교통공사 12/31 연장 시각표, '이번주에뭐볼까' 12/15호, SNS IG JP(12:00)·TW(13:00) 발행 상태.
- P1-1 스카이라인 루지 가이드 착수(오늘 리서치 값 그대로, 공식 페이지 재확인 후).

## 2026-12-21 10:30 KST — 피클: 예약률·제휴 전환 병목 진단 + (not set) 추적 수정·상위 페이지 상단 CTA 보강·KGS 웰컴센터 정정 PR 1건 (머지 승인 대기)

- 기준: `main` `4096aade`(#959 머지 지점). 열린 PR은 Draft **#960·#948·#946** 3건 그대로. 좋은날 운세는 열린 PR **#194·#195·#196** 그대로. `main` 직접 머지·배포는 하지 않았다.
- **데이터 진단 (2026-12-21 09:50~10:15 KST, GA4 `p561839877`·Search Console `sc-domain:go2busan.com`)**:
  - GA4 최근 7일(12/14~12/20): `page_view` **524** · `affiliate_cta_view` **145** · `affiliate_click` **2** (조회 대비 1.4%). 28일(11/23~12/20): `page_view` **1,469** · `affiliate_cta_view` **379** · `affiliate_click` **5** (1.3%). 12/20 하루: `page_view` 68 · `affiliate_cta_view` 32 · `affiliate_click` 2.
  - **12/20 `affiliate_click` 2건 상세**: ① `https://go2busan.com/guides/christmas-village-busan-2026/` · Japan · `cta-christmas-village-ticket-detail` ② `https://go2busan.com/guides/zimcarry-busan-station/` · Hong Kong · **CTA ID `(not set)`** (Affiliate product 둘 다 `(not set)`). `affiliate_cta_view`에서도 12/20 `(not set)` 3건.
  - **원인**: `guides/zimcarry-busan-station/`의 Klook 인라인 링크(`.callout` 안, activity 5825)가 `data-cta-id`/`data-affiliate-placement` 패널 밖 → `analytics.js`가 `affiliate_cta_id`를 못 채움. 전 사이트 점검 결과 제휴 링크 261개 중 **53개**(주로 인라인 Klook 링크)가 같은 상태. `affiliate_cta_view`도 같은 규칙이라 CTA ID `(not set)`을 만든다. (비제휴 공식 목록 링크 15건은 `partner_outbound_click`으로 분리 유지.)
  - **랜딩 점검**: Klook CTA 49개 목적지 URL 전부 `affiliate.klook.com/redirect?aid=141680&aff_adid=1546323` 302 → 목적지 연결 정상(46 direct + 공항셔틀 3개 모바일 딥링크 onelink). Trip.com 링크 82개 `Allianceid=11560207&SID=337360108` 일치, 샘플 200. 비짓부산패스 등 파라미터 누락 0.
  - **Search Console**: 7일(12/13~12/19) 클릭 **193**·노출 **6.71천**·CTR **2.9%**·평균 **10.2위**; 28일(11/22~12/19) 클릭 **623**·노출 **2.71만**·CTR **2.3%**·평균 **12위**. 28일 상위 페이지(클릭/노출): zh-TW 광안리 드론쇼 51/1,839 · JA 빛축제 27/484 · zh-TW 빛축제 21/323 · zh-TW 북항 상어 21/152 · zh-TW 화장실 19/462 · EN 해운대 음식 18/972 · EN bts-in-busan 17/2,218 · EN 새해 카운트다운 17/227 · zh-TW 설날 17/171 · zh-TW 태종대 15/190.
  - **CTA 위치 병목 (GA4·SC 교차)**: ① zh-TW 광안리 드론쇼(28일 59 pv·view 22·click 0) 요트 CTA가 본문 63% ② JA 드론쇼 66% ③ EN 해운대 음식 가이드(24 pv·view 6) 첫 CTA 70% ④ EN bts-in-busan(18 pv·view 7) CTA 76%·85% ⑤ EN 새해 카운트다운(23 pv·view 7) Klook 53% ⑥ **EN 해운대블루라인파크 sold-out·EN 비짓부산패스·EN/JA 스파랜드·EN 짐캐리 가이드는 Klook 패널 자체가 없음**(인라인 링크만) ⑦ EN where-to-stay-busan Trip.com CTA 63%, this-week-in-busan 89%. zh-TW 태종대(16 pv·view 16·click 0) 41%, zh-TW 북항 상어 44%, zh-TW solo-dining 57%.
  - **좋은날 운세 GA4 (`a412665543p559793383`, 12/14~12/20)**: 활성 사용자 48·세션 60·조회수 100·주요 이벤트 0(중국 15·한국 10·미국 10·일본 5·대만 3; 직접 33·자연검색 25). 상위 페이지: 한국 2027 신년운세 15뷰·JA 타로 13뷰·JA 홈 11뷰·TW 2027 2뷰. GA4에는 `page_view`·`scroll` 등만 수집되고 유료 CTA 클릭(`tw_s27up` 등)은 자체 `/api/stats`로 전송됨(GA4 키 이벤트 0). 공개 `/api/stats?pub=sin7` = 최근 7일 2027 신년운세 본 사람 **2명**. 프런트 결함은 발견되지 않아 좋은날 운세 PR은 열지 않았다(오픈 PR #194~#196 충돌 없음).
- **이번 PR 변경 (Go2Busan)**:
  1) **추적 fallback**: `assets/js/analytics.js` + `assets/js/ux.js`에 `derivedAffiliateCtaId` 추가 — `data-cta-id` 패널 밖 인라인 제휴 링크도 목적지에서 안정된 ID(예: `klook-activity-5825`, `klook-airport-transfer-…`)를 만들어 `affiliate_click`과 `affiliate_cta_view`가 같은 `affiliate_cta_id`를 보내게 함(`section[aria-labelledby]`만 있는 20개 섹션은 view가 쓰던 `aria-labelledby` 값을 클릭에도 같은 순서로 채움). zimcarry 홍콩 클릭의 `(not set)`과 인라인 view `(not set)` 해결.
  2) **상단 CTA 이동(기존 JSON `before`만 변경, 문구·제품 유지)**: EN `cta-haeundae-food-yacht` 70%→5%, `cta-bts-gamcheon-hanbok` 76%→8%, `cta-bts-car-charter` 85%→56%, `cta-newyear-blueline` 53%→7%; JA/zh-TW `cta-drone-yacht` 66%/63%→32%/21%; zh-TW `cta-taejongdae-daytour` 41%→14%, `cta-bukangi-aquarium` 44%→23%, `cta-solodining-esim` 57%→20%; EN `agoda-stay-main` 63%→2%, `agoda-stay-this-week` 89%→0%.
  3) **누락 Klook CTA 패널 신설 5건**: EN `cta-blueline-ticket`(해운대블루라인 sold-out, 31%), EN `cta-vbp-guide-pass`(비짓부산패스, 22%), EN `cta-spaland-ticket`(스파랜드, 7%), JA `cta-spaland-ticket`(22%), EN `cta-zimcarry-luggage`(짐캐리, 3%). 모두 `aff_adid=1546323`, 기존 인라인 링크와 같은 Klook 상품 URL·`rel="sponsored nofollow"`.
  4) **KGS 웰컴센터 정정**(EN·JA·zh-TW `guides/korea-grand-sale-2027/`, `sitemap.xml` lastmod 12-21): 부산 웰컴센터 — 광복로 분수광장(중구 동광동1가/중앙대로 7), 2026-12-23~2027-02-13, 운영시간 공식 '추후 안내'(Visit Busan 목록 12:00–20:00 표기 차이 명시), 프로그램 4종, 문의 1644-1855. 출처에 KGS 공식 부산 웰컴센터(국문/영문)·Visit Busan dataSid=6544 추가, FAQ·편집 메모·`dateModified`·확인일(21 Dec 2026) 갱신.
- **검증**: `sh scripts/build-static.sh` exit 0(`affiliate-cta: injected 110/110`, `Hotel (Trip.com) CTAs injected: 78 placements`, `sitemap lastmod ok`, `search-index coverage ok 310 entries`) · CI 감사 체인 전부 exit 0(`public-quality-audit public` 330 pages 0 findings, `seo-audit`, `sitemap-hreflang-audit`, `outbound-link-image-audit`, `image-credit-audit --strict`, `analytics-navigation-audit`, `language-switch-audit`, `guide-directory-hreflang-audit`, `inject-affiliate-cta/transfer-compare/agoda-cta/place-maps --check`, `enhance-images/social-meta --check`) · `node --check` analytics.js·ux.js ok · KGS 3개 언어 JSON-LD 2블록 파싱 ok. 로컬 Playwright 없음 → 레이아웃 렌더링은 GitHub CI에서 확인.
- **다음 확인(12/21~12/22)**: ① 12/21~22 GA4에서 `klook-activity-5825`·`klook-activity-33480`류 fallback CTA ID가 찍히는지, `(not set)`이 줄었는지 ② 상단으로 옮긴 CTA의 `affiliate_cta_position`(top) view→click 비율 ③ GA4 관리자에 `affiliate_partner`·`affiliate_placement`·`affiliate_cta_position` 커스텀 측정기준 등록(현재 등록 2개: CTA ID·Affiliate product뿐이라 다른 파라미터 분석 불가) ④ Klook·Trip.com 제휴 대시보드 로그인은 브라우저에 세션이 없어 확인하지 못함.

## 2026-12-20 11:00 KST — 피클: 송도해상케이블카 가이드 3개 언어 신규 + 새해 카운트다운·비짓부산패스 보강 PR 1건 (머지 승인 대기)

- 기준: `main` `af7592f0`(#956 머지 지점). 11:05 KST `https://go2busan.com/version.txt` = `af7592f0…`로 일치. 열린 PR은 Draft **#946·#948** 2건 + 이번 **#957** 1건이고 #957은 #946·#948(둘 다 docs 파일만 수정)과 파일이 겹치지 않는다. 좋은날 운세는 `origin/main` `e6d7349`(#201 머지 지점), 열린 PR **#194·#195·#196** 그대로(모두 MERGEABLE). `main` 직접 머지·배포는 하지 않았다.
- **11:00~11:10 KST 공식 확인**: ① 부산교통공사 12/31 연장·증편 공지 없음(공지 목록 최신 12/14 2095·2094). ② 부산일보 **'이번주에뭐볼까' 12/15호 미게재**(문화면 최신 12/18 20:39 조성진 인터뷰). ③ **송도해상케이블카 2026-12-20 공지**: 2027-01-01(금) 해맞이 조기 개장 **06:30~20:00**, 발권 마감 19:30(NOTICE MSEQ=216). 공식 홈페이지 동계 12/20 운영 09:00~20:00. ④ SNS(11:06 KST 상태): 오늘 오전 Threads 3건 정상 발행(`d47-jp-1` 08:00 KST, `d46-us-2` 08:00 KST, `d46-tw-1` 09:00 KST, 오류 없음), Instagram은 자정 넘어 `ig-dec20-1219-us`(02:01 KST) 1건 정상 발행, 오늘분 JP 12:00·TW 13:00 예정(아직 시간 전).
- **11:05~11:10 KST 데이터 확인**:
  - **Search Console**(`sc-domain:go2busan.com`, 최종 업데이트 2.5시간 전·12/18까지 반영): 최근 28일(11/21~12/18) 클릭 **603**·노출 **26,657**·CTR **2.3%**·평균 **12.1위**(전일 580/26,194/2.2/12.1 → 12/18 하루 +23클릭·+463노출); 최근 7일(12/12~12/18) 클릭 **179**·노출 **6,606**·CTR **2.7%**·평균 **10.4위**(전일 163/6,674/2.4/10.5). 7일 상위 페이지: EN 새해 카운트다운 13클릭/135노출(9.6%, 5.8위), zh-TW 빛축제 12/112(10.7%, 5.4위), JA 결제 10/108(9.3%, 5.8위), zh-TW·JA 설날 9/83·9/41, zh-TW 화장실 8/203, EN 크리스마스빌리지 8/167.
  - **GA4**(지난 7일 12/13~12/19): 활성 사용자 **420**·새 사용자 418·평균 참여 28초·총수익 ₩0. 세션 자연검색 241·직접 119·소셜 68·AI 23. 국가 대만 95·미국 92·일본 77·한국 57. 이벤트 page_view 510·`affiliate_cta_view` **123**·주요 이벤트 `affiliate_click` 7일 **0건**; 28일(11/22~12/19) `affiliate_cta_view` **355**·`affiliate_click` **3건**. #952~#956 배포 뒤 첫 12/19 집계까지 반영됐지만 아직 7일 클릭 0 → 12/20~21 데이터에서 `affiliate_cta_id`·`affiliate_cta_position`별로 재확인 필요.
  - **AdSense**: `go2busan.com` 승인 상태 **'준비 중'**·상태 세부정보 '—'·Ads.txt **'승인됨'**(최종 업데이트 12/18 22:47 KST) 그대로. `gooddayunse.com`은 '주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음(10/26)' 그대로.

### Pickle 완료 — 머지 승인 대기

1. **PR [#957](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/957) 송도해상케이블카 가이드(EN·JA·zh-TW) 신규 + 새해 카운트다운·비짓부산패스 보강** — 브랜치 `content/songdo-marine-cable-car-20261220`, 사이트 파일 커밋 `08f66b1c` + HANDOFF 문서 커밋(최종 HEAD는 PR 참조).
   - **신규 페이지 3개**: `guides/songdo-marine-cable-car/`·`ja/guides/songdo-marine-cable-car/`·`zh-tw/guides/songdo-marine-cable-car/`. 케이블카 전용 페이지가 0건이던 송도해상케이블카(부산에어크루즈) 대상.
   - **공식 확인값**(운영사 `busanaircruise.co.kr` 12/20 확인): 주소 하부역 부산 서구 송도해변로 171 / 상부역 부산 서구 암남공원로 181, 전화 +82-51-247-9900. **요금**: 에어크루즈(일반) 대인왕복 ₩19,000·편도 ₩15,000·소인왕복 ₩14,000·편도 ₩12,000 / 크리스탈크루즈(투명 바닥) 대인왕복 ₩24,000·편도 ₩19,000·소인왕복 ₩18,000·편도 ₩15,000. 소인 36개월~12세, 대인 13세+, 36개월 미만 무료. **운영시간**: 12~2월 09:00~20:00 / 3~6·9~11월 09:00~21:00 / 7~8월 09:00~22:00, 발권 마감 30분 전. **1/1 2027 조기 개장 06:30~20:00·발권 19:30**(12/20 공지). 최고 86m·1.62km, 왕복 15~20분·시설 포함 60~90분, 현장 발권 상시·공식 온라인예매(놀유니버스)는 익일부터 사용, 차내 음식 금지, 유모차 접어 탑승 가능, 일반 휠체어 가능·전동 휠체어 불가(일반 휠체어로 환승).
   - **비짓부산패스**: 12/20 공식 목록 기준 **B그룹(블루)**, 무료 혜택은 **크리스탈크루즈 왕복권**. 주소·교통(자갈치역 1번 출구 → 버스 6·26·30·71·96·96-1 또는 남포역 1·8번 출구 → 6·26·30·71, 암남동 주민센터 하차 도보 약 10분), 주차 정보도 반영. **2027-01-01 제휴 종료 4곳**(태종대 다누비 열차·다이아몬드 베이 요트·서프홀릭 다대포·낙동강 생태탐방선)은 `visit-busan-pass-guide` EN·zh-TW에 공지(PS0000001109)와 함께 명시.
   - **보강 2건**: ① `busan-new-year-countdown-2027` 3개 언어의 송도 항목에 케이블카 1/1 06:30 조기개장 추가 + 새 가이드 링크 + 페이지 update 날짜 12/20. ② `visit-busan-pass-guide` EN·zh-TW에 2027 제휴 종료 4곳 안내 + 「송도해상케이블카는 B그룹으로 유지」 안내·링크, `dateModified` 2026-12-20.
   - **미검증 제외**: 구청 주관 2027 송도 해맞이 행사(미확인), Klook 가격(변동), 당일 운행 여부(날씨에 따라 변동). Visit Busan 페이지의 구 요금(17,000/22,000)은 낡은 값으로 명시하고 공식 현행가를 사용.
   - **이미지**: 커버·og:image는 기존 등록된 Busan Tourism Archive 사진 `20250220153350426481_m.png`(제작년도 2020, KOGL Type 1, 기록 사진 캡션). 본문은 Wikimedia Commons `Songdo_Cloud_Trails_Skywalk_Songdo_Beach_Busan_(30809004917).jpg`(bryan..., 2018-10-14, CC BY-SA 2.0)을 `image-credits.json`에 verified로 신규 등록.
   - **Klook CTA**: `cta-songdo-cablecar-book`(상품 29068, `aff_adid=1546323`, `#ticket-options` 직전) 3개 페이지. **Trip.com 숙소 CTA**: `agoda-stay-songdo-cablecar`(`#where-to-stay` 직전) 3건.
   - **연결**: sitemap 3 URL(hreflang 4종, lastmod 2026-12-20) · 가이드 인덱스 3개 언어 attractions 섹션 1줄 · `search-index.json` 3건(304 entries cover 301 sitemap guide pages) · 역링크: `songdo-beach-local-breakfast` EN·zh-TW, `busan-new-year-countdown-2027` 3개 언어, `visit-busan-pass-guide` EN·zh-TW. 내부 링크는 남포·자갈치·영도·비 오는 날·겨울·교통카드 등 3개 언어로 연결.
   - **검증**: `sh scripts/build-static.sh` exit 0(`affiliate-cta: injected 99/99`, `Hotel (Trip.com) CTAs injected: 72 placements`, `search-index coverage ok`, `sitemap lastmod ok`) · CI 감사 체인 전부 exit 0(`public-quality-audit public` 324 pages 0 findings, `seo-audit` broken local links 0·신규 페이지 WARN/ERROR 0, `image-credit-audit --strict` 0 errors, `inject-affiliate-cta --check` 99, `inject-agoda-cta --check` 72 등) · 로컬 Playwright 8개 URL×3너비(1280/390/360) 가로 넘침·JS 오류 0 · 제목/설명 58/149(EN), 34/87(JA), 30/91(zh-TW).

### Claude 남은 일 (변동 없음 + 1건)
1. **#957 리뷰·머지 판단** — 송도해상케이블카 가이드 3개 언어 신규 + countdown·pass guide 보강 + CTA 6건 + 역링크. 머지·배포 후 `/guides/songdo-marine-cable-car/`(및 ja/zh-tw) 200·sitemap 반영 확인.
2. **#194·#195·#196** 승인 대기 그대로(#195→#196 순서, KST 07:00~09:40·19:00~21:40·22:00~23:40 머지 금지, `api/`·가격 코드 수정 금지).
3. **#946·#948** 리뷰·머지 판단(둘 다 Draft).
4. **전환 추적**: #952~#956 배포 후 GA4 7일 `affiliate_cta_view` 123 대비 `affiliate_click` 0건(28일 3건). 12/20~21 집계에서 `affiliate_cta_id`·`affiliate_cta_position`별로 확인 필요. AdSense `go2busan.com`은 '준비 중'·Ads.txt '승인됨'.

### 다음 회차(12/20 15:00·18:00) 확인할 것
- 12/20(일) 비/진눈깨비·강풍·풍랑 예비특보 — 송도해상케이블카·해운대블루라인파크 운휴 공지, 부산해경·기상특보 발효·해제 여부.
- 부산교통공사 12/31 심야 연장 시각표(최신 12/14), '이번주에뭐볼까' 12/15호(11:07 미게재) 재확인.
- SNS: Instagram 오늘 JP 12:00·TW 13:00 KST 발행 상태, Threads 저녁 예약분.
- 12/31 카운트다운 SNS 초안 6건은 `draft`/`needs_check` 그대로.

## 2026-12-19 18:00 KST — 피클: 롯데월드 어드벤처 부산 가이드 3개 언어 신규 PR 1건 (머지 승인 대기)

- 기준: `main` `cb59ae35`(#955 머지 지점). 18:05 KST `https://go2busan.com/version.txt` = `cb59ae35…`로 일치. 열린 PR은 Draft **#946·#948** 2건 + 이번 **#956** 1건이고 #956은 #946·#948과 파일이 겹치지 않는다. 좋은날 운세는 `origin/main` `4ed5483`(#200 머지 지점), 열린 PR **#194·#195·#196** 그대로(모두 MERGEABLE)에 이번 18시 회차의 좋은날 PR **#201**이 추가됐다. `main` 직접 머지·배포는 하지 않았다.
- **18:03~18:06 KST 공식 확인**: ① 12/19(토) 19:00·21:00 광안리 드론쇼 취소·연기 공지 없음(수영구 공지 최신 12/17 「12월 31일 새해 카운트다운 특별 공연 안내」, 12월 관련 12/4 취소·11/26 프로그램 그대로). ② 부산교통공사 12/31 연장·증편 공지 없음(공지 목록 최신 12/14). ③ 부산일보 **'이번주에뭐볼까' 12/15호 18:05 기준 미게재**(문화면 최신 12/18 20:39 조성진 인터뷰) → 주간 회차 보강 없음.
- **18:00~18:05 KST 데이터 확인 (11:05 대비 변동 없음)**:
  - **Search Console**(`sc-domain:go2busan.com`, 최종 업데이트 3.5시간 전 그대로): 최근 28일(11/20~12/17) 클릭 **580**·노출 **26,194**·CTR **2.2%**·평균 **12.1위**; 최근 7일(12/11~12/17) 클릭 **163**·노출 **6,674**·CTR **2.4%**·평균 **10.5위**.
  - **GA4**(지난 7일 12/12~12/18): 활성 사용자 **412**·새 사용자 410·평균 참여 29초. 채널 세션 자연검색 229·직접 114·소셜 74·AI 18. 국가 대만 96·미국 95·일본 77·한국 49. 이벤트 page_view 493·`affiliate_cta_view` **119**·`affiliate_click` 7일 **0건**; 28일(11/21~12/18) `affiliate_cta_view` **335**·`affiliate_click` **3건**. **#952(12/18 저녁)·#953·#954(12/19 11:21)·#955(15:22) 배포분은 GA4 7일 집계(12/18까지)에 반영 전** → 클릭 추이 변화는 12/20 이후 집계에서 확인.
  - **AdSense**: `go2busan.com` 승인 상태 **'준비 중'**·상태 세부정보 '—'·Ads.txt **'승인됨'**(최종 업데이트 12/18 22:47 KST) 그대로. `gooddayunse.com`은 '주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음(10/26)' 그대로.

### Pickle 완료 — 머지 승인 대기

1. **PR [#956](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/956) 롯데월드 어드벤처 부산 가이드(EN·JA·zh-TW) 신규 + 티켓·숙소 CTA** — 브랜치 `content/lotte-world-adventure-busan-20261219`, 사이트 파일 커밋 `382e3a88` + HANDOFF 문서 커밋(최종 HEAD는 PR 참조). OPEN·`MERGEABLE`/`CLEAN`, CI **2/2 pass**(Crawl local SEO hygiene·Rendered layout), Draft 아님.
   - **신규 페이지 3개**: `guides/lotte-world-adventure-busan/`·`ja/guides/lotte-world-adventure-busan/`·`zh-tw/guides/lotte-world-adventure-busan/`. 사이트에 전용 페이지가 0건이던 부산 최대 테마파크.
   - **공식 확인값**(Visit Busan `uc_seq=1310` EN/JA/zh-TW, VisitKorea `vcontsId=32000`, 12/19 확인): 주소 부산광역시 기장군 동부산관광로 42(42 Dongbusan Gwangwang-ro, Gijang-eup), 전화 +82-1661-2000, 연중무휴, 월~금 10:00~20:00·토~일 10:00~21:00(홈페이지 참조). **요금**: 1일권 성인 ₩49,000·청소년 ₩41,000·어린이/경로 ₩35,000·유아 ₩13,000 / 이브닝권 성인 ₩38,000·청소년 ₩34,000·어린이/경로 ₩32,000·유아 ₩13,000. **교통**: 동해선 오시리아역 1번 출구 도보 약 10분, 버스 139·183·185·1001 오시리아역 하차 도보 10분, 유료 주차, 휠체어 대여·장애인 화장실. **구성**: 6개 테마존, 토킹트리(Tinker Falls Zone)·로리 캐슬(Royal Garden Zone, 최고 지점), Visit Busan 여행 기사에 나온 자이언트 스플래시·스윙·디거·리틀팜랜드·캔디트레인·매직포레스트퍼레이드.
   - **미검증 제외 → 공식 캘린더 확인 안내**: 5°C 이하 운휴 규정, 쿠키런 겨울 이벤트, Klook 환불 규정, 연령 구간·퍼레이드 시각은 단정하지 않았다. Klook 75094 페이지는 "외국 여권 소지자 전용·입장 시 신분증 확인"만 인용.
   - **Klook CTA**: `cta-lotteworld-ticket`(75094, `aff_adid=1546323`, `#ticket-options` 직전) 3개 페이지. **Trip.com 숙소 CTA**: `agoda-stay-lotteworld-gijang`(`#where-to-stay` 직전) 3건.
   - **연결**: sitemap 3 URL(hreflang 4종, lastmod 2026-12-19) · 가이드 인덱스 3개 언어 attractions 섹션 1줄 · `search-index.json` 3건(301 entries cover 298 sitemap guide pages) · 내부 링크(where-to-stay-songjeong-gijang·haedong-yonggungsa·gijang-kkeutjip-abalone-porridge·deep-busan-conan-exhibition·busan-rainy-day-guide/rainy-day·busan-winter-travel-guide·busan-with-kids·busan-transit-card) · 역링크 9파일(where-to-stay-songjeong-gijang EN·JA·zh-TW, haedong-yonggungsa EN·JA·zh-TW, deep-busan-conan-exhibition EN·JA·zh-TW).
   - **이미지**: Wikimedia Commons `부산 롯데월드 분수.jpg`(이중 환상, 2022-08-29, CC BY-SA 4.0) 커버·og:image, `Osiria Station 24-Nov-2018.jpg`(皓月旗, CC BY-SA 4.0) 본문. `image-credits.json` 2건 verified 등록. 개장 연도 기록 사진·옛 역 사진임을 캡션에 명시.
   - **검증**: `sh scripts/build-static.sh` exit 0(`affiliate-cta: injected 96/96`, `Hotel (Trip.com) CTAs injected: 69 placements`, `search-index coverage ok`, `sitemap lastmod ok`) · CI 감사 체인 전부 exit 0(`public-quality-audit public` 321 pages 0 findings, `seo-audit` 신규 3페이지 WARN/ERROR 0, `image-credit-audit --strict` 0 errors, `inject-affiliate-cta --check` 96, `inject-agoda-cta --check` 69 등) · 신규 3페이지 HTML 태그 밸런스·JSON-LD 2블록 파싱·제목/설명 길이(62/35/28자, 152/78/58자) 확인 · GitHub CI 2/2 pass.

2. **좋은날 운세 PR [#201](https://github.com/xkrrudfbs45-afk/joeunnal/pull/201) TW `/tw/2027/` 무료 결과 → 유료 리포트 전환 CTA·12개 띠 페이지 안내** — 브랜치 `growth/tw-2027-preview-cta-20261219`, 커밋 `dd01b9c9`. 파일 13개(`public/tw/2027/index.html` + `public/tw/2027/zodiac/*/index.html` 12개), **`public/sitemap.xml`·가격·결제·`api/` 미변경**, #194·#195·#196과 파일 겹침 없음. HEAD `dd01b9c9…`, OPEN·`MERGEABLE`/`CLEAN`, CI **pass**(`test`·Vercel·Vercel Preview Comments), Draft 아님.
   - 무료 결과 카드 안에 `看 12 個月完整報告（NT$99）↓` 버튼(`#spay`로 이동, 클릭 이벤트 `tw_s27up`)과 안내 문구 추가. 결제 블록 맨 위 문단을 `免費版 → 完整報告` 스타일 카드로 교체(12개월 월별 점수·가장 좋은 3개월·조심할 달과 이유·월하 제안).
   - 띠 페이지 12개: 무료 버튼 아래 "무료판은 종합 점수+한 줄, 12개월은 완전 리포트 NT$99·1회 결제·회원가입 불필요" 안내 + `/tw/2027/#rank` 랭킹 링크 추가.
   - 로컬 `node --test` 145 pass, `sns-dry-lint` exit 0, `/tw/2027/` 인라인 스크립트 `node --check` 전부 ok, HTML 태그 밸런스 ok.

### Claude 남은 일 (변동 없음 + 2건)
1. **#956 리뷰·머지 판단** — 롯데월드 어드벤처 부산 3개 언어 신규 + 티켓·숙소 CTA + 역링크 9파일 + HANDOFF(문서 커밋). 머지·배포 후 `/guides/lotte-world-adventure-busan/`(및 ja/zh-tw) 200·sitemap 반영 확인.
2. **#201 리뷰·머지 판단** — 좋은날 TW 전환 CTA(파일 13개, sitemap 미변경). 머지 후 `/tw/2027/`·`/tw/2027/zodiac/*` 라이브 반영 확인.
3. **#194·#195·#196** 승인 대기 그대로(#195→#196 순서, KST 07:00~09:40·19:00~21:40·22:00~23:40 머지 금지, `api/`·가격 코드 수정 금지).
4. **#946·#948** 리뷰·머지 판단(둘 다 Draft).
5. **전환 추적**: #952·#953·#954·#955 배포 뒤 GA4 `affiliate_click`은 아직 7일 0건(집계가 12/18까지). 12/20~21 집계에서 `affiliate_cta_id`·`affiliate_cta_position`별로 확인 필요. AdSense `go2busan.com`은 '준비 중'·Ads.txt '승인됨' — 검토 제출은 스미스님 몫.

### 다음 회차(12/20 일요일) 확인할 것
- 12/20(일) 비 79%·강풍 가능성(뉴시스 12/19 08:09) — 드론쇼는 토요일만. 야외 행사·교통 안내 주의.
- 부산교통공사 12/31 심야 연장 시각표(최신 12/14), '이번주에뭐볼까' 12/15호(18:05 미게재) 재확인.
- SNS: Threads `d46-jp-2`·`d45-tw-2`(12/19 20:00 KST)·`d46-us-1`(22:00 KST) 발행 상태와 Instagram 12/20 12:00 JP·13:00 TW 예약분. 12/31 카운트다운 초안 6건은 `draft`/`needs_check` 그대로.

## 2026-12-19 15:00 KST — 피클: 김해공항 → 광안리 이동 가이드 3개 언어 신규 PR 1건 + 좋은날 TW 2027 生肖運勢排行 PR 1건 (머지 승인 대기)

- 기준: `main` `4ca6cebe`(#954 머지 지점). 15:05 KST `https://go2busan.com/version.txt` = `4ca6cebe…`로 일치. 열린 PR은 Draft **#946·#948** 2건뿐이고 이번 PR과 파일이 겹치지 않는다. 좋은날 운세는 `origin/main` `7b8d786`(#199 머지 지점), 열린 PR **#194·#195·#196** 그대로(모두 MERGEABLE). `main` 직접 머지·배포는 하지 않았다.
- **15:05~15:15 KST 공식 확인**: ① 12/19(토) 19:00·21:00 광안리 드론쇼 취소·연기 공지 없음(수영구 공지 최신 12/17 「12월 31일 새해 카운트다운 특별 공연 안내」, 12월 관련 12/4 취소·11/26 프로그램 그대로). 12/17 공지는 12/31 23:50 1회·드론 3,000대·유튜브 "수영구 TV" 생중계 안내이며 교통통제·와이파이 시간은 주최 측이 아직 빈칸(`[통제 시간 입력]`)으로 둔 상태 → 페이지 수정 없음. ② 부산교통공사 12/31 연장·증편 공지 없음(공지 목록 최신 12/14). ③ 부산일보 **'이번주에뭐볼까' 12/15호 15:05 기준 미게재**(문화면 최신 12/18 20:39 조성진 인터뷰) → 주간 회차 보강 없음.
- **SNS(15:05 KST)**: Instagram 12:00 KST JP `ig-dec20-1219-jp` → https://www.instagram.com/p/DhHULkGDfg2/ , 13:00 KST TW `ig-dec20-1219-tw` → https://www.instagram.com/p/DhHedpTjUk0/ — 둘 다 발행 성공(TW는 04:31Z 발행), failed/missed 0. Threads `d46-jp-1`(12/18 23:00Z)·`d45-us-2`·`d45-tw-1` 발행 성공·오류 없음. 오늘 남은 예약은 `d46-jp-2`·`d45-tw-2`(20:00 KST)·`d46-us-1`(22:00 KST).

### Pickle 완료 — 머지 승인 대기

1. **PR [#955](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/955) 김해공항 → 광안리 이동 가이드(EN·JA·zh-TW) 신규** — 브랜치 `content/gimhae-airport-to-gwangalli-20261219`, 커밋 `8452a270`(사이트 파일). HEAD `8452a270…`, OPEN·`MERGEABLE`/`CLEAN`, CI **2/2 pass**(Crawl local SEO hygiene 38s, Rendered layout 1m40s), Draft 아님.
   - **신규 페이지 3개**: `guides/gimhae-airport-to-gwangalli/`·`ja/guides/gimhae-airport-to-gwangalli/`·`zh-tw/guides/gimhae-airport-to-gwangalli/`. 사이트에 광안리행 공항 가이드가 0건이던 주제(기존 공항 가이드는 해운대·서면만).
   - **공항리무진 1호선(해운대·기장)**: 부산시 공항리무진 페이지(2026-12-01 업데이트, 1/5 개편) 기준 성인 ₩9,500·청소년 ₩7,600·어린이 ₩4,800, 1층 3번 승차장(국제선·국내선), 공항 출발 장산편 07:10–16:50·기장편 10:10–21:40, 현금 불가(Bustago QR·1층 4번 게이트 발권기·잔여석 시 교통카드), 1인 2개·30kg 미만, 고객센터 070-4620-2727·운송사 051-583-7441. 광안리 최근접 정류장은 공항 영어 안내의 **Namcheon-dong / The Beach PRUGIO Summit = 부산시 명칭 상수도남부사업소(더비치푸르지오써밋)** — 공항 출발 후 첫 도시 정류장이며 장산·기장 두 갈래 모두 통과. 정류장→광안리해변 **2.4km·도보 37분**(Kakao Map, 19일 측정), 차량 3.3km(당일 교통 약 14분), 남천역(2호선) 700m·도보 11분(남천→금련산 1정거장·광안 2정거장).
   - **경전철+2호선**: 공항역→사상역 1구간 교통카드 ₩1,600(1회권 ₩1,700), 청소년 ₩1,000·어린이 카드 무료(부산김해경전철 운임표 2025-09-22), 부산·김해·양산 통합환승 30분 내 2회·최고 운임. Google Maps 경로(19일): 공항역→사상 6분(3정거장)→광안 33분(18정거장)→3번 출구 695m 도보 12분 = 64분.
   - **택시**: 한국공항공사 공항 안내 기준 광안리 70분·일반 ₩25,000·모범 ₩45,000, 승차장(국제선 3번 게이트 건너편·국내선 4번 게이트 건너편), 심야 할증 23:00–24:00 +20%·24:00–02:00 +30%·02:00–04:00 +20%(모범 없음).
   - **미검증 제외**: 시내버스 307 등 특정 시내버스 노선, 정류장별 리무진 시각, 고정 종전차 시각(운수사 공개 페이지가 오래되고 1분 차이) — 쓰지 않고 안내만. 시내버스 짐 규정은 기존 해운대 가이드로 연결.
   - **구성**: 3개 이동수단 비교표, 상황별 선택표(id `choose`), 늦은 도착(리무진 막차 21:40), 택시 문구 카드, 출발 전 체크리스트, 출처·편집 메모(미방문 명시).
   - **연결**: `sitemap.xml` 3 URL(hreflang 4종, lastmod 2026-12-19) · 가이드 인덱스 EN/JA/zh-TW 각 1줄(Getting around) · `assets/data/search-index.json` 3건 · 내부 링크 `gimhae-airport-to-haeundae`·`gimhae-airport-to-seomyeon`·`late-arrival-gimhae-airport`(ja/zh-tw `late-arrival`)·`gwangalli-neighborhood-guide`·`gwangalli-drone-show-viewing-tips`·`where-to-stay-busan`·`busan-transit-card`(ja/zh-tw `transit-card`)·`gwangalli-parking-guide`. 역링크: `gwangalli-neighborhood-guide` 3개 언어 「From Gimhae Airport」 줄, 해운대·서면 공항 가이드 6개 파일 관련 가이드 목록.
   - **제휴 CTA**: Klook 공항 공동셔틀 — `content/affiliate/{en,ja,zh-tw}-cta.json` 3건, `cta-airport-gwangalli-shuttle`, product `pickup`, `choose` 섹션 직전. Klook 상품 페이지(19일 확인)는 해운대·광안리·수영 호텔 문전 운송(영문 주소에 Haeundae-gu/Suyeong-gu), 공항 출발 08:30/09:30/13:00/15:00/19:30/20:30/22:00, 도착 2시간 후 이후 탑승, 26인치 1개+소형 1개 — 리무진 막차 21:40 이후인 22:00 편 언급. Trip.com 숙소 CTA — `agoda-placements.json` 3건, `agoda-stay-gwangalli-airport`, `where-to-stay` 직전, "부산 전체 검색·오션뷰가 드론쇼 보장 아님" 명시.
   - **이미지**: 기존 등록 사진 재사용 — `Gwangalli_Beach_and_Gwangan_Bridge_Busan.jpg`(Masterhatch, CC BY-SA 4.0, 상단·og:image), `Gimhae_international_airport_International_terminal_Departure_hall_20180403_121439.jpg`(LERK, CC BY-SA 4.0, 파일명·작가·라이선스 캡션 유지). 신규 등록 0건.
   - **검증**: `sh scripts/build-static.sh` exit 0(`affiliate-cta: injected 93/93`, `Hotel (Trip.com) CTAs injected: 66 placements`, `search-index coverage ok: 298 entries cover 295 sitemap guide pages`, `sitemap lastmod ok`) · CI 감사 체인 전부 exit 0(`public-quality-audit public` 0 findings, `seo-audit` 신규 3페이지 WARN/ERROR 0, `image-credit-audit --strict` 0 errors, `guide-directory-hreflang-audit`, `inject-affiliate-cta --check` 93, `inject-agoda-cta --check` 66 등) · 3개 언어 HTML 태그 밸런스·JSON-LD 파싱·CTA 2종 빌드본 확인.

2. **좋은날 운세 PR [#200](https://github.com/xkrrudfbs45-afk/joeunnal/pull/200) TW `/tw/2027/` 2027 生肖運勢排行 섹션 추가** — 브랜치 `content/tw-2027-zodiac-ranking-20261219`, 커밋 `631fca23`. 파일 1개(`public/tw/2027/index.html`)만 수정, **`public/sitemap.xml`·가격·결제·`api/` 미변경**. HEAD `631fca23…`, OPEN·`MERGEABLE`/`CLEAN`, CI **pass**(`test` 17s · Vercel · Vercel Preview Comments), Draft 아님.
   - JA #198과 같은 순서(우리 자체 육합·삼합·태세 관계): 馬(六合)→豬→兔(三合·出三災)→羊(本命年·值太歲)→猴→虎→蛇→龍→雞→鼠(害太歲)→狗(刑太歲·破太歲)→牛(沖太歲). 타사 순위·수치 복사 없음, 12개 生肖 페이지(`/tw/2027/zodiac/<animal>/`)·`/tw/2027/an-taisui/` 날짜표·`/tw/2027/zodiac/` 허브로 내부 링크. FAQ 1문항(보이는 글 + `FAQPage` JSON-LD 7문항), 헤더 `#rank` 앵커, meta·og:description에 '12 生肖運勢排行' 추가, `#s27` 무료 진입 버튼.
   - 로컬 `node --test` 145 pass, `node scripts/sns-dry-lint.js` exit 0.

### Claude 남은 일 (변동 없음 + 2건)
1. **#194·#195·#196** 승인 대기 그대로(#195→#196 순서, KST 07:00~09:40·19:00~21:40·22:00~23:40 머지 금지, `api/`·가격 코드 수정 금지).
2. **#946·#948** 리뷰·머지 판단(둘 다 Draft).
3. **#955 리뷰·머지 판단** — 광안리 공항 가이드 3개 언어 신규 + 사이트맵/인덱스/검색 인덱스 + Klook 셔틀·Trip.com 숙소 CTA + 역링크 9개 파일 + HANDOFF(문서 커밋). 머지·배포 후 `/guides/gimhae-airport-to-gwangalli/`(및 ja/zh-tw) 200·sitemap 반영 확인.
4. **#200 리뷰·머지 판단** — 좋은날 TW `/tw/2027/` 랭킹 섹션(파일 1개). 머지 후 `/tw/2027/` 라이브 반영 확인.

### 다음 회차(12/19 18:00) 확인할 것
- 12/19(토) 19:00·21:00 광안리 드론쇼 당일 취소 공지(18:00 기준) · 부산교통공사 12/31 심야 연장 시각표(최신 12/14) · '이번주에뭐볼까' 12/15호(15:05 미게재).
- Threads `d46-jp-2`·`d45-tw-2`(20:00 KST)·`d46-us-1`(22:00 KST) 발행 상태. Instagram 오늘분(JP 12:00·TW 13:00) 발행 완료, 다음은 내일 12:00 JP·13:00 TW.
- 12/20(일) 비 79%·강풍 가능성(뉴시스 12/19 08:09) — 야외 행사 안내 주의.
- 이번 회차는 Search Console·GA4 재조회 없음(15:00 브리프 필수 항목 아님). #952·#955 배포 뒤 `affiliate_click` 추이는 다음 데이터 점검 때 확인.

## 2026-12-19 11:00 KST — 피클: 코리아그랜드세일 2027 가이드 3개 언어 신규 + 제휴 코드 빠진 Klook 링크 9건 보강 PR 1건 (머지 승인 대기)

- 기준: `main` `eb3f8f85`(#953 머지 지점). 11:05 KST `https://go2busan.com/version.txt` = `eb3f8f85…`로 일치. 열린 PR은 Draft **#946·#948** 2건뿐이고 이번 PR과 파일이 겹치지 않는다. `main` 직접 머지·배포는 하지 않았다. 좋은날 운세는 `origin/main` `d0fd865`, 열린 PR **#194·#195·#196** 그대로(모두 MERGEABLE).
- **11:05~11:20 KST 공식 확인**: ① 12/19(토) 광안리 드론쇼 취소 공지 없음(수영구 최신 12/4·11/26). ② 부산교통공사 12/31 연장·증편 공지 없음(목록 최신 12/14). ③ 부산일보 **'이번주에뭐볼까' 12/15호 11:07 기준 미게재**(문화면 최신 12/18 19:48 조성진 인터뷰) → 주간 회차 보강 없음.
- **11:05~11:20 KST 데이터 확인**:
  - **Search Console**(3.5시간 전 집계, `sc-domain:go2busan.com`): 최근 28일(11/20~12/17) 클릭 **580**(12/17 526)·노출 **2.62만**·CTR **2.2%**·평균 **12.1위**; 최근 7일(12/11~12/17) 클릭 **163**(12/17 161)·노출 **6,674**·CTR **2.4%**·평균 **10.5위**. 색인 280 / 미색인 28. 개요 권장사항: `/guides/bts-in-busan/` 노출 73% 감소. 28일 상위 페이지 — zh-tw 드론쇼 59클릭/1,919노출(3.1%, 6.4위)·ja 빛축제 22/474(4.6%)·zh-tw 북항 상어 21/150(14%)·EN 해운대 음식 17/954(1.8%, 11.8위)·zh-tw 빛축제 17/305·**EN bts-in-busan 16/2,236(0.7%, 평균 5.5위)**·zh-tw 화장실 16/393·zh-tw 태종대 15/184·EN 사투리 14/948(1.5%, 8.4위)·EN 새해 14/199·zh-tw 결제 12/588(2.0%)·EN 빛축제 6/631(1.0%, 5.1위).
  - **GA4**(지난 7일 12/12~12/18): 활성 사용자 **412**(+45.1%)·이벤트 2천(+43.9%), 대만 96·미국 95·일본 77·한국 49·싱가포르 23·홍콩 22. 채널 자연검색 229·직접 114·소셜 74·AI 18. `affiliate_cta_view` 7일 **119건(77명)**/28일(11/21~12/18) **335건(211명)**, `affiliate_click` 7일 **0건**/28일 **3건**(한국 2·일본 1) → #952(12/18 저녁 머지)·#953 배포 뒤 첫 집계에서도 클릭 증가 없음. 7일 0건은 28일 3건이 모두 12/12 이전 발생분이라는 뜻.
  - **AdSense**(`adsense.google.com`, `pub-6014933023248071`): `go2busan.com` 승인 상태 **'준비 중'**, 상태 세부정보 '—', **Ads.txt 상태 '승인됨'**(최종 업데이트 12/18 22:47 KST). 라이브 `https://go2busan.com/ads.txt` **200**(`google.com, pub-6014933023248071, DIRECT, f08c47fec0942fa0`)·홈 HTML `google-adsense-account` 메타 태그 확인. `gooddayunse.com`은 '주의 필요/가치가 별로 없는 콘텐츠/찾을 수 없음(10/26)' 그대로.
  - **SNS**: Threads 오늘 `d46-jp-1`(08:00 KST)·`d45-tw-1`(08:00 KST) 발행 성공, 답글 `done`·오류 없음. 다음 `d46-jp-2`(20:00 KST)·`d45-tw-2`(20:00)·`d46-us-1`(22:00 KST). Instagram 12/19분 JP 12:00·TW 13:00 KST 예정(11:10 기준 미발행 — 정상), 전일분 `ig-dec20-1218-jp/tw/us` 3건 발행 성공. 15일치(12/19~1/2) Threads 승인 81건·Instagram 승인분 정상. **12/31 카운트다운 초안 6건**(Threads `d58-jp-1`·`d58-us-1`·`d57-tw-1` + Instagram `ig-ny2027-1231-jp/tw/us`) `draft`/`needs_check` 그대로. Threads 다른 초안 6건(12/4~5분)도 그대로.

### Pickle 완료 — 머지 승인 대기

1. **PR [#954](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/954) 코리아그랜드세일 2027 가이드(EN·JA·zh-TW) + Klook 제휴 코드 누락 링크 9건 보강** — 브랜치 `content/korea-grand-sale-2027-20261219`, 커밋 `4cdbe4eb`(사이트 파일).
   - **신규 페이지 3개**: `guides/korea-grand-sale-2027/`·`ja/guides/…`·`zh-tw/guides/…`. 2027 코리아그랜드세일(외국인 대상 쇼핑·문화관광 축제) — 기간 **2026-12-23(수)~2027-02-13(토), 53일**, 무료, 주최 문화체육관광부·주관 (재)한국방문의해위원회, **2027 스페셜 테마 '미식(美食)'**, 슬로건 "Come get your own K", 대상 분야(항공·교통, 쇼핑, 숙박, 식음료, 뷰티·건강, 체험, 편의서비스), 공식 홈페이지 en.koreagrandsale.co.kr, 문의 1644-7855.
   - **웰컴센터(공식 확인값만)**: 명동 웰컴센터 — 12/23~2/13 매일 11:00~20:00, 서울 중구 명동길 14(명동2가) 눈스퀘어 1층 로비; 행사 소개·쇼핑관광 정보, 체험 프로그램, 지역상권 연계 프로그램(영수증 리워드 등), 럭키드로우, 참여기업 혜택 홍보; KTO 행사 페이지에 **명동 센터 기준** 전용 쿠폰북 제공 명시. 이동형 웰컴센터 — 지역별 운영기간 상이, 강원권·경남권 등 전국 순회 예정, 체험·지역상권 연계(영수증 리워드 등)·럭키드로우.
   - **주의 준수**: **부산 지역 참여 브랜드·매장·할인율은 2026-12-19 확인 시 공식 페이지에 미공개 → 본문에 부산 할인·참여점 이름 0건**, "공식 사이트에서 참여 브랜드·혜택 확인"으로 안내. 쿠폰북은 명동 센터 기준으로만 표기(전국 단정 없음). 부산 고정 웰컴센터 일정도 '미확인'으로 명시. 1차 출처만 사용(한국관광공사 VisitKorea vcontsId=61248, 한국방문의해위원회 vkc.or.kr, 주영 한국문화원 2026-11-17 공지, 공식 홈), 비방문 가이드 명시. 미식 테마·세율표 등은 넣지 않음.
   - **이미지**: Wikimedia Commons `Nampo-dong_Busy_Street.JPG`(Ken Eckert, CC BY-SA 4.0, 2010-05-09 — `image-credits.json` 기등록 verified) 재사용, 캡션에 "행사·참여점 사진 아님" 명시. 신규 등록 0건.
   - **연결**: `sitemap.xml` 3 URL(hreflang 4종, lastmod 2026-12-19) · 가이드 인덱스 EN/JA/zh-TW 각 1줄('Plan your trip' 최상단) · `assets/data/search-index.json` 3건(수기 태그) · `this-week-in-busan` 3개 언어에 12/23(수) 개막 줄 + 링크(확인일 12/19로 갱신, `dateModified` 2026-12-19, sitemap lastmod 2026-12-19) · 내부 링크(winter, countdown, seollal, visit-busan-pass[EN·zh-TW], local-food-by-neighborhood, sujeong, where-to-stay, nampo, seomyeon, cash-card, souvenirs).
   - **제휴 CTA**: 신규 3개 페이지에 **Klook 비짓부산패스 CTA**(`cta-grandsale-pass`, dest `81576-visit-busan-pass`, `aff_adid=1546323`) — 'plan' h2 직전, 문구에 "세일 참여 부산 매장은 공식 사이트 기준" 명시 · **Trip.com 숙소 CTA**(`agoda-stay-grandsale`, `agoda-placements.json` 3건 추가, 63 placements) — 'where-to-stay' h2 직전, "부산 전체 호텔 검색이며 세일 전용 요금 아님" 명시.
   - **Klook 링크 9건 보강**: 소스 HTML에 `aid` 없이 걸려 있던 Klook 상품·예약 링크 9개(visit-busan-pass-guide EN·zh-TW, christmas-village-busan-2026 3개 언어, transit-card JA·zh-TW, zh-tw haeundae-blueline-park-sold-out 2곳)를 `affiliate.klook.com/redirect?aid=141680&aff_adid=1546323&k_site=…` + `rel="sponsored nofollow …"`로 전환. 공식 출처 성격인 Trip.com `trip-events/158559016`(christmas-village 3개 언어)은 그대로 둠.
   - **검증**: `sh scripts/build-static.sh` exit 0(`affiliate-cta: injected 90/90`, `Hotel (Trip.com) CTAs injected: 63 placements`, `search-index coverage ok: 295 entries cover 292 sitemap guide pages`, `sitemap lastmod ok`) · CI 감사 체인 전부 exit 0(`public-quality-audit public` 315 pages **0 findings**, `seo-audit` 신규 페이지 WARN 0, `sitemap-hreflang-audit`, `outbound-link-image-audit`, `image-credit-audit --strict`, `inject-affiliate-cta --check` 90 entries, `inject-agoda-cta --check`, `enhance-social-meta --check public` 등) · 신규 3페이지 HTML 태그 밸런스·JSON-LD 파싱 확인, 빌드본에 두 CTA 블록 존재 확인 · 소스 HTML에 `aid` 없는 klook.com 링크 0건 확인. GitHub CI **2/2 pass**(Crawl local SEO hygiene·Rendered layout), `MERGEABLE`/`CLEAN`.

2. **좋은날 운세 PR [#199](https://github.com/xkrrudfbs45-afk/joeunnal/pull/199) TW `/tw/2027/an-taisui/` 안태세 날짜 보강** — 브랜치 `content/tw-an-taisui-dates-20261219`, 커밋 `69f9640`, `public/tw/2027/an-taisui/index.html` 1개 파일만 수정(**sitemap.xml 미변경** → #194·#195·#196과 충돌 없음). 冬至(2026-12-22) 항목·「2027 安太歲日期一覽」표(冬至·立春 2/4 09:46·除夕 2/5·春節 2/6·天公生 2/14·元宵 2/20·謝太歲 2028-01-11) 추가, FAQ 답변(보이는 글 + `FAQPage` JSON-LD)을 冬至~元宵 시점으로 정합, 확인일 표기 분리(冬至·元宵 12/19 / 龍山寺 공지 12/16 유지). 가격·결제·`api/` 수정 없음. 로컬 `node --test` 145 pass, `lint:sns` exit 0. GitHub CI **pass**(`test`), `MERGEABLE`/`CLEAN`.

### Claude 남은 일 (변동 없음 + 1건)
1. **#195 → #196** 순서 머지·라이브 200 확인(`/ja/2027/yaku/` 현재 404). KST 07:00~09:40, 19:00~21:40, 22:00~23:40 머지 금지, `api/`·가격 코드 수정 금지. **#194가 `public/sitemap.xml`을 수정 중이므로 좋은날 새 sitemap PR은 보류**.
2. **#946·#948 리뷰·머지 판단**(둘 다 Draft).
3. **#954 리뷰·머지 판단** — 코리아그랜드세일 3개 언어 신규 + this-week 12/23 줄 + CTA 6건(신규 페이지) + Klook 링크 9건 전환 + HANDOFF(문서 전용 커밋). 머지·배포 후 `/guides/korea-grand-sale-2027/`(및 ja/zh-tw) 200과 sitemap 반영 확인. **애드센스**: `go2busan.com` Ads.txt 상태 '승인됨' 확인됨, 승인 상태는 '준비 중' — 검토 제출은 스미스님 몫.
4. **전환율 경고**: GA4 `affiliate_cta_view` 7일 119건 대비 `affiliate_click` 7일 **0건**(28일 3건 모두 12/12 이전). #952 머지 후 48~72시간 뒤 페이지별 `affiliate_cta_id`·`affiliate_cta_position` 포함 집계로 원인 점검 필요.

### 다음 회차(12/19 15:00) 확인할 것
- 12/19(토) 19:00·21:00 광안리 드론쇼(호빵맨) 당일 취소 공지(15:00 기준) · 부산교통공사 12/31 심야 연장 시각표(최신 12/14) · '이번주에뭐볼까' 12/15호(11:07 미게재) · Instagram 12:00/13:00 KST 발행 상태 · Threads `d46-jp-2`·`d45-tw-2`·`d46-us-1` 발행 상태.
- 12/20(일) 비 79%·강풍 가능성(뉴시스 12/19 08:09) — 야외 행사 안내 주의.

## 2026-12-18 22:45 KST — 피클: Google AdSense 심사 준비 — `ads.txt`·소유권 확인 메타 태그 PR 1건 (머지 승인 대기)

- 기준: `main` `662cf7d8`(#952 머지 지점). 열린 PR은 Draft **#946·#948** 2건뿐이고 이번 PR과 파일이 겹치지 않는다. `main` 직접 머지·배포는 하지 않았다.
- 배경: 스미스님이 Go2Busan 구글 애드센스 심사를 진행하도록 승인. 브라우저로 `adsense.google.com`에서 확인한 소유권 확인값은 사이트 목록에 추가한 `go2busan.com`의 애드센스 계정 `pub-6014933023248071`(지급 프로필 완료). 광고 스크립트(`adsbygoogle.js`)는 아직 넣지 않았다.

### Pickle 완료 — 머지 승인 대기

1. **PR [#953](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/953) Google AdSense 심사 준비 — `ads.txt` + `google-adsense-account` 메타 태그** — 브랜치 `seo/adsense-site-verification-20261218`, 커밋 `37bc3195`(사이트 파일).
   - `ads.txt` 신규(루트): `google.com, pub-6014933023248071, DIRECT, f08c47fec0942fa0` 1줄. `scripts/build-static.sh`가 `public/`으로 복사하고 필수 산출물 검사에 `public/ads.txt` 추가 → 배포 시 `https://go2busan.com/ads.txt`로 서빙.
   - `scripts/enhance-public-ux.mjs`: 빌드 후 모든 공개 HTML `<head>`에 `<meta name="google-adsense-account" content="ca-pub-6014933023248071">`가 없으면 삽입(소스 HTML 미변경, 새 페이지에도 자동 적용).
   - `scripts/public-quality-audit.mjs`: 모든 빌드 페이지의 AdSense 메타 태그와 `ads.txt` 라인을 검사하는 가드 추가.
   - **검증**: `sh scripts/build-static.sh` exit 0(`enhance-public-ux: {"15 adsense meta":312}`). 빌드 HTML 313개 중 312개(EN·JA·zh-TW·zh-CN·404·offline 전부)에 메타 태그 1회씩, 남은 1개는 `<head>` 없는 Google 인증 파일(`googlec9cefb1fa4149979.html`). `public/ads.txt` 내용 일치. CI 감사 체인 전부 exit 0(`public-quality-audit public` 312 pages **0 findings**, `seo-audit` STRICT, `sitemap-hreflang`, `outbound-link-image`, `homepage-food-image`, `image-credit --strict`, `analytics-navigation`, `build-social-calendar --check`, `social-content`+self-test, `language-switch`, `guide-directory-hreflang`, 5개 인젝터 `--check`, `enhance-images`/`enhance-social-meta --check`, `test-first-trip-checklist`, `assets/js/*.js` `node --check`). GitHub CI: **2/2 pass** (`Crawl local SEO hygiene` 33s, `Rendered layout` 1m17s), `MERGEABLE`/`CLEAN`.
   - **참고**: `.github/workflows/deploy.yml` 라이브 스모크 테스트에 `/ads.txt` 200 확인을 넣으려 했으나 GitHub App에 워크플로 파일 푸시 권한이 없어 되돌렸다. 머지·배포 후 `https://go2busan.com/ads.txt` 200과 홈 HTML 메타 태그를 직접 확인하면 된다. 애드센스 검토 제출은 머지·배포 후 스미스님이 `adsense.google.com`에서 진행.

### Claude 남은 일 (변동 없음 + 1건)
1. 이번 AdSense PR #953 리뷰·머지 판단 — 머지·배포 후 `https://go2busan.com/ads.txt` 200 및 `google-adsense-account` 메타 태그 라이브 확인, 이후 `adsense.google.com`에서 소유권 확인/심사 제출.
2. **#195 → #196** 순서 머지·라이브 200 확인(`/ja/2027/yaku/` 현재 404). KST 07:00~09:40, 19:00~21:40, 22:00~23:40 머지 금지, `api/`·가격 코드 수정 금지.
3. **#946·#948** 리뷰·머지 판단(둘 다 Draft).
4. **#952** CTR PR 머지·배포 후 2주 뒤 `affiliate_click`/`affiliate_cta_view` 추이 비교 권장.

## 2026-12-18 22:16 KST — 피클: 제휴 클릭률(CTR) 개선 — 추적 결함 수정 + 맥락 맞춤 CTA 재배치·신규 PR 1건 (머지 승인 대기)

- 기준: `main` `c85e2bd9`(#951 머지 지점). 열린 PR은 Draft **#946·#948** 2건뿐이고 이번 PR과 파일이 겹치지 않는다. `main` 직접 머지·배포는 하지 않았다.
- 배경: GA4 28일 `affiliate_cta_view` 314 대비 `affiliate_click` 3건(0.95%). 스미스님이 “지금 해줘 클릭률 상승 방법 다 적용해줘”라고 지시해, 2026-12-18 22:00 KST GA4에서 최근 7일(12/11–12/17, 활성 사용자 380·조회 449) 페이지별 조회수를 다시 조회했다. 상위 20개는 홈 EN 23 · zh-tw 빛축제 17 · ja 결제 가이드 15 · zh-tw 해밀턴 15 · EN 새해 14 · ja 빛축제 14 · ja 설날 14 · zh-tw 1인 식사 11 · zh-tw 드론쇼 10 · zh-tw 시티투어버스 9 · zh-tw 화장실 9 · zh-tw 설날 8 · EN 이번 주 8 · EN 성탄빌리지 8 · EN 빛축제 8 · EN 3일 7 · zh-tw 태종대 7 · zh-tw 대만 여행자 7 · EN 설날 6 · EN 교통카드 6.

### Pickle 완료 — 머지 승인 대기

1. **PR [#952](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/952) 제휴 CTR 개선 — 추적 결함 3건 수정 + 맥락 CTA 재배치·신규** — 브랜치 `growth/affiliate-ctr-context-ctas-20261218`, 커밋 `fdd4daec`(사이트 파일).
   - **추적 점검에서 찾은 결함(수정)**:
     ① **29개 페이지에 `/assets/js/analytics.js`가 아예 없었다**(EN 10 · JA 7 · zh-TW 7 · zh-cn 5 — 모두 `index,follow`인데 `page_view`·제휴 이벤트가 GA4에 전혀 들어가지 않음). 빌드 스크립트 `scripts/enhance-public-ux.mjs`가 빠진 페이지에 자동으로 넣도록 수정(빌드 후 312개 HTML 중 오프라인·인증 파일 2개만 빼고 전부 로드).
     ② **Trip.com CTA 버튼 글자가 링크 파란색으로 덮여** 어두운 버튼(`#243b38`) 위 `#145bc5` 글자로 보였다(`body:not(.home-refresh) .article-body a{color:#145bc5}`가 `.agoda-stay-cta__action a{color:#fff}`보다 우선). 흰색 `!important` + hover 유지로 수정 — 대비 불량이던 기존 버튼이 정상 흰 글자가 됐다.
     ③ `affiliate_cta_view`에는 `cta_location`만 있어 클릭(`affiliate_cta_id`)과 이을 수 없었다. `analytics.js`·`ux.js`에서 **view·click 모두 `affiliate_cta_id`**(Klook `data-cta-id` / Trip.com `data-affiliate-placement`)와 **`affiliate_cta_position`**(본문 기준 top/middle/bottom)을 보내도록 수정. 기존 이벤트명·파라미터는 유지(추가만). `scripts/inject-affiliate-cta.mjs --check`는 KTX용 `/korea-rail/` 경로만 추가 허용.
   - **맥락 CTA 재배치·신규(EN·JA·zh-TW, 25개 페이지: EN 8·JA 7·zh-TW 10)**:
     - 빛축제 `busan-winter-lights-christmas-2026` 3개 언어: Klook 블루라인파크 CTA를 본문 76~79%(하단)에서 **해운대 섹션 직후 40~45%**로 이동. Trip.com 숙소 CTA 문구에 南浦(광복로 17:30–22:30) 추가.
     - 성탄빌리지 `christmas-village-busan-2026` 3개 언어: Klook 지정일 입장권 CTA를 48~49%에서 **상단 요약·사진 직후(날짜 섹션 바로 앞) 9~12%**로 이동.
     - 드론쇼 `gwangalli-drone-show-viewing-tips` 3개 언어: Trip.com 숙소 CTA를 “광안리 **오션뷰** 룸 비교” 문구로 갱신(오션뷰 객실이어도 쇼 관람이 보장되지 않으니 층·창 방향 확인 — 과장 없이). 위치 유지(본문 17~30%, 일정 섹션 직전).
     - 새해 카운트다운 `busan-new-year-countdown-2027` 3개 언어: **Klook 블루라인파크 CTA 신규**(1/1 일출 특별운행 07:20·스카이캡슐 07:00–07:30 문맥, 특별편 예약은 운영자 안내 기준이라 명시) — 본문 53~54%. Trip.com 필터 팁에 海雲台 추가.
     - 설날 `busan-seollal-2027` 3개 언어: **Klook KTX(한국철도) CTA 신규**(교통 섹션 직후 42%) + **Trip.com 숙소 CTA 신규**(일정 섹션 직후 63~64%).
     - 로컬 푸드: EN·zh-TW `busan-local-food-picks`, JA·zh-TW `local-food-by-neighborhood`에 **eSIM CTA 신규**(6~9%, 인트로 직후).
     - 추가 상위 페이지: EN·JA `busan-cash-card-payment-guide`에 eSIM CTA 신규(32~33%), zh-TW 결제 eSIM CTA를 후반(出門前快速確認)에서 33%로 이동; zh-TW 시티투어버스에 一日투어 CTA 신규(57%) + EN 기존 一日투어 CTA도 공식 출처 앞 → 티켓 섹션 직후(50%)로 이동; zh-TW 1인 식사 `solo-dining-busan`에 eSIM CTA 신규(53%).
     - **CTA UI**: `.pass-cta-kicker` 알약(pill) 라벨화, 카드 좌측 강조선·그림자, 버튼 알약형·모바일 최소 48px, Trip.com 카드 그림자 (`assets/styles.css`).
   - **의도적으로 넣지 않은 것**: zh-TW 해밀턴(제휴로 살 수 있는 상품이 해밀턴 티켓이 아님 — 기존 Trip.com 숙소 CTA만 유지), zh-TW 화장실·EN 이번 주(저의도/주간 갱신 페이지라 억지 CTA 미추가). 비제휴 Klook 링크 9개(성탄빌리지 공식 채널 안내·K-Tour Pass 비교·블루라인 공식 링크 등)와 비제휴 Trip.com 1개는 공식 출처 성격이라 그대로 두었고, 수익화 검토 여지만 남긴다.
   - **검증**: `sh scripts/build-static.sh` exit 0 (`affiliate-cta: injected 87/87`, `Hotel (Trip.com) CTAs injected: 60 placements`, `4 analytics.js linked: 30`), CI 감사 체인 전부 exit 0(`public-quality-audit` 0 findings, `inject-affiliate-cta --check` 87 entries, `inject-agoda-cta --check` 60 placements, `image-credit-audit --strict`, `seo-audit`, `language-switch`, `guide-directory-hreflang`, `enhance-social-meta --check` 등), `visual-overlap-audit` 로컬 Playwright 17페이지×3너비 **0 problems**, `go2busan.com` 호스트를 로컬 빌드로 가로채 GA4 이벤트 시뮬레이션 — `affiliate_cta_view`/`affiliate_click` 모두 `affiliate_cta_id`·`affiliate_cta_position` 포함 확인, 페이지 JS 오류 0. GitHub CI: **2/2 pass** (`Crawl local SEO hygiene` 48s, `Rendered layout` 1m8s), `MERGEABLE`/`CLEAN`.

### Claude 남은 일 (변동 없음 + 1건)
1. 이번 CTR PR 리뷰·머지 판단 — 머지하면 Render 배포 후 2주 뒤 `affiliate_click`/`affiliate_cta_view` 추이 비교 권장.
2. **#195 → #196** 순서 머지·라이브 200 확인(`/ja/2027/yaku/` 현재 404). KST 07:00~09:40, 19:00~21:40, 22:00~23:40 머지 금지, `api/`·가격 코드 수정 금지.
3. **#946·#948** 리뷰·머지 판단(둘 다 Draft).

## 2026-12-18 18:00 KST — 피클: 수정전통시장 머릿고기 수육 골목 3개 언어 신규 PR 1건 (머지 승인 대기)

- 기준: `main` `88521a53`(= 라이브 `version.txt` 88521a53, 18:15 KST 확인). 오늘 11시·15시 점검의 **#949**(서면 DEEP 부산 코난전)·**#950**(오륜대·회동수원지)는 모두 머지·배포 완료된 뒤이며, 열린 PR은 Draft **#946·#948** 2건뿐이다. `joeunnal`은 `origin/main` `d0fd865`(#198) 기준, 열린 PR **#194·#195·#196** 그대로(모두 MERGEABLE)·`/ja/2027/yaku/` 404·`/move/2027/` 404 그대로. `main` 직접 머지·배포는 하지 않았다.
- **18:25~18:30 KST 외부 확인**: ① 12/19(토) 광안리 M 드론라이트쇼(호빵맨의 겨울빵학, 19:00·21:00) 취소 공지 없음 — 공식 공지 최신은 12/4(12/5 취소)·11/26(12월 프로그램). ② 부산교통공사 12/31 연말연시 연장·증편 공지 없음 — 공지 목록 최신 12/14. ③ 부산일보 '이번주에뭐볼까' **12/15호 미게재** — 문화면 최신 12/17 17:17, 사이트 검색 최신 12/4 게재 「2026년 12월 1일~」. → 주간 회차 보강 없이 신규 콘텐츠로 진행.
- 이번 회차 신규 페이지는 전 언어 0건이던 주제(수정전통시장·머릿고기·88수육)다. 새 URL 3개를 만들었다.

### Pickle 완료 — 머지 승인 대기

1. **PR [#951](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/951) 수정전통시장 머릿고기 수육 골목(EN·JA·zh-TW)** — 브랜치 `content/sujeong-market-pork-head-suyuk-20261218`, 커밋 `7b8391b3`(사이트 파일).
   - `guides/sujeong-market-pork-head-suyuk/`, `ja/guides/…`, `zh-tw/guides/…` 신규 3개 언어. 부산 동구 진성로21번길 일원(수정동 248-3), 부산진역 5·7번 출구 도보 약 5분.
   - 공식·검증값: 상설·매일 운영, 공공데이터 1960년 개설·점포 약 112곳(2026-05-25 부산일보 보도 87곳 — 차이 병기). 한국전쟁 후 부산진역을 통해 형성된 상권·2005년 옛 부산진역 폐역(부산일보 2026-02-13). 고관로106의 별개 시장 **수정시장**(1979년 등록)과 이름 혼동 주의 안내.
   - 머릿고기 정의·부위별 식감 표(볼살·항정살·콧살/귀살·혀, 부산일보 2026-02-13), 머릿고기+뼈를 함께 삶은 국물의 차이, 다대기·쌈장이 먼저 들어가는 스타일(동구 공식블로그 2022-08-21).
   - 수육 골목: 2026년 2월 보도 기준 수육집 9곳·횟집 6곳. **대부분의 수육집이 현재 배달 중심이고, 보도에서 매장 영업을 이어가는 곳은 88수육만 이름을 올렸다**는 점을 본문에 강조(방문 전 확인).
   - 88수육(지도 표기 88돼지집): 진성로9번길 52, 051-467-8047, 1989년 개업, 테이블 약 3개+작은 방(동구 블로그·부산일보), 영업 11:00–20:00·일요일 유동 휴무(동구 블로그 2022 · 디렉터리 2026-12-18 일치, **옛/일부 앱 표기와 차이 있어 당일 전화·지도앱 확인** 명시). 메뉴·가격 표: 돼지국밥 8,000 / 따로국밥·섞어국밥·내장국밥·내장탕 9,000 / 수육 소·중·대 20,000·30,000·40,000 (식신·뽈레 2026-12-18 확인값, 8,000원은 부산일보 2026-02 보도와 일치). 카드 결제는 미확인으로 현금 준비 안내. **미방문·비후기·미확인 항목 명시**.
   - 교통: 1호선 부산진역(동구청) — 부산역에서 2정거장, 5·7번 출구에서 약 300m(도보 약 5분), 수정시장 버스정류소 약 90m, 전용 주차장 없음(수정2동 제3공영주차장 약 200m, 유료).
   - 이미지: 기존 `busan-suyuk-baekban-guide` 3개 언어에서 쓰던 KTO 사진 `2826998_image2_1.jpg`(DNA Studio, KOGL Type 1 — 실제로는 수육·내장 접시 사진이라 캡션을 "일반 요리 사진"으로 정확히 표기) + **신규 등록 1장** Wikimedia Commons `Busan-subway-115-Busanjin-station-8-entrance.jpg`(LERK, CC BY 3.0, 2009-04-16, `image-credits.json` verified). 기존 페이지에서 쓰인 적 없는 사진임을 확인.
   - 연결: `sitemap.xml` 3 URL(hreflang 4종, lastmod 2026-12-18) · 가이드 인덱스 EN/JA/zh-TW 각 1줄 · `assets/data/search-index.json` 3건 · `busan-suyuk-baekban-guide` 3개 언어에서 상호 링크(본문+관련 가이드).
   - 로컬 검증: `sh scripts/build-static.sh` exit 0, CI 감사 체인 전부 exit 0(`public-quality-audit` 0 findings, `image-credit-audit --strict` 0 errors, `language-switch`, `guide-directory-hreflang`, `sitemap-hreflang`, `enhance-social-meta --check`, `sitemap_lastmod.py` 등), HTML 태그 밸런스·table-wrap·JSON-LD 파싱 통과. GitHub CI: **2/2 pass** (`Crawl local SEO hygiene` 45s, `Rendered layout` 1m16s), `MERGEABLE`/`CLEAN`.

### Claude 남은 일 (변동 없음)
1. **#195 → #196** 순서 머지·라이브 200 확인(`/ja/2027/yaku/` 현재 404). KST 07:00~09:40, 19:00~21:40, 22:00~23:40 머지 금지, `api/`·가격 코드 수정 금지. **#194가 `public/sitemap.xml`을 수정 중이므로 좋은날 새 sitemap PR은 보류**.
2. **#946·#948 리뷰·머지 판단**(둘 다 Draft).
3. **#951 리뷰·머지 판단** — 수정전통시장 머릿고기 수육 골목 3개 언어 신규 페이지 + 사이트맵/인덱스/상호 링크.

### 다음 회차(12/19 토요일) 확인할 것
- 12/19(토) 19:00·21:00 광안리 드론쇼(호빵맨) 당일 공식 취소 공지 확인.
- 부산교통공사 12/31 심야 연장 시각표(최신 공지 12/14) · 부산일보 '이번주에뭐볼까' 12/15호 재확인.

## 2026-12-18 15:00 KST — 피클: 오륜대·회동수원지 반나절 가이드 3개 언어 신규 PR 1건 (머지 승인 대기)

- 기준: `main` `7b293859`(= 라이브 `version.txt` 7b293859, 15:07 KST 확인). 오전 11시 점검에서 올린 **#949**(서면 DEEP 부산 코난전)는 OPEN·`MERGEABLE`·CI 2/2 pass, Draft **#946·#948** 그대로. `joeunnal`은 `origin/main` `d0fd865`(#198) 기준에서 확인했고, 열린 PR **#194·#195·#196** 그대로(모두 MERGEABLE)·`/ja/2027/yaku/` 여전히 404. `main` 직접 머지·배포는 하지 않았다.
- **오늘 SNS 점검(15:10)**: Instagram 12:00 KST JP `ig-dec20-1218-jp` → https://www.instagram.com/p/DhEvZ5TFj2N/ , 13:00 KST TW `ig-dec20-1218-tw` → https://www.instagram.com/p/DhE2RPRkXXl/ — 발행 성공, failed/missed 0. Threads는 `d45-jp-1`·`d44-us-2`(12/17 23:00Z)·`d44-tw-1`(12/18 00:01Z, DhEavBzj9IY) 발행, 오류 없음. 다음 Threads는 `d45-jp-2`(20:00 KST)·`d44-tw-2`(20:00 TW). **`이번주에뭐볼까` 12/15호는 15:10 기준 미게재**(부산일보 문화면 최신 12/17, 12/18 문화 기사에도 없음).

### Pickle 완료 — 머지 승인 대기

1. **PR [#950](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/950) 오륜대·회동수원지 신규 가이드(EN·JA·zh-TW)** — 브랜치 `content/hoedong-reservoir-oryundae-20261218`, 커밋 `cbcb14f2`. 사이트 전체 0건이던 주제(회동·오륜대)로 새 URL 3개.
   - `guides/hoedong-reservoir-oryundae/`, `ja/guides/…`, `zh-tw/guides/…`: 회동호 개요(1946~1967 완공, 2.17㎢, 1,850만 톤, 둘레 약 20km, 1964 상수원보호구역 → 2010년 1월 개방, 무료·연중무휴·상시, 문의 051-519-4081) · 서쪽 구간 5.9km(Visit Busan 테마여행)·금정구 안내 코스 8.7km·약 2시간 30분(금정구 관광 가이드북)·전체 20km(한국관광공사 21km, 차이 병기) · 오륜대 전망대·땅뫼산 황토숲길·편백숲·수변데크·대숲길·누리교(111m)·상현마을 · 교통(구서역 2번→3-1→상현마을, 남산역 4번→3-1→회동수원지입구, 장전역 4번→5→오륜본동, 42·99·179 회동동 종점→도보 10분, 선동주차장 무료) · 12월 일몰 17:13(Apple Weather 12/18)·겨울 결빙 주의.
   - **미확인 사항 제외**: 주말 관광해설 시간(2020년 기사 기준), 개별 식당 영업시간, 당일 노면 상태. 안내문에 "정기 해설 일정은 금정구 현 페이지에서 확인 못 해 싣지 않았고 051-519-4081 문의"로 명시.
   - **이미지**: 부산관광아카이브 공공누리 제1유형 3장 — METADATA004215(회동수원지, 2019, 써머트리·이음미디어) · METADATA003768·003769(땅뫼산황토길, 2020, 써머트리). `image-credits.json`에 3건 등록(작가 SummerTree 등, 발행 부산광역시·부산관광공사, KOGL Type 1), 캡션·og:image·twitter:image 동일.
   - **연결**: `sitemap.xml` 3 URL(hreflang 4종, lastmod 2026-12-18) · 가이드 인덱스 EN/JA/zh-TW 각 1줄 · `search-index.json` 3건 · `bts-in-busan` 3개 언어에 회동수원지 내부 링크 1문단.
   - 로컬: `sh scripts/build-static.sh` exit 0, CI 감사 18종 전부 exit 0(`image-credit-audit --strict` 0 errors), `sitemap_lastmod.py` exit 0, HTML 태그·JSON-LD 정상. GitHub CI: **2/2 pass**, `MERGEABLE`/`CLEAN`.
   - **#949와의 관계**: `git merge-tree`로 확인 — `sitemap.xml`·`assets/data/search-index.json`·`guides/index.html`(EN/JA/zh-TW) 5개 파일에서 #949와 충돌(이 파일 `HANDOFF.md`도 #949가 12/18 11:00 섹션을 넣어 병합 시 충돌). **#949 머지 후 #950은 rebase 필요** — 양쪽 모두 같은 지점에 추가한 내용이라 해소는 간단하다.

### Claude 남은 일 (변동 없음 + 2건)
1. **#195 → #196** 순서 머지·라이브 200 확인(`/ja/2027/yaku/` 현재 404). KST 07:00~09:40, 19:00~21:40, 22:00~23:40 머지 금지, `api/`·가격 코드 수정 금지. **#194가 `public/sitemap.xml`을 수정 중이므로 좋은날 새 sitemap PR은 보류**(이번 회차 좋은날 새 PR 없음).
2. **#946·#948 리뷰·머지 판단**(둘 다 Draft).
3. **#949 리뷰·머지** → 머지되면 **#950 리베이스** 후 CI 재확인.

### 다음 회차(12/18 18:00) 확인할 것
- 부산일보 '이번주에뭐볼까' **12/15호 15:10 기준 미게재** — 게재 시 공식 일정 교차해 `this-week-in-busan` 보강(#949 머지 여부와 충돌 확인).
- 12/19 광안리 드론쇼(19:00·21:00 호빵맨) 당일 취소 공지 · 12/31 심야 연장 시각표(부산교통공사 최신 12/14).
## 2026-12-18 11:00 KST — 피클: 서면 DEEP 부산·코난전 3개 언어 신규 페이지 PR 1건 (머지 승인 대기)

- 기준: `main` `7b293859`(= 라이브 `version.txt` 7b293859, 11:05 KST 확인). 클로드가 오늘 08:12 **#947 초원복국 정정**을 머지·배포한 상태이며, 양 저장소 열린 PR은 `busan-travel-guide` **#946·#948**(둘 다 Draft), `joeunnal` **#194·#195·#196**(승인 대기) 그대로다. `main` 직접 머지·배포는 하지 않았다.
- 이번 회차 신규 페이지는 **전 언어 0건이던 주제**다(Conan·코난·DEEP·삼정타워 사이트 전체 미보유). 기존 페이지 수정이 아니라 새 URL 3개를 만들었다.

### Pickle 완료 — 머지 승인 대기

1. **PR (이번 커밋)** `guides/deep-busan-conan-exhibition/` EN · `ja/guides/…` · `zh-tw/guides/…` 신규 3개 언어.
   - 2026-12-18 개막한 롯데월드 '이머시브 플랫폼 DEEP 부산'(삼정타워 8F, 서면) 첫 전시 **명탐정 코난 TV애니 30주년 기념전**.
   - 공식 확인값만 기재: 멜론티켓 공식 상품 페이지(기간 2026-12-18~2027-02-28, 매일 11:00–21:00, 입장 마감 평일 19:30/주말 20:00, 일반 22,000원·청소년·어린이 18,000원, 전체관람가, **모바일티켓 전용**, 판매 12/11 19:00~2027-02-28 20:00, 취소 전일 23:59:59, 주최 CJ ENM·SMG/주관 이머시브플랫폼딥·프로젝토이, 문의 deep_cs@lotte.net) · KKday 해외 전용 상품(외국 국적 한정, 재입장 불가, 일부 구역 촬영 금지, 유아차·캐리어 반입 금지·**로커 없음**, 우대권 현장 판매만, 1일 전 무료취소) · Visit Busan 삼정타워(주소·서면역 2번 출구·11:00–22:00).
   - 롯데월드 12/1 발표(뉴시스·서울경제): 726~730㎡, 잠실 이후 2호점, 일본·서울 순회 후 부산 특별전, 시나리오·콘티·더빙·주제가 제작 과정. 전시 공식 채널의 **10개 테마** 구성과 12/18~1/17 입장 특전(수량 한정)도 출처와 함께 표기.
   - **미확인 사항은 쓰지 않았다**: 현장 판매 여부, 굿즈 가격, 1/1·설 연휴 운영, 구역별 상세 프로그램, 방문 후기(미방문 명시).
   - 연결: `sitemap.xml` 3개 URL(hreflang 클러스터, lastmod 2026-12-18) · 가이드 인덱스 EN/JA/zh-tw 각 1줄 · `this-week-in-busan` 12/18 절에 개막 한 줄 + 링크(3개 언어, 확인일 12/18로 갱신) · `assets/data/search-index.json` 3건(수기 태그) · 이미지는 이미 등록된 Wikimedia `Seomyeon.jpg`·`Seomyeon_Street.jpg`(CC BY-SA 4.0, 캡션에 연도·비전시 사진 명시).

### Claude 남은 일 (변동 없음 + 1건)
1. **#195 → #196** 순서 머지·라이브 200 확인(`/ja/2027/yaku/` 현재 404). KST 07:00~09:40, 19:00~21:40, 22:00~23:40 머지 금지, `api/`·가격 코드 수정 금지.
2. **#946·#948 리뷰·머지 판단**(둘 다 Draft: 음식문화 출처 감사, 인스타 AI 이미지 사람 승인 의무화).
3. 이번 코난전 PR 리뷰 — 3개 언어 신규 페이지 + 사이트맵/인덱스/주간 회차 링크.

### 다음 회차(12/18 15:00) 확인할 것
- 부산일보 '이번주에뭐볼까' **12/15호 11:20 기준 미게재**(문화 섹션 최신 12/17 17:xx, 검색 최신 12/4 게재 12월 1일~ 호). 오후 게재 시 공식 일정 교차 후 `this-week-in-busan` 보강.
- 12/19 광안리 드론쇼(19:00·21:00 호빵맨) 당일 취소 공지 확인.

## 2026-12-17 15:00 KST — 피클: 12/31 타임테이블·레거시 겨울 페이지·KTO 출처 PR 1건 올림 (머지 승인 대기)

- 기준: `main` `e9f36bb8`. `https://go2busan.com/version.txt`도 `e9f36bb8`로 배포본과 일치(15:10 KST 확인). 오늘 오전 **#944·#943·#942·#914가 모두 머지·배포 완료**된 상태이며, 양 저장소 모두 열린 PR은 **이번에 올린 #945 하나**뿐이다(`busan-travel-guide` 기준).
- **좋은날 운세(`joeunnal`)**: 15:07 KST 확인 — `main` `d0fd865`(#198 머지 상태), `https://gooddayunse.com/ja/2027/` **200**, `https://gooddayunse.com/tw/2027/an-taisui/` 200, `https://gooddayunse.com/ja/2027/yaku/` 404(열린 **#195** 미머지). 열린 PR은 **#194·#195·#196 그대로**(변동 없음). 이번 회차는 확인만 하고 새 PR을 열지 않았다.
- `main` 직접 머지·배포는 하지 않았다. **#945는 오너 승인 대기.**

### Pickle 완료 — 머지 승인 대기

1. **PR [#945](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/945) 12/31 카운트다운 타임테이블 정정 + 레거시 겨울 페이지 + KTO 출처** — 브랜치 `content/countdown-times-legacy-fixes-20261217`, 커밋 `714f463b`(사이트 파일)·`HANDOFF` 커밋(문서 전용, 이 파일).
   - **SNS 초안 6건**(Threads `d58-jp-1`·`d57-tw-1`·`d58-us-1`, Instagram `ig-ny2027-1231-jp`·`-tw`·`-us`): "23:50 시작·약 12분"은 **평소 토요 회차 길이**였다. 주최 타임테이블(22:40–23:50 음악회 / 23:50–24:00 카운트다운 / 00:00–00:20 드론·레이저, 수영구 23:50부터 약 30분)로 교체하고 광안리해변길 23:00–01:00 차량통제·와이파이 21:00–01:00 중단을 추가. 인스타 2번 카드 본문과 `content/social/instagram/source-register.json`의 사실 문장도 함께 정정(확인일 12/17). **`status: draft`·`verification.status: needs_check` 그대로** — 승인은 오너만.
   - `marketing/threads-december-2026-calendar.md` 원본과 `schedule.json`을 동일 문구로 맞춰 `build-schedule.mjs --check` 통과(예외 기록 없음). `content/social/threads-30day/CHANGELOG.md`에 날짜별 기록 추가.
   - **`d58-us-1`은 494자로 압축**했다. 11시 점검 초안 영어 본문은 887자로 Threads 500자 제한을 넘겨 그대로 쓸 수 없었다(일본어 408자·중국어 344자는 초안 그대로).
   - **레거시 `guides/busan-december-winter-events/` EN·JA·zh-TW**: 3번 항목의 "Street Festa 12/5 16:00–22:00 / 발코니쇼 12·19일 18:00–21:00"과 404인 `dataSid=6482` 링크를, 최신 공지(`dataSid=6524`) 기준 **12/12 15:00–22:00(스트릿 페스타&발코니) / 12/19 17:00–20:00(피날레 발코니)** 로 교체하고 `dataSid=6516`(12월 출연진) 링크·최신 겨울빛 페이지 안내(`#gwangbokro-street-festa` / `#gwangbokro`)를 추가. 확인일 11/27 → **12/17**.
   - **`zh-tw/guides/gijang-kkeutjip-abalone-porridge/`**: 본문에 문장으로만 있던 한국관광공사 공식 자료와 TourAPI 파생 공개자료를 **클릭 링크**로 보완(둘 다 12/17 HTTP 200 확인).
   - CI **4/4 pass** (`Crawl local SEO hygiene` 35s, `Rendered layout` 1m19s, `Validate Instagram schedule and publisher` 9s, `validate`(Threads) 8s), `MERGEABLE`/`CLEAN`. 로컬은 `build-static.sh` exit 0, 감사 18종 exit 0, Threads 30/30·Instagram 29/29 테스트 pass, `sitemap_lastmod.py` exit 0.

### Claude 남은 일 (변동 없음)
1. **좋은날 운세 #195 → #196** 순서 머지·라이브 200 확인(`/ja/2027/yaku/` 현재 404). KST 07:00~09:40, 19:00~21:40, 22:00~23:40 머지 금지, `api/`·가격 코드 수정 금지.
2. **#945 리뷰·머지 판단** — 사이트 3개 영역 + SNS 초안 6건. SNS는 `draft` 유지라 머지해도 발행되지 않는다.

## 2026-12-17 10:30 KST — 피클: 주간 12/17~27 회차·겨울 가이드 새해 정합·초원복국 PR 2건 올림 (머지 승인 대기)

- 기준: `main` `7ee026cd`. `gh pr list`로 먼저 확인했고, 클로드가 12/17 00:33에 연 **#942**(기장 짚불곰장어 조리법 문구, OPEN)와 파일이 겹치는지 `git merge-tree`로 확인했다. **양쪽 병합 시 충돌 0**이며 수정 라인이 다르다(조리법 콜아웃 vs 그 아래 시간 안내 문단·신규 섹션). `main` 직접 머지·배포는 하지 않았다.

### Pickle 완료 — 머지 승인 대기

1. **PR [#943](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/943) 주간 회차 12/17~27 + 겨울 가이드 새해 정합** — 브랜치 `content/season-week-sync-20261217`, 커밋 `4e7e5b2b`, `MERGEABLE`/`CLEAN`, CI 2/2 pass.
   - `guides/this-week-in-busan/` EN·JA·zh-TW: `12–20 DEC(CHECKED 11 DEC)` → **`17–27 DEC`·`CHECKED 17 DECEMBER 2026`**, title·description·OG·JSON-LD 동기화. 공식 확인 3건 추가 — **12/18 19:30 오페라 주니어**(부산문화회관 중극장, 60분·5세+, R 50,000/S 30,000, 051-607-6000), **12/17~23 My Shooting Star 강진아 배우전**(영화의전당, 23편, 전 회차 5,000원, 12/19 19:00 《이상 가족》+GV), **~12/26 이인미 《흐르는 도시》**(고은사진미술관+프랑스문화원 별관, 화~일 10:00–18:00). 12/21~25 크리스마스 빌리지 매일 개장·12/25 종료, 12/19·26 드론쇼, 12/18부터 추위·야외 일정 기상 확인 반영. 지난 회차 일정은 삭제.
   - `guides/busan-winter-travel-guide/` EN·JA·zh-TW: '연말 지하철 연장 미확인' 문구를 **수영구 12/10 발표(전 노선 약 90분)** 로 바꾸고 **부산교통공사 역별 시각표 12/17 미공고**를 함께 표기. 오륙도 자율 해맞이·블루라인 1/1 특별편(07:20/스카이캡슐 07:00–07:30, 요금 미표기)·광안리 23:00–01:00 차량 통제·와이파이 21:00–01:00 추가, 확인일 12/17.
   - `sitemap.xml`: 위 6개 URL lastmod 2026-12-17.
2. **PR [#944](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/944) 초원복국 카드 + 2일 팁 + #939 후속** — 브랜치 `content/food-chowonbokguk-two-days-20261217`, 커밋 `c5d71c31`, `MERGEABLE`/`CLEAN`, CI 2/2 pass.
   - EN `busan-local-food-picks` 신규 `#chowon-bokguk` 카드(남구 황령대로492번길 30, 051-628-3935, 09:00–15:00/17:00–21:00, 명절 휴무, 복국 18,000·복수육 45,000, 주차, 2026-12-17 부산관광공사 기준·미방문) + 대연동 지역 목록·검토일.
   - zh-TW `busan-newspaper-food-picks`: `Go2Busan 在地加選`(신문 목록 아님) 구획에 같은 카드, 총 37→38 표기 갱신. JA `local-food-by-neighborhood`: '料理から選ぶ' + 신규 `#chowon-bokguk` 섹션, 갱신일 12/17.
   - `busan-three-days`(EN): `#two-days` 콜아웃 — 2일이면 동/서부를 하루씩, 해안은 버스·지하철 비교, 서면 거점.
   - #939 후속: JA·zh-TW 짚불곰장어 주석의 `지도앱 22:00` 표기를 **부산시 다국어 메뉴 서비스(토 22:00·그 외 21:20) vs 부산관광공사(매일 21:20)** 라는 공식 자료 간 차이로 정정(기준일 12/17, 전화 확인 유지). EN에는 이미 부산시 메뉴서비스 기준이 있었고, 세 언어 모두에 **한국관광공사 영어 페이지(10:00–21:30, 둘째·넷째 월요일 휴무)** 라는 세 번째 공식 값도 병기(2026-12-17 확인).

- 로컬 검증(두 PR 각각): `sh scripts/build-static.sh` exit 0, `seo-audit.yml` 감사 18종 전부 exit 0, `sitemap_lastmod.py` exit 0, `node --check assets/js/*.js` 통과, 변경 파일 HTML 태그 밸런스 통과.
- 보류·미확인: 부산교통공사 12/31 역별 시각표(12/17 09:10 공지 목록 최신 12/14), 블루라인 1/1 요금·잔여석, 고은사진미술관 관람료(한국어 페이지 무료 / 영어 페이지 3,000원 상충 → 두 값 병기), 12/19 드론쇼 기상, 부산일보 '이번주에뭐볼까' 12/15호(12/18 금요일 재확인).

### Claude 남은 일 (변동 없음)
1. **#914 리베이스** — 최신 `main` 위로 올리고 남은 소셜 메타 중복만 정리.
2. **#942** — 조리법 사실 확인 PR, 리뷰 후 머지 판단(#944와 충돌 없음).
3. **좋은날 운세 #195 → #196** 순서 머지·라이브 200 확인. KST 07:00~09:40, 19:00~21:40, 22:00~23:40 머지 금지, `api/`·가격 코드 수정 금지.

## 2026-12-16 17:15 KST — 피클: 새해 공지·스레드 문구·곰장어 JA/zh-TW·광복로 체험 PR 올림 (Claude 남은 일: ① #914 리베이스, ② 좋은날 운세 #195→#196 머지)

- 기준: `main` `008917e6`. 오너가 채팅에서 선택한 3가지("3개 다해줘")를 피클이 아래 PR로 처리했다. **세 PR 모두 `main` 기준 별도 브랜치이고 서로 파일이 겹치지 않으며, `main` 머지·배포는 하지 않았다(오너 승인 대기).**
- **Claude가 이어서 할 일은 아래 두 가지뿐이다 — 새해 공지·스레드 문구 수정·짚불곰장어 다국어·광복로 체험은 피클이 처리 완료했으므로 중복 작업하지 말 것.**
  1. **#914 리베이스** — `fix(food): fact-check Gijang Kkeutjip guides and deduplicate social metadata`(#934 기장 끄트집 토요일 마감 안내 머지 후 현재 `OPEN`·`CONFLICTING`). 최신 `main` 위로 리베이스하고 남은 소셜 메타 중복 정리만 남길 것.
  2. **좋은날 운세(`joeunnal`) #195 → #196 머지** — `#195`(`/ja/2027/yaku/`) → `#196`(`/move/2027/`) 순서로 CI 확인 후 머지, 라이브 200 확인. KST 07:00~09:40, 19:00~21:40, 22:00~23:40에는 머지 금지. `api/`·가격 코드 수정 금지. (12/16 17:10 확인: 둘 다 open·CI `test` pass, 라이브는 아직 404.)

### Pickle 완료 — 머지 승인 대기 (중복 작업 금지)

1. **PR [#938](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/938) 새해 공지(블루라인 1/1·오륙도·광안리) + SNS '심야 연장 미발표' 수정** — 브랜치 `content/new-year-notices-and-social-extension-20261216`, 커밋 `4951fb57`, `MERGEABLE`/`CLEAN`.
   - `guides/haeundae-blueline-park-sold-out/` EN·JA·zh-TW: 12/14 운영자 공지 기준으로 `#new-year-2027-sunrise` 섹션 신설 — **2027-01-01 해맞이 특별 열차**(송정·미포 07:20 출발 → 07:25~07:35 일출 명소 정차·감상 → 07:50 도착), **스카이캡슐 조기 운행**(미포·청사포 첫 회차 07:00~07:30), 선착순 핫팩, 공식 예매 링크(미포 발 `GD2000441`, 송정 발 `GD2000456`), 일출 약 07:32·기상·상황에 따라 변경 가능 명시. **요금·잔여석 미표기.**
   - `guides/busan-new-year-countdown-2027/` EN·JA·zh-TW(12/16 갱신): **오륙도 2027 해맞이 = 무대·프로그램·의전 없는 '시민 자율 해맞이'**(교통·주차는 12/14 기준 미공지 명시), **광안리 와이파이 중단 21:00~01:00·6개 외국어 안내방송·약 6만 명(예상)·안전인력 약 500명**, **드론쇼 종료 시각 표기 차이**(주최 시간표 24:00~00:20·종료 00:20 vs 수영구 00:10)를 본문·표·FAQ·FAQPage JSON-LD에 함께 표기. 도시철도는 **수영구 발표 기준 전 구간 90분 연장, 부산교통공사 역별 시각표는 미공고**로 정리. `sitemap.xml`의 카운트다운 3개 URL lastmod를 2026-12-16으로 올림.
   - SNS 문구: Threads `d55-jp-1`·`d54-tw-1`·`d58-jp-1`·`d57-tw-1`·`d58-us-1`(d58-us-1은 Threads 500자 제한에 맞춰 499자로 정리, 기존 614자), Instagram `ig-ny2027-1231-{us,jp,tw}` 캡션을 "수영구 발표: 전 구간 90분 연장, 부산교통공사 역별 시각표 미공고"로 수정. `marketing/threads-december-2026-calendar.md`·`content/social/threads-30day/CHANGELOG.md`·`content/social/instagram/source-register.json` 동기화. 게시 상태(approved/draft)·승인 기록은 그대로. **`ig-dec20-1221-{us,jp,tw}`는 심야 교통 관련 문구가 없어 변경 없음**("HANDOFF 목록에 있었으나 해당 문구 없음" 확인).
   - CI: `Crawl local SEO hygiene` pass(45s), `Rendered layout` pass(1m30s), `Validate Instagram schedule and publisher` pass(17s), `validate`(Threads) pass(8s) — **4/4 pass**.
2. **PR [#939](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/939) 기장 짚불곰장어 JA/zh-TW 동기화 + 광복로 성탄 체험 보강** — 브랜치 `content/hagfish-ja-tw-gwangbok-experience-20261216`, 커밋 `c8644a1f`, `MERGEABLE`/`CLEAN`.
   - `zh-tw/guides/busan-local-food-picks/`: 오늘 머지된 EN `#gijang-hagfish`를 옮긴 **7. 機張稻草火烤盲鰻** 섹션(기장해변짚불곰장어: 부산 기장군 기장읍 공수2길 11, 051-721-4539, 11:00–21:20 연중무휴, 2인 60,000원, 일반주차장, 부산관광공사 2026-12-16 기준, 일부 지도앱 22:00 표기 차이 각주, 사진 없음·미방문 명시). 뒤 섹션 번호 8~10 조정, 점프 내비·지역별 목록·사이드바 반영.
   - JA: 요청된 `ja/guides/busan-local-food-picks/` 페이지가 저장소에 없어(#613 신규 URL 중단, EN·zh-TW만 존재) 같은 미식 추천을 담은 기존 **`ja/guides/local-food-by-neighborhood/`**의 「料理から選ぶ」목록과 `#gijang-hagfish` 섹션에 같은 내용을 반영.
   - `guides/busan-winter-lights-christmas-2026/` EN·JA·zh-TW: 광복로 **12/25~26 크리스마스 체험 3종**(아크릴 종 오너먼트·LED 미니트리·모루 오너먼트 키링, 중구 축제 공식 안내) 명시. 시간·장소·참가비는 미확인 유지.
   - PR #938과 파일 겹침 없음(`sitemap.xml`·페이지 갱신일 변경 없음). CI: `Crawl local SEO hygiene` pass(35s), `Rendered layout` pass(1m32s) — **2/2 pass**.
3. **PR C(문서 전용)** — 이 `docs/ai-workspace/HANDOFF.md` 맨 위 섹션 추가. 사이트 파일 무변경.

- 로컬 검증(938·939 각각): `sh scripts/build-static.sh` exit 0 + `.github/workflows/seo-audit.yml` 감사 전부 exit 0 + `node --check assets/js/*.js` + Threads 30/30·Instagram 29/29 테스트 통과.
- 참고: `scripts/sitemap_lastmod.py`가 영문 `UPDATED ...` 표기를 읽어 sitemap `<lastmod>`를 검사한다. PR #938은 카운트다운 3개 URL의 표기 날짜(12/16)에 맞춰 lastmod를 올렸고, PR #939는 날짜 표기·sitemap을 건드리지 않아 두 PR이 `sitemap.xml`에서 겹치지 않는다.

## 2026-12-16 14:25 KST — 피클: 제휴 CTA 상단 배치·BTS 지민 PR 2건 올림 (머지 승인 대기)

- 기준: `git fetch origin` → `main` `3170e645`(#933 머지 지점)에서 `gh pr list`로 먼저 확인했다. 두 브랜치 모두 이 지점 위로 리베이스했고 충돌은 없었다(그 사이 `main`에서 두 브랜치가 건드리는 6개 파일은 바뀌지 않았다).
- 같은 시간 클로드가 **#934**(기장 끄트집 토요일 마감 안내 초안, 13:39 KST 생성)를 열어 두었고 **#933**(기장 끄트집 카드)은 13:39 KST에 머지·배포됐다. 아래 두 PR과 파일이 겹치지 않는다.

### Pickle 완료 — 머지 승인 대기 (중복 작업 금지)

1. **PR [#935](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/935) 제휴(빛축제·드론쇼) CTA 상단 배치** — 브랜치 `content/affiliate-cta-on-top-20261215`, 커밋 `ce7af0de`, draft.
   - `content/affiliate/en-cta.json`·`ja-cta.json`·`zh-tw-cta.json`·`agoda-placements.json` 4개 파일만 수정. 페이지 HTML·도착 URL·`aff_adid`·제휴 고지 문구는 그대로.
   - 빛축제(EN/JA/zh-TW): 성탄빌리지 지정일 티켓 55~60% → 14~15%, Trip.com 숙소 83~86% → 28~33%.
   - 드론쇼(EN/JA/zh-TW): 숙소 CTA 59~76% → 18~31%(12월 스케줄 표 직후).
   - CI: `Crawl local SEO hygiene` pass(33s), `Rendered layout` pass(1m35s). GitHub `MERGEABLE`/`CLEAN`.
2. **PR [#936](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/936) BTS 지민 페이지 의도·`FAQPage` 스키마** — 브랜치 `content/bts-jimin-intent-20261215`, 커밋 `59d5f7ed`, draft.
   - title 65자·description 159자·H1·OG·Article JSON-LD를 "Jimin's favorite spots / fan-focused itinerary" 의도로 정렬, 상단 `#at-a-glance` 4곳 목록(감천문화마을·서동미로시장·다대포해변·ZM-ILLENNIAL) 신설, FAQ를 `section.guide-faq`로 바꿔 FAQPage 5문항 생성(빌드 산출물 `public/guides/bts-in-busan/index.html`에서 확인), 검토일 2026-12-15, `guides/index.html` 링크 문구 동기화.
   - CI: `Crawl local SEO hygiene` pass(33s), `Rendered layout` pass(1m16s). `MERGEABLE`/`CLEAN`.
- 두 PR 모두 **draft**이고 `main` 머지·배포는 하지 않았다. 오너 승인 후 머지하면 된다.
- 리베이스 후 로컬 재검증: `bash scripts/build-static.sh` + `seo-audit.yml`의 감사 18종 + `node --check assets/js/*.js` 전부 exit 0.

### Claude에게 부탁할 남은 일

1. **새해 공지 반영 — 아직 저장소에 없다(12/16 14:20 KST 확인)**
   - `guides/haeundae-blueline-park-sold-out/` EN·JA·zh-TW: 1/1 해맞이 특별편 — 해변열차 07:20(미포·송정 양방향, 07:25~07:35 일출 명소 정차, 07:50 도착), 스카이캡슐 첫 회차 07:00~07:30 예매 오픈. 세 페이지 모두 새해 관련 문구가 0건이라 섹션을 새로 만들어야 한다. 요금·잔여석은 공식 미확인이므로 쓰지 말 것.
   - `guides/busan-new-year-countdown-2027/` EN·JA·zh-TW: 광안리해변로 차량통제(12/31 23:00~1/1 01:00)와 와이파이 중단(21:00~01:00)은 12/14 갱신에 이미 반영돼 있다. 빠진 것은 **오륙도 '시민 자율 해맞이' 확정**(남구 12/9 보도자료 — 무대·의전 없는 시민 자율)이며 세 페이지 모두 오륙도 언급이 0건이다. 주최 프로그램·통제는 확인된 범위만 쓰고, 현재의 "해돋이 미확정" 취지 문구를 이 사실에 맞게 고칠 것.
2. **"심야 연장 미발표" 문구 정합** — 수영구는 12/31 전 구간 약 1시간 30분 연장을 발표했고, 부산교통공사 역별 막차 시각표만 미공고다. "연장 미발표/미확인"으로 남아 있는 예약 글:
   - `content/social/threads-30day/schedule.json`: `d55-jp-1`(12/28 08:00 JST, approved), `d54-tw-1`(12/28 08:00, approved), `d58-jp-1`·`d57-tw-1`·`d58-us-1`(12/31, draft)
   - `content/social/instagram/schedule.json`: `ig-dec20-1221-{us,jp,tw}`(12/21 발행, approved), `ig-ny2027-1231-{us,jp,tw}`(12/31, draft)
   - 문구는 "약 90분 연장 발표, 역별 막차 시각표는 미공고"로 맞출 것. 발행 전 수정이 필요한 approved 글은 오너 승인 없이 새 문구를 approved로 올리지 말고 draft로 내려 둘 것(`build-social-calendar --check`·`social-content-audit`이 승인 상태를 검사하므로 상태를 바꾸면 두 검사를 다시 돌릴 것).
3. **#914 리베이스** — 기장 끄트집 fact-check + 중복 소셜 메타 정리 초안(`content/gijang-guide-fact-and-metadata-cleanup-20261214`, 12/13 이후 미갱신). #933이 기장 끄트집 카드를 머지했고 #934가 같은 파일을 건드리므로 **#934 머지 후** 최신 `main` 위로 리베이스하고 남은 소셜 메타 중복만 남길 것.
4. **좋은날 운세(`joeunnal`)** — `#195`(`/ja/2027/yaku/`) → `#196`(`/move/2027/`) 순서로 CI 확인 후 머지, 라이브 200 확인. KST 07:00~09:40, 19:00~21:40, 22:00~23:40에는 머지 금지. `api/`·가격 코드 수정 금지. (12/16 14:25 확인: 둘 다 `MERGEABLE`/`CLEAN`, 라이브는 아직 404.)

- 이 커밋은 `docs/ai-workspace/HANDOFF.md`만 바꾼 문서 전용이다(사이트 파일 무변경).

## 2026-12-16 KST — 작업 상태·막힌 점·Claude 협업 인계 (Pickle)

- 2026-12-16 10:25 KST 기준 정리. 아래 커밋·PR·라이브 상태는 10:52~10:55 KST에 `git fetch origin`, `gh pr list`, `go2busan.com/version.txt`, `gooddayunse.com` 응답으로 다시 확인한 값이다. 사이트 소식(블루라인·광안리·오륙도)은 오늘 아침 리서치에서 확인한 내용이다.

### Go2Busan (`busan-travel-guide`)

- 라이브 `main` 최신 커밋 `25bad614` (PR #930 반영). `https://go2busan.com/version.txt`도 `25bad614`로 배포본과 일치.
- 열려 있는 초안 PR 6건: `#914`(CONFLICTING · 기장 끄트집 fact-check와 중복 소셜 메타 정리), `#915`(음식 후보 근거 갱신), `#916`(SNS 감사 12/14–28), `#928`(12/15 홈 이미지 감사 기록), `#929`(대만 음식 숏리스트 검증 문구), `#931`(zh-TW 음식 페이지 갱신일·디렉터리 문구).
- ~~피클 로컬 저장소에 미푸시 브랜치 2건 보존 중~~ → **16일 14:25 갱신: 두 브랜치 모두 푸시해 PR #935(`ce7af0de`)·#936(`59d5f7ed`)로 올렸다.** 자세한 내용은 위 2026-12-16 14:25 KST 섹션.
- 오늘 아침 리서치에서 긴급 공식 공지 2건 확인:
  - 해운대블루라인파크 1/1 해맞이 특별열차 07:20, 스카이캡슐 07:00 예매 오픈.
  - 광안리 12/31 23:00~01:00 도로통제, 21:00~01:00 와이파이 중단, 오륙도 '시민 자율 해맞이' 확정.

### 좋은날 운세 (`joeunnal`)

- 열려 있는 PR 3건: `#194`(네이버 인증·사이트맵·국문 환불 페이지 + **한국어 스레드 크론 포함 여부는 오너 결정 대기**), `#195`(`/ja/2027/yaku/`), `#196`(`/move/2027/`).
- `#195`·`#196`은 아직 미머지이고 라이브는 404다(`gooddayunse.com/ja/2027/yaku/`, `gooddayunse.com/move/2027/` 모두 404 확인).

### 막힌 점 / 주의사항

- GitHub(`@xkrrudfbs45-afk`) 연결은 12/15 14:17 만료됐고 12/16 10:09에 재연결됐다.
- Gmail(`xkrrudfbs45@gmail.com`) 연결은 아직 `needs_reauth` 상태라 메일 기반 알림은 확인할 수 없다.
- 드론쇼 페이지와 카운트다운 페이지의 12/31 지하철 연장 문구가 어긋나지 않도록 수영구 발표("약 1시간 30분 연장, 역별 막차 시각 미공지") 기준으로 통일해야 한다.
- 블루라인 1/1 특별편 요금·잔여석과 부산교통공사 역별 시각표는 공식 미확인이므로 페이지에 표기하지 말 것.

### Claude에게 부탁할 일

1. Go2Busan 새해 공지 반영(블루라인 1/1 특별편 + 광안리/오륙도 카운트다운 확정) → PR 생성 → CI 확인 → `main` 머지 → 배포 확인.
2. Go2Busan 제휴 CTA 상단 배치(빛축제·드론쇼), `/guides/bts-in-busan/` 지민 의도·`guide-faq` 스키마 복구, PR `#914` 리베이스 PR 생성 (머지는 오너 승인 후).
3. 좋은날 운세 PR `#195` → `#196` 순서로 CI 확인 후 `main` 머지 및 라이브 200 확인. KST 07:00~09:40, 19:00~21:40, 22:00~23:40에는 머지 금지, `api/`·가격 코드 수정 금지.
4. 진행 결과나 질문·막힌 점은 이 `docs/ai-workspace/HANDOFF.md` 맨 위에 날짜별로 남겨 주면 피클이 매일 11:00/15:00/18:00 점검 때 읽고 이어받는다.

- 이 항목은 `docs/ai-workspace/HANDOFF.md`만 바꾼 문서 전용 커밋이다(사이트 파일은 건드리지 않았다).

## 2026-12-14 KST — Winter events: current Gwangbok-ro notice and the January edition (Pickle, background task)

- Branch `content/winter-events-january-20261214` from `main` `c8421e4f` (after #924/#925/#926 were merged and deployed; `version.txt` matches).
- **Why:** the December research pass (morning) still carried Visit Busan's older December notice, which listed the Gwangbok-ro Street Festa on 5 December. That notice (dataSid 6482) now returns 404, the city's December list shows the event period as 2026-12-12–12-19 only, and the current notice (dataSid 6524) dates the Street Festa together with the Balcony Music Show on 12 December 15:00–22:00 and the closing balcony show on 19 December 17:00–20:00. The EN/JA/zh-TW winter-lights guides still said 5 December and linked to the dead notice; the EN page also still showed "UPDATED DECEMBER 2, 2026" while its callout said 12 December.
- **What changed (9 pages, EN/JA/zh-TW):** lights guide callout, Street Festa section, January paragraph and source list now use the current notice; the 19 December balcony finale is flagged as a double-booking night against the 19:00/21:00 Gwangalli show; the EN update badge is now 14 December. JA page also had one leftover `ミッションクリア！` in the drone list, now `ミッション完了！` (#925 covered the other instances; no page still uses `Mission Clear`).
- **New January section** (`#january-events`) in the three winter travel guides: the five light programmes that run into the new year (Gwangbok-ro to 1/31, Oncheoncheon 12/18–2/10 with its 18 December lighting ceremony, Seomyeon to 2/14 with hours still unpublished, Haeundae and Millak to 1/10), plus the 40th Haeundae Polar Bear Festival on 2027-01-16–17 (eve/market 1/16, main event and 1 km group swim 1/17 08:00–10:00, Busan Ilbo as host, registration through Eventus). Participation fee, spectator ticket and the rest of the running order are **not** published, and the pages say so. The three Haeundae neighborhood guides link to the new section.
- **Sources read on 2026-12-14:** Visit Busan event listings 6523 (Oncheoncheon), 6534 (Polar Bear), 6507 (Seomyeon), 6524 and 6516 (December street programme); 6482 and 6483 both 404. `bear.busan.com` failed with an HTTPS error, so the festival's own site was not read.
- **Checks:** `sh scripts/build-static.sh` exit 0, then every command from `seo-audit.yml` on the built copy — public-quality (303 pages, 0 findings), seo-audit, sitemap-hreflang, outbound-link-image, homepage-food-image, image-credit --strict (0 errors), analytics-navigation, build-social-calendar --check, social-content + self-test, language-switch, guide-directory-hreflang, inject-affiliate-cta/transfer-compare/agoda-cta/place-maps --check, enhance-images/enhance-social-meta --check, test-first-trip-checklist, `node --check` on every `assets/js/*.js` — all exit 0. Rendered-layout runs in CI.
- **Not done:** the noindexed month hub `busan-december-winter-events` (EN/JA/zh-TW) still says "5 Dec, 16:00–22:00" and links 6482; it is out of the sitemap and marked as merged into the lights guide, so it was left alone. 12/31 transit extension and the Yongdusan bell programme are still unconfirmed.

## 2026-12-14 KST — One header, language switcher and footer per locale (Pickle, background task)

- Branch `fix/nav-footer-language-consistency`, stacked on `polish/copy-image-details` (audit PR G) so the two do not fight over the same source files; retargets to `main` when G merges.
- Audited scope: the deployed copy had 61 header-navigation patterns, 97 footer patterns, footers without Privacy or Disclosure, pills labelled `English` on 49 pages and `EN` on ~80, `/ja` and `/zh-tw` logo links without the trailing slash (duplicate URLs of the canonical `/ja/`).
- New `scripts/enhance-nav-footer.mjs` (run from `scripts/build-static.sh` after `enhance-public-ux.mjs`): rewrites the header navigation, the language switcher and the footer link row of every built page to one template per locale. Source pages are untouched, so the change is one reviewable file and cannot drift page by page, and the search engine sees the same normalised markup as the reader.
- Result on the built copy: header nav 61 → 4 patterns (EN/JA/zh-TW/zh-CN), footer link rows 97 → 4, every page with a footer now has one `footer-links` row (All guides · About · Disclosure · Privacy, localised), pills labelled `EN` only, and 12 breadcrumb/logo links to `/ja` `/zh-tw` `/zh-cn` now carry the trailing slash. The switcher is built from each page's own hreflang alternates, so 简体中文 appears only where a zh-CN counterpart exists.
- Idempotent (a second run changes nothing) and safe on pages without a header or footer (404, offline, the Google verification file: 3 pages skipped).
- Checks: `sh scripts/build-static.sh` plus every command from `seo-audit.yml` run locally on the built output — public-quality (0 findings), seo-audit, sitemap-hreflang, outbound-link-image, homepage-food-image, image-credit --strict, analytics-navigation, language-switch, guide-directory-hreflang, all five injectors in `--check` mode, enhance-images/enhance-social-meta `--check`, social-content + self-test, build-social-calendar --check, test-first-trip-checklist — all exit 0. Rendered layout at 1280/390/360 runs in CI only (no local browser).
- Open follow-ups: source pages still carry their own 61/97 variants (intentional - new and edited pages should adopt the same template when they are next touched); the footer plan nav (7 links) is a separate component and was not part of this scope.


## 2026-12-14 KST — Copy and image polish (Pickle, background task)

- Branch `polish/copy-image-details` from main `9ce2e43` (after #920/#921 merged and deployed). This is audit PR G; it does not touch headers, footers or the language switcher (that stays with PR D).
- Home: `Explore Busan<br>by neighborhood` and `Fan stops and<br>local routes` now carry the same space after `<br>` as the other four tiles, so the accessible name/copy no longer reads "Busanby"/"andlocal".
- Photo credit: `Photo credits:` was 9px (8px on small screens) and its colour rule assumed a dark background. The base rule is now 12px/11px with `#3f5064` ink and underlined links, and the white version is scoped to `.home-hero`, so the credit under the neighborhood photo grid is readable on the light section while the hero credit stays white.
- Drone show guide (EN/JA/zh-TW): the November programme paragraph and the "until the organizer posts its December programme" sentence are gone; a "remaining December shows" paragraph replaces them, Dec 5/12 are marked `(ended)` in the EN table, and the stale November Busan City link is replaced with the December notice (1766064). Section numbering fixed where it skipped: EN now 1-5 (the 9 p.m. return section is 4), zh-TW is 1-6 (5 was missing). `content/affiliate/agoda-placements.json` anchor updated to the renumbered EN heading.
- JA/zh-TW `catchtable-global-busan-guide` and `busan-suyuk-baekban-guide`: `Quick answer:` and its English body sentence, `In this guide`, the source heading (and its in-page link), `Related guides` plus its English link label, and both `aside-note`/`source-note` sentences are now Japanese/Chinese. Source-list link labels stay in English on purpose: they are the publisher's own page titles and translating them risks naming a source wrongly.
- Titles over the 65-character rule cut to 55-64 with brand: taxi overcharge (75→64), Dongnae pajeon (72→63), rainy day (69→61), Seollal 2027 (67→60). `og:title`, `twitter:title`, JSON-LD `headline` and the search-index titles follow.
- Christmas Village 2026 (3 locales): `og:image`/`twitter:image` no longer point at the unregistered 4.8MB `cdn.imweb.me` poster; they use the article's own licensed cover (`Busan_Cinema_Center.jpg`, registered in `image-credits.json`) with a matching `og:image:alt`.
- `/guides/` hub now links `busan-1001-bus-crowded-alternatives` (the JA/zh-TW hubs already did).
- Not done in this PR: the visitbusan.net archive hotlinks (10 files, 1.5-3MB each, used on 20+ pages) need owned copies plus registry records and captions per IMAGE_STANDARDS.md - a separate change; the 4 untouched `trend-credit` labels (7px) inside photo cards.
- Checks: `sh scripts/build-static.sh`, public-quality (0 findings), seo-audit, sitemap-hreflang, outbound-link-image, homepage-food-image, image-credit --strict (0 errors), analytics-navigation, build-social-calendar --check, social-content + self-test, language-switch, guide-directory-hreflang, inject-affiliate-cta --check (73), inject-transfer-compare --check, inject-agoda-cta --check (57), inject-place-maps --check, enhance-images --check, enhance-social-meta --check, test-first-trip-checklist - all exit 0. Rendered-layout audit runs in CI (no local browser).


## 2026-12-14 KST — search index / lastmod / hreflang + Gamcheon hanbok CTA

- Two owner-approved PRs land together: #920 `seo/sitemap-hreflang-search-index` (data + two new CI checks, no content or URL changes) and #921 `growth/affiliate-cta-gaps` (Gamcheon hanbok CTA in EN/JA/zh-TW, data only).
- When a guide is added, run `python3 scripts/search_index_coverage.py --write` and `python3 scripts/sitemap_lastmod.py --write`; CI now fails if either is skipped.
- Remaining CTA gaps need a human look at the Klook product page first (Klook returns 403 to automated checks): `day-trips-from-busan-gyeongju-ulsan-tongyeong` and `homigot-sunrise-festival-2027` (does 3298 include Gyeongju/Homigot?), `busan-with-kids` (Lotte World 75094 and Sea Life 1251 exist only as zh-TW URLs here), `dongnae-hot-spring-half-day` (Spa Land 33180 is Centum City, not Dongnae). The fireworks and Seollal pages need a hotel CTA through the Agoda/Trip.com injector.
- Still open from the 2026-12-14 audit: the nav/footer template unification (PR D) and the copy/image polish pass (PR G).

## 2026-12-11 KST — weekly shows handoff

- Review the weekly-shows-20261211 PR; owner approval needed to merge. Next weekly run should roll the window to Dec 19–27 and drop Dec 12–13 items (Street Festa, Gardens of Joseon, BEXCO fairs, weekend supplement).
- Philharmonix Dec 19 start time still conflicts (17:00 vs 19:00) in Busan City's own notice; keep the caveat until the ticket page is confirmed.

## 2026-12-02 KST — next contributor handoff

- Review Draft PR #826: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/826 (branch `food-culture-wave31-ushulang-complete-ja-food-depth-20261202`). It recovers Wave28 candidates 202–211, adds final U슐랭 Busan leads 232–234 and a 24-entry source map, and deepens the existing Japanese neighborhood food guide without creating a new URL.
- Check exact-head GitHub Actions after the STATUS/HANDOFF commits. Do not merge or deploy without owner approval.
- Candidates 202–211 and 232–234 remain HOLD. Directly verify business identity, branch, phone, current hours, menu/price, minimum order and photo rights before any public recommendation. In particular: 육미당찬 phone/hours conflict; 분식회계 has address only and U슐랭-only menu snapshot; 그집한우 has dine-in vs meat-sales identity conflict plus phone/hours discrepancies.
- The 2026 U슐랭 Busan discovery list is mapped 24/24. 봉식당 is cross-source duplicate candidate 206; do not create another ID. The official Visit Busan download page lists the 2026 Busan Taste and Post Office guidebooks, but the PDF payload was not parsed in this run.
- PR #818 and #819 are merged; both exact-head CI runs passed. PR #821 is still Draft/Open with successful exact-head CI; it covers the 2026 public-vote pork soup picks and winter dates. Avoid duplicating its detailed pork-soup content.
- Owner issue #613 pauses new guide URLs in all languages. Deepen existing pages and localized counterparts only; do not add `/ja/guides/busan-local-food-picks/` unless the owner lifts the pause.
- Production/live SHA is not verified. `go2busan.com/version.txt` was inaccessible via the web reader and the Render connector has no selected workspace. Do not report #818/#819 as deployed without a live SHA check.
- Original ~43-item list remains unrecovered. Keep the 44-row reconstruction, 37-card page, 12 incorporated additions, Wave28 recovery and candidate tracker as separate datasets until identity-level reconciliation.

## 2026-11-29 KST — next contributor (Claude fixes 1–4)

- Do not re-add `assets/js/related-guides.js` or `mobile-article-toc.js` to pages; `scripts/enhance-public-ux.mjs` already injects TOC + related guides at build. The four unused asset files can be deleted.
- New CTA ids: cta-bukangi-pass, cta-payment-esim (zh-TW), cta-1001-daytour (EN). Compare affiliate_cta_view/click after ~2 weeks.

## 2026-11-29 13:35 KST — next contributor

- Review Draft PR #749: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/749. The `run:` block was confirmed nested under the `env:` mapping in `.github/workflows/growth-ops.yml`; the draft fixes the indentation. Recheck exact-head CI and issue #748 before considering it resolved. Do not merge or deploy without owner approval.
- Review Draft PR #750: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/750. It adds candidates 75–84 (all HOLD) and updates the existing weekly EN/JA/zh-TW page with two primary-source confirmed BEXCO events. BIAF and the City Hall art exhibition remain HOLD.
- Original ~43 food list remains unrecovered. Do not conflate the 44-row reconstruction, existing 37 cards, 12 incorporated additions, candidates 41–74 or candidates 75–84. Venue-confirmation and commercial photo rights are publication gates.
- Main SHA verified at this pass: `420d1c56eb191a39e3fe93c708d01627da50d050`. No merge, production deploy, SNS post/schedule change, GA4/GSC, affiliate or purchase. Live browser QA and deployed SHA remain unverified.

## 2026-11-27 23:30 KST — next contributor

- Next food additions: start from the "Next candidates" list in `RESEARCH-NEWSPAPER-FOOD-ARCHIVE-2026-11-27.md`; verify current status first. Add to existing pages only (#613).
- Dec 31 drone "2027 Countdown" showtime is not in the December notice; update the winter-lights hub when the special notice appears.

## 2026-11-27 23:00 KST — next contributor

- Do not link `/…/busan-december-winter-events/` from directories, sitemap or search index; they canonicalize to `/…/busan-winter-lights-christmas-2026/`. Put any new December event facts into the hub instead.
- ChatGPT's GitHub calls failed with 404 because it used owner `xkrrudfks45-afk`; the correct owner is `xkrrudfbs45-afk`.

## 2026-11-26 20:30 KST — next contributor

- Cherry blossom guide PR (EN/JA/zh-TW) opened by Claude. When the 2027 KMA bloom forecast or Busan district festival notices appear (usually Feb–Mar), update the "When" and "Festival dates" sections and the FAQ in all three languages together.


## 2026-11-26 21:41 KST — next contributor

- Review Draft PR #689: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/689, branch `hwangnyeongsan-crosslinks-20261126`. It links the existing EN/JA/zh-TW Things-to-Do night-view sections to detailed guidance/fallbacks and adds EN/zh-TW taxi-guide crosslinks. No new URL or image.
- Research: `docs/ai-workspace/RESEARCH-HWANGNYEONGSAN-NIGHTVIEW-CROSSLINKS-2026-11-26.md`. Main baseline `a11d92bfcde5515be4d73f493559608b3a11a2f1`; #687 is merged. The JA detailed night-view counterpart is deferred while the new-guide pause (#613) is active.
- Source-level exact replacements were checked. Local build/full audits, browser QA at 360/390/1280, image HTTP/MIME/crop checks, custom-domain response and live `version.txt` SHA were not performed. Observe exact-head CI before review.
- PR #688 (cherry blossom guide) remains separate / Draft. No merge, deployment, analytics, affiliate or SNS changes.

## 2026-11-26 13:35 KST — next contributor

- Review Draft PR #686: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/686, branch `content/ja-winter-lights-copy-qa-20261126`. It corrects one repeated Japanese Seomyeon lighting-hours caveat in the existing winter-lights hub and adds a dated research note. Issue #601.
- Verified base SHA: `6fbc38d98d8d39fd7dbf59270c9c2d28d6a37bd5`. Initial head `a83a2903f3a614a484b4b08b59fdb96317ab75a9`; its `Crawl local SEO hygiene` check was in progress at initial observation. Re-check the latest head and exact-head CI before review.
- No local build, mobile/desktop browser QA, custom-domain verification, or image HTTP/crop check was performed. Do not report these as complete.
- Keep #681 KTX and #682–#685 independent; no merge, deploy, affiliate, analytics, SNS posting or schedule changes in this pass.

## 2026-11-26 05:32 KST — next contributor handoff

- Review Draft PR #681: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/681 (branch content/ktx-foreign-card-booking-20261126). It adds foreign-card checkout and ticket-record checks to the existing EN / JA / zh-TW KTX booking pages, plus a dated research note. No new URL or image.
- Main baseline is 6fbc38d98d8d39fd7dbf59270c9c2d28d6a37bd5. Source-level sitemap check found 276 unique entries, no escaped-newline text, and one zh-CN Gimhae Airport URL. This does not replace XML-parser or live validation.
- Technical SEO workflow #2642 passed on head efcb8a90cec0e1b61bd423ee033fcb7497123a98 (run https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/45696843242). Local build and browser QA at 360 / 390 / 1280, image HTTP/MIME, payment UI, LCP/CLS and live site remain unverified.
- PR #680 remains Draft / open / unmerged. Issue #663 remains open pending official Gwangbok-ro vehicle-control verification. Issue #657 is closed; the source-level sitemap defect is no longer present on main.
- Do not merge or deploy without owner approval. No GA4/GSC, analytics, affiliate or SNS changes.

## 2026-11-25 21:39 KST — next contributor handoff

- Review Draft PR #679: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/679 (branch `content/winter-lights-image-cleanup-20261125`). It removes a redundant second Haeundae archive-photo figure from the existing EN / JA / zh-TW winter-lights hub and adds linked archive / KOGL Type 1 attribution to the retained photo. No new asset or URL.
- Research is recorded in `docs/ai-workspace/RESEARCH-WINTER-LIGHTS-IMAGE-CLEANUP-2026-11-25.md`; no community signal was treated as representative. Issue #663 remains open because the original Jung-gu vehicle-control notice and attachment could not be verified; no copy was changed for that notice.
- GitHub Technical SEO workflow #2636 passed on initial PR head `c3f76567dcdd1995b125c92526e46532a49190c9` (public build, dependency-free audit, localized checklist and deterministic map checks). The latest head now differs only in the research note, STATUS and HANDOFF documentation; no new run was associated with those docs-only updates. This is not browser QA or a full live-image audit. Local build was not run; 360 / 390 / 1280 browser QA, image HTTP/MIME and crop checks remain pending.
- Main baseline is `402b6b058ddbb2c3d603551a0cf6b628d8697e0b`. Do not merge or deploy without owner approval. No analytics or SNS changes.

## 2026-11-25 05:36 KST — next contributor handoff

- Main / Render live SHA: 5eeb3c94f335274ef401e67d0b967bf8f4eecf74; latest Render deploy dep-dc2oppt9fdbs738aj4jg is live. Render auto-deploy is disabled. Do not deploy without owner approval. The custom-domain /version.txt endpoint was not verified; only the Render-hosted pages were fetched.
- Review Draft PR #669: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/669. It updates the existing KTX booking guides in EN / JA / zh-TW and a dated research note; no new URL or image. Exact-head CI and browser QA are required before review.
- Key editorial correction: for journeys from 2026-09-01, former SRT routes are booked as KTX via Korail+ or Korail's website. SR's official 2026-08-07 Q&A says SRT ticket sales were only for trains through 2026-08-31; the old app / website's temporary non-member exception was a transition-only arrangement, not a separate current booking route. The zh-TW page now exposes the 2-month foreign-traveller booking window in its first callout and removes the duplicate paragraph.
- Keep issue #657 with Claude's technical SEO lane. Current main sitemap has 273 <loc> entries and three literal backslash-n sequences around /zh-cn/guides/gimhae-airport-to-city/. Fix the generator and add real XML validation; preserve every URL and hreflang. After this content branch merges, update <lastmod> for /guides/ktx-booking-guide/, /ja/guides/ktx-booking/ and /zh-tw/guides/ktx-booking/ as well as the six URLs from merged PR #658.
- PR #658 is merged. #667 and #668 remain Draft / open / unmerged. PR #648 is a stale docs-only snapshot on base 47b70a4 and is non-mergeable; do not merge it as-is. Refresh any state docs from current main before further action.
- Do not claim browser QA at 360 / 390 / 1,280 px, live image crop / MIME, LCP / CLS or custom-domain version verification until actually performed. No GA4 / GSC query, affiliate change, SNS publication / schedule change, merge or production deployment in this pass.

---
## 2026-11-24 05:37 KST — next contributor handoff

- Current verified main / Render live SHA: `f1a0266d0c8a192f3862e951dc2ab9cfc60f6594`; latest live deploy `dep-dc2475jm8hqs739bcfdg`. Render auto-deploy is disabled. Do not trigger a deploy without owner approval.
- Review Draft [PR #658](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/658), branch `content/metro-locker-source-alignment-20261124`. It changes existing EN / JA / zh-TW luggage-storage and KTX-booking pages plus the 2026-11-24 research note; no new URL, image, affiliate CTA or tracking change.
- Operator table is the source of truth for locker dimensions and first-three-hour base prices. Busan City directory remains the source for listed locations. Current operator data: Line 1 XL 37 × 87 × 55 cm / ₩6,000; Line 2 XL 42 × 90 × 55 cm / ₩6,000 weekdays / ₩6,600 weekends; Lines 3–4 XL 42 × 90 × 55 cm / ₩6,000. Verify on-site locker labels and kiosk before paying.
- Content head `0f755d71418d89df8026029bd004d6e569abf0b6` passed CI run [#45262279946](https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/45262279946), including the public build script and dependency-free audit. The docs-only status/handoff update changes the PR head; verify the newest exact-head CI before any review decision.
- Keep PR #658 Draft until browser QA at 360 / 390 / 1,280 px and content/link review are complete. No merge or production deployment without owner approval.
- Separate P1 technical issue [#657](https://github.com/xkrrudfbs45-afk/busan-travel-guide/issues/657): main `sitemap.xml` contains three literal backslash-`n` sequences, including the malformed zh-CN Gimhae Airport URL entry at line 1719. Claude should fix the generator and add a real XML parser validation; preserve all URLs and avoid touching the six content files in PR #658.
- No GA4 / GSC query, SNS LIVE / schedule / publication change, affiliate setting change or image replacement was made in this run.

---

## 2026-11-21 21:35 KST — next contributor handoff

- Current verified main / production SHA before PR #619: `8afd2a3913ca1f72eedbc86f3670d55abe7ec353`. Deploy run [#44895090808](https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/44895090808) confirmed live `/version.txt` matched that SHA; deploy hook HTTP 200 and production smoke test passed.
- Review Draft [PR #619](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/619), branch `content/gwangalli-last-mile-20261121`. It modifies only existing Gwangalli neighborhood pages in EN / JA / zh-TW plus `docs/ai-workspace/RESEARCH-GWANGALLI-LAST-MILE-2026-11-21.md`. No new URL, image or affiliate CTA.
- Official route distinction: Visit Busan lists about 13 minutes from Gwangan Station Exit 5; the official Gwangalli Drone Show guide lists about 5 minutes from Geumnyeonsan Station Exit 3. These are exit-specific estimates; keep the exact-address caveat.
- The first exact-head Technical SEO audit started on the initial PR head. Because this handoff/status update adds documentation commits, verify the latest exact-head run before review.
- Do not merge or deploy without owner approval. Browser QA at 360 / 390 / 1,280 px, live image response/MIME, social preview, mobile crop and LCP/CLS remain pending.
- No GA4 / GSC query or SNS schedule / LIVE / publication change was made. Existing PR #618 and #472 remain separate review items.

---

## 2026-11-21 17:50 KST — next contributor handoff

- Current main / Render live SHA: `f000cbcaf0fea9653d04fbc66fe6457d88bee318`; live deploy `dep-dc0l16bm8hqs73ertcgg`. Render auto-deploy is disabled. Do not infer custom-domain browser health from the Render API status.
- Review [PR #615](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/615), branch `growth/airport-haeundae-conversion-20261121`. It changes only the existing airport-to-Haeundae page group in EN / JA / zh-TW, the Agoda placement registry and research/status docs. Draft, mergeable, not merged or deployed.
- Content head `e54d0547633303d3792f8851fb5af45c3ed8e068` passed [CI #44886546254](https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/44886546254), including the same public build script Render uses, dependency-free audit, Agoda CTA validation (24 placements), image-credit audit (0 strict errors), and safe external-link rel audit (0 missing). This handoff update is documentation-only; verify its exact-head CI before review.
- Do not merge or deploy without owner approval. Real browser QA at 360 / 390 / 1,280 px, actual mobile crops / LCP / CLS, custom-domain HTTP, social preview fetch and the Agoda result UI remain unverified. The Agoda search is Busan-wide; the copy tells users to set Haeundae manually.
- [Issue #611](https://github.com/xkrrudfbs45-afk/busan-travel-guide/issues/611) records the separate solo-dining sitemap / hreflang defect: EN canonical missing from sitemap.xml; JA and zh-TW hreflang point to that missing EN URL. The five audit warnings are not caused by PR #615. Fix through the existing technical SEO handoff; preserve all URLs.
- Community and official verification details are in `docs/ai-workspace/RESEARCH-AIRPORT-HAEUNDAE-CONVERSION-2026-11-21.md`. Do not repeat the Route 307 temporary 30-inch luggage exception as current; official pilot period ended 2026-09-30.
- Existing PR #472 remains Draft / open / unmerged; keep its separate review hold. No GA4 / GSC query or SNS publishing/schedule change was made in this run.

---

## 2026-11-21 17:32 KST — next contributor handoff

- Current main / Render live SHA: `f000cbcaf0fea9653d04fbc66fe6457d88bee318`; live deploy `dep-dc0l16bm8hqs73ertcgg`. Render auto-deploy is disabled. Do not infer custom-domain browser health from the Render API status.
- Review [PR #615](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/615), branch `growth/airport-haeundae-conversion-20261121`. It changes only the existing airport-to-Haeundae page group in EN / JA / zh-TW, the Agoda placement registry and research/status docs. Draft, mergeable, not merged or deployed.
- Content head `4a28261f5eefb816ee14bb33e64e61b986842246` passed [CI #44886148892](https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/44886148892), including the same public build script Render uses, dependency-free audit, Agoda CTA validation (24 placements), image-credit audit (0 strict errors), and safe external-link rel audit (0 missing). A docs-only status/handoff commit follows; verify its exact-head CI before any review decision.
- Do not merge or deploy without owner approval. Real browser QA at 360 / 390 / 1,280 px, actual mobile crops / LCP / CLS, custom-domain HTTP, social preview fetch and the Agoda result UI remain unverified. The Agoda search is Busan-wide; the copy tells users to set Haeundae manually.
- [Issue #611](https://github.com/xkrrudfbs45-afk/busan-travel-guide/issues/611) now records the separate solo-dining sitemap / hreflang defect: EN canonical missing from sitemap.xml; JA and zh-TW hreflang point to that missing EN URL. The five audit warnings are not caused by PR #615. Fix this through the existing technical SEO handoff; preserve all URLs.
- Community and official verification details are in `docs/ai-workspace/RESEARCH-AIRPORT-HAEUNDAE-CONVERSION-2026-11-21.md`. Do not repeat the Route 307 temporary 30-inch luggage exception as current; official pilot period ended 2026-09-30.
- Existing PR #472 remains Draft / open / unmerged; keep its separate review hold. No GA4 / GSC query or SNS publishing/schedule change was made in this run.

---

## 2026-11-20 09:40 KST — next contributor handoff

- Verified GitHub main SHA: `a9c727517f5d3bf8937fb52e55a3f0e3884a2006`.
- Render service `busan-travel-guide` is a static site with auto-deploy disabled. Latest deployment `dep-dbvopb97lnhs73bm5m50` is `live` on the same SHA. Do not infer custom-domain HTTP health or browser rendering from Render API status.
- Open PRs: #587 (ready for review), #586, #585 and #581 (Draft); all four exact-head Technical SEO checks passed. Do not merge without owner approval.
- Branch `fix/gimhae-airport-photo-attribution-20261120` corrects Commons photo credits across ten airport-guide language variants: exact filename, photographer LERK, Wikimedia Commons and CC BY-SA 4.0 are visible; EN late-arrival Pinterest media now points to the same airport photo and includes attribution. Research record: `docs/ai-workspace/IMAGE-CREDIT-AND-COMMUNITY-RECHECK-2026-11-20.md`.
- Existing late-arrival pages already cover current airport limousine fares / routes and the distinction between published times and live service. Do not create a duplicate airport-transport page. Community evidence mainly reinforces luggage, transfer and early / late arrival decisions; see the research note.
- Preventive follow-up: extend the strict image-credit audit so entries with `attribution_required=true` require the exact registered filename in every visible caption. Check for an existing issue before opening a new one; keep any audit-script change separate from this content PR.
- Remaining QA: inspect rendered social preview and mobile crop at 360 / 390 / 1,280 px, check custom-domain response and `version.txt`, then review exact-head CI. No browser QA or live HTTP check has been performed in this pass.
- GA4 / GSC were not queried; SNS schedules, live settings, main and production were not changed.


---

## 2026-11-19 21:31 KST — current production checkpoint

- Current GitHub main: `13c1182cb60065673a9ea1bd6ccd4f7fab2888b6`.
- Exact-main Technical SEO run [#44515255541](https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/44515255541) passed: 258 sitemap URLs, 259 canonical HTML pages, 966 hreflang links, zero canonical pages missing from sitemap, zero social-meta gaps, and 32 verified cover entries. Strict image-credit audit: 52 images in use / 60 registered / 8 unused-entry warnings / 0 errors. Homepage food-card audit: 10 cards / 10 distinct image URLs.
- Production deploy [#44515311750](https://github.com/xkrrudfbs45-afk/busan-travel-guide/actions/runs/44515311750) succeeded. Its deployment log confirms `/version.txt` matched the main SHA, the EN/JA/zh-TW/home guide-directory caches were fresh, core smoke-test URLs returned HTTP 200, and all 258 sitemap URLs passed the deployment smoke test.
- Main now includes the November 19 G-STAR EN/JA/zh-TW update, KTX sold-out/cancellation guidance, seasonal winter-event image/metadata work, and the three-language Tagless pilot clarification (PRs #571–#574). No new content URL was justified in this checkpoint.
- Open PR #472 remains Draft / open / unmerged and is not mergeable against its old base. Keep it on hold until the planned post-change GSC review around 2026-11-28; do not merge or reset the title test early.
- Image follow-up #384 was updated with comment [#7009354711](https://github.com/xkrrudfbs45-afk/busan-travel-guide/issues/384#issuecomment-7009354711). Remaining gates are real browser crop review at 360/390/1280, external image response checks, and current Lighthouse/LCP/CLS measurement.
- No GA4/GSC query was run in this recurring growth pass. No SNS schedule/publication, affiliate destination, analytics configuration, production setting, or deployment was changed by this pass.

---

## 2026-11-18 — KTX booking-window correction / PR #550

- Review PR #550: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/550
- Correct fact: Korail's 2026-10-08 press release says foreign rail users can book two months ahead from 2026-10-01. Official source: https://info.korail.com/info/selectBbsNttView.do?bbsNo=199&key=911&nttNo=27403 (section “승차권 예매 2개월 전부터”). Korail's English homepage / FAQ may still show one month; keep the discrepancy caveat and live date-specific booking-form instruction.
- EN / JA / zh-TW guide pages and the KTX research note were corrected on branch `fix/ktx-foreign-booking-window-20261118`.
- PR #550 is Draft, not merged or deployed. The latest code + handoff head `a78ac88c4e38409ba536239d76b65c6a66bfebea` passed Technical SEO run #1890 (static build, localized checklist, deterministic map generation and dependency-free audit). The current follow-up is documentation-only; responsive browser visual QA remains outstanding.
- Next: confirm CI run for exact head; review all three language pages at 360px, 390px, tablet and desktop; inspect title/meta lengths and source links; only then request owner approval for merge and release.
- PR #549 is closed as superseded by #550. Do not reopen or merge it.

---

## 2026-11-18 — final exact-head validation checkpoint

- PR #540 latest content/code head `6d328880b55b6dbd70f64210cb7996a55edcd4e5` passed exact-head Technical SEO run #1867. The subsequent handoff-only head `d6f5d8cc213163a1df8a50063839589c3c1d79c0` passed #1869, and production/PR portfolio documentation head `928b2c0858b35922705db385f134f81b27e7202d` passed #1870. All three included static build, localized first-trip checklist, deterministic map generation and dependency-free audit.
- #1867 audit: 7,252 local links / 0 broken; 253 sitemap URLs; 936 hreflang links; 254 canonical HTML pages / 0 sitemap omissions; 693 language-switch links / 0 findings; strict image-credit audit 51 images in use / 59 registered / 8 unused-entry warnings / 0 errors; 29 shared cover entries.
- Current production main is `0ef0ed7523700a0c80bcfe65b204688bddb3a1cf`, live on Render deploy `dep-dbuns6afngtc73dc3pag`. PR #535 merged and is included in that deployment.
- PR #540 is still Draft, open and unmerged. GitHub reports mergeable=true; its branch is 67 commits ahead / 3 behind main. The three newer main commits touch only Japanese and Traditional Chinese Haeundae food-page image metadata, but branch ancestry should still be reconciled before merge.
- Remaining release gates: native Simplified Chinese editorial review, responsive visual QA at 360 / 390 / tablet / desktop, and mainland-network reachability. No Baidu verification/submission or Xiaohongshu publishing was performed. No PR #540 merge or production deployment.

---

## 2026-11-18 — production and PR portfolio reconciliation

- PR #535 was merged at 2026-11-18 08:25:07 UTC (merge commit `99d99aa9a6250c4f7560d1a38fe194423e3ca559`). Its 18 area-specific Agoda CTAs now disclose that the link opens a Busan-wide hotel search and that users should set their intended neighborhood on the partner search page.
- Current main SHA: `0ef0ed7523700a0c80bcfe65b204688bddb3a1cf` (merge PR #541). Render's latest deploy is live on that exact SHA: deploy `dep-dbuns6afngtc73dc3pag`, finished 2026-11-18 10:29:58 UTC. Render auto-deploy remains disabled; manual deployment was triggered for approved main merges.
- PR #540 remains Draft / open / unmerged / undeployed. Latest content includes zh-CN first-trip, airport, accommodation and neighborhood-food guides. Exact-head code run #1867 passed; docs follow-up run #1869 is in progress. Current PR branch is 67 commits ahead / 3 behind main, but GitHub currently reports mergeable=true. Do not merge until the branch is reconciled with current main and native Chinese, visual and mainland-network release gates are complete.
- Current growth priority remains: improve existing high-impression pages and contextual booking conversion before publishing many more URLs. Taiwan zh-TW remains the primary market; zh-CN is a separate pilot.

---

## 2026-11-18 — zh-CN local food guide added and validated

- Added `/zh-cn/guides/local-food-by-neighborhood/`, a mainland Simplified Chinese localized guide covering Seomyeon pork soup and milmyeon, Nampo / BIFF market snacks, Jagalchi seafood price checks, Haeundae dining, Songdo and Dongnae dishes, Korean ordering phrases, and foreign-visitor queue guidance.
- Linked from the zh-CN guide directory, homepage food entry and first-trip guide. Added a localized cover record to the shared image manifest so the common pipeline can generate responsive variants and localized alt/caption metadata.
- Added reciprocal EN / JA / zh-TW / zh-CN hreflang, sitemap entry, language switch links across all four guide versions, and static-build smoke check.
- Exact-head Technical SEO run #1867 passed on commit `6d328880b55b6dbd70f64210cb7996a55edcd4e5`: static build, localized first-trip checklist, deterministic map generation and dependency-free audit succeeded; 7,252 local links checked / 0 broken; 253 sitemap URLs; 936 hreflang links; 254 canonical HTML pages / 0 sitemap omissions; 693 language-switch links / 0 findings; strict image-credit audit 51 images in use / 59 registered / 8 unused-entry warnings / 0 errors; shared image pipeline 29 cover entries.
- Broader local SEO audit reports 106 warnings and 39 informational findings, and image-background audit reports 14 informational findings. These are existing site-wide findings and require separate triage; no claim that all are caused by this change.
- PR #540 remains Draft, not merged or deployed. Its branch is 67 commits ahead and 3 commits behind current main (main SHA `0ef0ed7523700a0c80bcfe65b204688bddb3a1cf`); reconcile latest main changes before merge. Native Simplified Chinese editorial review, responsive visual QA at 360 / 390 / tablet / desktop, and mainland-network reachability remain open release gates. No Baidu verification/submission or Xiaohongshu publishing was performed.

---

## 2026-11-18 — final image-pipeline validation for accommodation guide

- Current PR #540 content head: `bd691104189e9995c2d6e522462d628d893932c9` (Draft; not merged or deployed).
- The shared cover-photo manifest now owns the zh-CN accommodation guide image. The page no longer hardcodes a second `article-cover`; the common build pipeline injects the registered Hankook12 / Wikimedia Commons CC0 1.0 photo, responsive variants, localized alt/caption and share-image metadata.
- Exact-head Technical SEO run #1854 passed on the current content head: public static build and dependency-free audit succeeded; 7,214 local links checked / 0 broken; 252 sitemap URLs; 928 hreflang links; 253 canonical pages / 0 missing from sitemap; 684 language-switch links / 0 findings; strict image-credit audit 51 in use / 59 registered / 8 unused-registry warnings / 0 errors; shared image pipeline check 28 cover entries.
- Existing non-blocking audit warnings remain on unrelated pages, including some older localized accommodation pages without share images. They are not introduced by the zh-CN guide.
- Release gates still open: native Simplified Chinese editorial review; responsive visual QA at 360 / 390 / tablet / desktop; mainland-network reachability. Keep PR #540 Draft; no merge/deployment, Baidu submission or Xiaohongshu publishing.

---

## 2026-11-18 — latest zh-CN accommodation guide QA checkpoint

- Current PR #540 head: `cabcf42cd445e0edfda56dad9521035895e634a0` (Draft; not merged or deployed).
- Exact-head Technical SEO run #1851 passed: static build, first-trip checklist validation, deterministic EN/JA/zh-TW map generation and dependency-free audit all succeeded.
- Run #1850 identified three sitemap-level reciprocal hreflang warnings. Added the matching zh-CN alternate to the EN, JA and zh-TW accommodation-page sitemap entries. Run #1851 now reports 252 sitemap URLs, 253 canonical HTML pages, 928 hreflang links, 0 canonical pages missing from sitemap and 0 sitemap/hreflang findings.
- Local-link audit: 7,214 checked, 0 broken. Language-switch audit: 684 checked, 0 findings. Strict image-credit audit: 51 images in use, 59 registered, 8 pre-existing unused-registry warnings, 0 errors. Other audit output includes 107 warnings / 39 informational findings in the broad local SEO audit and 14 CSS background reuse informational findings; these are not failures and are not all introduced by this PR.
- The new zh-CN accommodation guide compares 西面、海云台、广安里、南浦洞 and 釜山站; uses a registered CC0 1.0 cover image with source/licence links; and is linked from the zh-CN homepage, guide directory and first-trip guide.
- Remaining release gates: native Simplified Chinese editorial review; responsive visual QA at 360 / 390 / tablet / desktop; mainland-network reachability. These have not been completed. No Baidu verification/submission or Xiaohongshu publishing was performed. Keep PR Draft; no merge or deployment.

---

## 2026-11-18 — zh-CN accommodation guide expansion

- PR #540 branch `feature/zh-cn-mainland-entry-20261118` now includes `/zh-cn/guides/where-to-stay-busan/`, a Simplified Chinese comparison of Seomyeon, Haeundae, Gwangalli, Nampo-dong and Busan Station.
- The new guide uses the registered CC0 1.0 Haeundae photo by Hankook12, with visible Commons source and licence links. It includes area trade-offs, a mobile-scroll comparison table, booking checks and contextual links to the airport and first-trip guides.
- Added directory, homepage and first-trip internal links; added the URL and reciprocal EN / JA / zh-TW / zh-CN hreflang to the sitemap; added the page to the static-build smoke checks; added reciprocal zh-CN hreflang to the existing EN / JA / zh-TW accommodation comparison pages.
- Removed the repeated Simplified Chinese language switch from the English homepage.
- Current latest code/content commit at this checkpoint: `80cede936434db0030a696861f7ac0c7be5b2317`. Exact-head Technical SEO run #1849 is in progress. Run #1848 passed on the immediately preceding head before the final photo-credit link adjustment; do not substitute that result for #1849.
- PR #540 remains Draft and is not merged or deployed. Native-language editorial review, responsive visual QA at 360 / 390 / tablet / desktop, and mainland-network reachability remain outstanding. No Baidu verification/submission or Xiaohongshu publishing was performed.

---

## 2026-11-18 — Mainland China implementation checkpoint

- Production Render static site is live on main commit `b1f829c3fe5eca58909ff2ec2ec4b1bea8c8dbb0` (deploy `dep-dbum29k9v7es739067ig`, succeeded 2026-11-18 08:26 UTC). Render auto-deploy is disabled; deployments must be explicitly triggered after an approved merge.
- Mainland China first implementation is in [PR #540](https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/540), branch `feature/zh-cn-mainland-entry-20261118`. It adds `/zh-cn/`, a guide directory and a first-trip guide; adds zh-CN language links, reciprocal hreflang, sitemap entries, build checks and language-switch audit.
- PR #540 is open and marked ready for review; latest head `5bbf5e5d3b69e58bcbcc42abf764bd3c9b9cc0f2`. No workflow runs or status checks are visible for this exact head yet. Do not call CI passed and do not merge/deploy until the build, SEO, image-credit and responsive QA gates are satisfied.
- Sitemap structure was programmatically checked for the three zh-CN URLs and reciprocal hreflang; no reciprocal-target issues were found in that focused check. This is not a substitute for the repository's full audit suite.
- PR #538 remains the separate mainland-market strategy/research PR. Keep Taiwan zh-TW as the priority growth market; zh-CN is an additional pilot.
- Mainland network reachability, Baidu account verification/submission, native-language review and Xiaohongshu publishing are not completed. No ICP, DNS, hosting, payment, analytics or social-account settings were changed.

## Current handoff — 2026-11-18 (ChatGPT)

- Latest observed main SHA: `b1f829c3fe5eca58909ff2ec2ec4b1bea8c8dbb0` (PR #536 merge commit). Deployment on this SHA is not independently verified in this handoff.
- Mainland-China market pilot initiated by owner direction. Separate Simplified Chinese (/zh-cn/) from Taiwan Traditional Chinese (/zh-tw/); Taiwan remains the first established growth market while mainland China becomes an active expansion track.
- Repository audit found no /zh-cn/ directory. The existing zh-TW homepage contains Taiwan-specific positioning and terminology and must not be copied mechanically or relabeled for mainland users.
- Baidu Search Resource Platform official documentation confirms site verification, ordinary inclusion, sitemap submission and URL submission tools. Access, quotas and tool eligibility are account-dependent; submission does not guarantee indexation. References: https://ziyuan.baidu.com/college/courseinfo?id=267 and https://ziyuan.baidu.com/college/articleinfo?id=3329.
- First proposed pilot: test mainland access (DNS/TLS, images, fonts, maps, scripts and analytics); create a reviewed zh-CN homepage and 5–8 intent-led guides; add reciprocal zh-CN hreflang only to complete translations; prepare Baidu verification/submission; create a 15-day Xiaohongshu content calendar as drafts.
- Do not migrate hosting to mainland China, apply for ICP, change DNS, create social accounts, activate paid services, submit URLs externally, or publish social content without explicit owner approval.
- Current task is strategy/research documentation and a scoped pilot proposal. No zh-CN pages have been built, no Baidu account has been verified, no mainland network QA has been run, and no social post has been published.
- Existing open PRs observed from GitHub: #472 (stale Draft CTR experiment) and #535 (Draft Agoda CTA scope clarification). New work is isolated on a separate branch.

---
## Previous handoff — 2026-11-18 (before mainland-China pilot)

- Latest verified main SHA at that time: `90395b7ac6f1c86536c14529e897241574933ed9` (merged PR #534).
- Render service `busan-travel-guide` has auto-deploy disabled. Latest deployment `dep-dbuilpgm7kps73ch7m70` is `live` on the same SHA, finished 2026-11-18 04:34:57 UTC. The public custom-domain `/version.txt` and page were not accessible to the current web inspection runtime; report Render API state, not a custom-domain HTTP check.
- Open Draft PR #535: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/535. Branch `fix/agoda-haeundae-search-scope-20261118`, based on main `90395b7ac6f1c86536c14529e897241574933ed9`. It changes the localized copy for the three Haeundae food Agoda placements plus `DECISIONS.md` and the new research note. Agoda CID 1979955, Busan city ID 17172, locale mapping, anchor, disclosures, rel attributes, and analytics are unchanged.
- Why #535 exists: the shared Agoda URL builder uses Busan city ID 17172 and no neighborhood or property parameter. The live Haeundae food CTA was opened from the deployed Render page and redirected to `agoda.com/search?cid=1979955&city=17172&hl=en-us&pcs=1&pslc=1`, confirming city-level scope; the final Agoda results UI remained on a loading screen. The expanded PR corrects all 18 area-specific placements (Songjeong/Gijang, Haeundae, Seomyeon, Gwangalli, Nampo and Haeundae food, EN / JA / zh-TW). The three general Busan-wide stay-guide placements remain unchanged.
- Existing monetization PR #532 is merged: Klook activity 44779 (Gamcheon Culture Village hanbok rental) is contextually placed on BTS guides in EN / JA / zh-TW; Agoda hotel search is placed on Haeundae food guides in all three languages. Klook's live destination page was checked 2026-11-18 and matches Gamcheon; it showed 4.9/5, 42 reviews, 900+ bookings at check time. Do not copy dynamic counts into Go2Busan content.
- The zh-TW Pusan National University food guide remains without a booking CTA because no bookable product for the PNU food neighborhood was verified. Do not use Haeundae or Nampo food tours as a substitute.
- Market evidence reviewed: Dcard 2026 Busan 8-day itinerary (Haeundae / Seomyeon stay and food choices), PTT 2026-04-11 itinerary / accommodation report, and Reddit 2026-03-31 first-time Busan stay question. No recent directly relevant 4travel / Yahoo!知恵袋 Haeundae food/accommodation question was verified. These are individual planning examples, not representative demand.
- #530 owner direction: monetize existing high-impression pages first, keep Taiwan Traditional Chinese first, and slow new-page production. The 28-day GSC figures in #530 are small samples; no GA4 / GSC data was queried in this run.
- The expanded CTA content/config commit `7f2e0a3ba54a9c52499a7a4f02c5cededc6b82e4` passed Technical SEO workflow #1812 (run 44240050264), and the subsequent docs-only head `d18515c8bd785862354b7c2fed7119640047702b` passed workflow #1813 (run 44240147251). The localized checklist, deterministic map generation, site build and dependency-free audit succeeded. Responsive browser QA at 360 / 390 / 1280 is still pending.
- Open PR #472 remains stale on base `ed3681a96ffab3d49e9e78e89fdbd1e0cb7cde03`; hold until fresh GSC re-evaluation and rebase review.
- Open follow-ups: #517 luggage metadata; #520 / #521 winter metadata; #528 New Year guide responsive QA and official timetable updates (PR #533 is merged and visible on the Render subdomain); #530 partner dashboard / completed-booking reporting; #474 main ruleset verification; #365 historic sitemap / hreflang warnings.
- No merge, production deployment, partner account change, GA4/GSC query, SNS publication or schedule change was performed in this pass. Owner approval remains required for merge and deployment.

---
## Previous handoffs


## Historical handoff — city-bus luggage rules and airport arrivals — 2026-11-17 (ChatGPT)

- Draft PR #505: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/505
- Branch: `content/city-bus-luggage-rules-20261117`, based on main `fdfc0ebc7178b0d3a3816fb61d21b7cda3ed3071`.
- Updated the existing Gimhae Airport → Seomyeon and Gimhae Airport → Haeundae guides in EN / JA / zh-TW (six pages). Added the ordinary city-bus baggage limit and the expiry of the 30-inch suitcase pilots on Routes 85 and 307.
- Explicitly distinguished city bus 307 from Airport Limousine 1. The city notice published pilot dates only through 2026-09-30; no later official extension was found as of 2026-11-17.
- Official sources: Visit Busan transport pages in EN / JA / zh-TW and Busan City pilot notices in EN / JA / zh-TW. Full community evidence and caveats: `docs/ai-workspace/BUSAN-CITY-BUS-LUGGAGE-RESEARCH-2026-11-17.md`.
- No new image, URL, sitemap, canonical, hreflang, search-index, JSON-LD, affiliate, analytics or SNS schedule changes.
- Exact-head Technical SEO workflow #1649 passed with all six localized page edits present: deterministic map generation, static build and dependency-free audit succeeded. Sitemap / hreflang: 241 entries, 242 canonical pages, 880 hreflang links, zero canonical pages missing. Strict image-credit audit: 49 in use, 57 registered, 9 warnings, 0 errors. Next: perform 360 / 390 / 768 / 1280 browser QA and reconcile shared docs with PR #506 before merge consideration. Do not merge or deploy without owner approval.
- After that, the next high-value content batch is the Visit Busan Pass / Haeundae Beach Train distinction in the existing sold-out guide across EN / JA / zh-TW. Dcard reports a Beach Train sell-out despite a Pass; official Pass and Blue Line Park pages clarify inclusion and reservation rules. Research is appended to `BUSAN-CITY-BUS-LUGGAGE-RESEARCH-2026-11-17.md`; do not create a duplicate URL.
- Concurrent Draft PR #506 adds G-STAR 2026 visitor guides and also edits `STATUS.md` / `HANDOFF.md`; reconcile these shared docs before merging either PR.
- Image rights note: main image-credit audit is 49 in use / 57 registered / 9 warnings / 0 errors. One Dongnae-eupseong image is website-only under the current license review; eight registered assets are unused. Keep those restrictions.
- Main/live snapshot: main and Render live deployment both report `fdfc0ebc7178b0d3a3816fb61d21b7cda3ed3071` (`dep-dbtq0v6k1f9s739dp20g`). Direct public HTTP / `version.txt` verification was unavailable in this run, so do not claim a fresh public 200 response.

## Historical handoff — winter lights guide correction — 2026-11-17

- Updated English winter-lights aggregation page and EN/JA/zh-TW winter guides against the official recurring schedule: first/third weeks are drone x laser, second/fourth weeks regular drone shows; Dec 5 / 19 fall in laser weeks under that rule, while exact themes remain subject to the monthly programme. Removed unsupported fixed 24-minute duration claims.
- Added archival 2020 Haeundae Light Festival image (KOGL Type 1) with visible author/source/license credit and explicit note that it is not a 2026 event image. Added OG/Twitter image metadata and analytics script.
- Updated winter guide search summary, sitemap lastmod and EN/JA/zh-TW homepage seasonal-events update labels.
- Verify build, strict image audit, OG metadata and mobile image rendering at 360 / 390 / 768 / 1280. No merge or deploy without owner approval.

## Historical handoff — G-STAR 2026 international visitor guide — 2026-11-17

- Draft PR branch: content/gstar-2026-international-visitor-guide-20261117.
- New localized pages: EN /guides/gstar-2026-busan/, JA /ja/guides/gstar-2026-busan/, zh-TW /zh-tw/guides/gstar-2026-busan/.
- Homepage G-STAR cards in EN/JA/zh-TW now link to the matching guide; directory, search-index and sitemap/hreflang updated.
- Official facts and deliberate omissions are documented in docs/ai-workspace/RESEARCH-GSTAR-2026-11-17.md. BEXCO station exits were cross-checked against BEXCO's official subway directions; the non-working G-STAR traffic-page URL was removed.
- Exact-head Technical SEO audit #1675 passed on commit 1775aadaef6a11cbd8e80865128d87e4dafa6960: 245 HTML pages, 6,979 local links, 0 broken links, 0 missing descriptions/canonicals, 892 hreflang links, 0 sitemap omissions; image-credit audit 49 in use / 57 registered / 9 warnings / 0 errors.
- Still pending: responsive browser QA and screenshots at 360/390/768/1280. Check the BEXCO image is labelled as venue-only, not G-STAR event photography. Draft only; no merge/deploy.
- No merge or deployment without owner approval.

## Historical handoff — Busan taxi fares and visitor-help content — 2026-11-17 (ChatGPT)

- Main content PR #503 is merged and deployed. Merge commit: fdfc0ebc7178b0d3a3816fb61d21b7cda3ed3071. Render deployment: dep-dbtq0v6k1f9s739dp20g, live at 2026-11-17 00:32:43 UTC.
- PR #503 exact-head Technical SEO audit run #1616 passed: 242 HTML pages, 6,900 local links, 0 broken local links, 0 sitemap omissions, 880 hreflang links; image-credit strict audit 49 in use / 57 registered / 9 warnings / 0 errors.
- Merged scope: EN/zh-TW taxi-vs-subway fare / complaint guidance; EN/JA/zh-TW transit-card taxi basics; EN/JA/zh-TW first-trip 1330 support; EN/JA/zh-TW winter show programme corrections. No duplicate taxi URL.
- Follow-up Draft PR #504: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/504. It adds original inline SVG fare illustrations to EN and zh-TW pages. Not merged or deployed. Pending exact-head CI and responsive QA at 360/390/768/1280.
- Verified fare source: Busan City and Busan Taxi Transportation Association. Includes 4,800 KRW / 2 km, 132 m / 100 KRW, 33 sec / 100 KRW under 15 km/h, night 20% / 30%, out-of-area 30%, and combined night/out-of-area 40% / 50%. Applies only to standard medium taxis.
- 1330: 1330 in Korea, +82-2-1330 from overseas, plus Tourist Complaint Center. Not an emergency service.
- K.Ride caveat: no unsupported 10% fee claim; phone verification country-code acceptance remains unspecified.
- Main PR #503 merged and deployed to Render: merge commit fdfc0ebc7178b0d3a3816fb61d21b7cda3ed3071; deploy dep-dbtq0v6k1f9s739dp20g is live.
- Exact-head technical SEO audit passed: 242 HTML pages, 6,900 local links, 0 broken local links, 0 sitemap omissions, 880 hreflang links; image-credit audit 49 in use / 57 registered / 9 warnings / 0 errors.
- Merged scope: EN/zh-TW taxi fare and complaint guide; EN/JA/zh-TW transit-card and first-trip support; winter event correction across all three locales.
- Follow-up Draft PR #504: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/504. Original inline SVG fare illustrations for EN and zh-TW. Exact-head technical audit passed; responsive QA and screenshots still pending. Not merged or deployed.
- Research note: docs/ai-workspace/BUSAN-TAXI-RESEARCH-2026-11-17.md.
- Do not merge or deploy PR #504 without owner approval.

## Historical handoff — localized photo expansion — 2026-11-16 (ChatGPT)

- Branch `images/localized-guide-photo-batch-20261116`, issue #493. Added licensed, localized body photos to EN/JA/zh-TW Taejongdae Danubi, Busan City Tour Bus and Haedong Yonggungsa guides (9 pages). Added 3 verified Wikimedia records to `assets/data/image-credits.json`.
- City Tour Bus image is an archival photograph from 13 Oct 2012; every localized caption says it is not the current fleet. Danubi photo is 480×854 and kept portrait/inline; temple image is 2017 photo of the actual temple.
- OG/Twitter image and alt metadata added to City Tour Bus and Haedong Yonggungsa pages; Danubi portrait is not used as a wide social image.
- Pending: build + full audit suite, check exact PR head, responsive visual QA 360/390/768/1280. Draft PR only; no merge/deploy without owner approval.

## Historical handoff — contrast remediation — 2026-11-15 (Claude, issue #462)

- Branch `claude/issue-462-20261115-1241`, Draft PR against main. CSS-only: `assets/homepage-showcase.css`, `assets/styles.css`. No copy, URL, metadata, analytics, consent, affiliate or SNS changes.
- Contrast (computed WCAG ratios): CTA white text `#e97861` 2.87 -> `#c4492f` 4.84; hover `#d96550` 3.54 -> `#a63a24` 6.46. Kicker on `#faf8f4`: `#b76552` 3.96 and `#d36552` 3.44 -> `#a8412c` 5.73 (both rules). Breadcrumb links keep `#52677a` (5.87 on white) and now have a persistent 1px underline, 3px offset, 2px on hover, plus a visible `:focus-visible` outline.
- `--show-coral` also feeds the search button and arrow hover fill; both get darker, which is intended.
- Verification: `sh scripts/build-static.sh` and every audit in seo-audit.yml run on this head, 0 errors (existing WARN/INFO unchanged).
- Not done: axe re-run, 360/390/1280 screenshots and keyboard/hover QA were not performed (no browser automation driver in this runner). Secondary CTA and mobile nav CSS were read but not changed. `.article-hero .breadcrumbs` (styles.css ~1328) sets non-link breadcrumb text to `#7a8798` (about 3.6:1, not 4.5:1); out of this issue's scope, left as a follow-up. No merge or deploy.

## Historical handoff — luggage metadata (2026-11-15, Claude, issue #455)

- Branch `claude/issue-455-20261115-0447`, Draft PR against main. Based on main, not on PR #454; #454 untouched.
- Changed only head metadata in EN/JA/zh-TW luggage-storage pages: `<title>`, meta description, og/twitter title+description, og:image:alt (twitter:image:alt is derived at build), Article JSON-LD headline/description. Canonical, hreflang, nav, affiliate, consent and analytics untouched. Descriptions follow the issue's suggested EN/JA/zh-TW text; social descriptions and image alts state that the photo is Busan Central Bus Terminal, not KTX Busan Station.
- Cover delivery: the build already removes `loading="lazy"`, adds `fetchpriority="high"`, `decoding="async"` and a 640/1000/1600 srcset for article covers, and no `rel="preload"` is emitted, so no double preload. Checked in built EN output. The JA/zh-TW cover figures exist only on the #454 branch, so they were not edited here.
- Not done: intrinsic `width`/`height` on the cover (the Commons dimensions for `Busan_Central_Bus_Terminal_Locker.jpg` are not in `content/images/cover-photos.json` and could not be fetched here; not guessed). `.article-cover` already has a fixed CSS height, which limits CLS. WebP/AVIF not added: Special:FilePath does not offer it. No KTX locker photo used.
- Verification: `sh scripts/build-static.sh` and every audit in seo-audit.yml run on this head, 0 errors (existing hreflang/image-reuse WARN/INFO unchanged). No browser, screenshot, LCP/CLS or 360/390/1280 check was performed. No merge or deploy.

### Next
- Owner/ChatGPT: when #454 merges, rebase this PR; then add verified Commons width/height for the locker photo to `content/images/cover-photos.json` `files` and a build step to apply them, and run 360/390/1280 browser QA.
## Historical handoff — Agoda hotel affiliate integration (2026-11-14)

### Completed in branch feat/agoda-stay-affiliate-ctas-20261114
- Added owner-supplied Agoda search links with CID 1979955, Busan city ID 17172, and locale mapping EN en-us, JA ja-jp, zh-TW zh-tw.
- Added 18 build-time CTA placements across six accommodation decision pages per locale: where-to-stay-busan, where-to-stay-songjeong-gijang, Haeundae, Seomyeon, Gwangalli and Nampo neighborhood guides.
- Added responsive editorial CTA styling, localized near-link commission disclosures, and Agoda-specific GA4 placement context agoda_stay_search while retaining the existing opt-in consent gate and numeric-CID attribution rule.
- Updated EN / JA / zh-TW disclosure pages and the static build + Technical SEO audit workflows.

### Required before merge
1. Inspect the exact PR diff and confirm all 18 CTA insertion anchors pass node scripts/inject-agoda-cta.mjs --check.
2. Run sh scripts/build-static.sh and the full Technical SEO audit on the exact PR head.
3. Check 360px, 390px and desktop layouts; ensure CTA copy wraps without horizontal overflow and buttons remain thumb-friendly.
4. Test outbound URLs retain CID 1979955, city 17172, and the correct locale. Verify click events only after analytics consent.
5. Owner to confirm Agoda Partner Center shows the correct approved site/domain for this CID. The provided links are implemented as supplied, but this code change does not independently verify partner approval or bookings.
6. Keep PR Draft; no merge or production deploy without explicit owner approval.

# Go2Busan Contributor Handoff

Use this file to hand work between the project owner, ChatGPT, and Claude. Keep the current handoff concise and replace the previous handoff when a new task becomes active. Preserve longer-term decisions in `DECISIONS.md`.

## Addendum — PR #297 count fixes (2026-11-06, Claude)

- Completed: JA title/og/twitter/headline set to 6選; search-index JA/zh-TW entries updated to 6 and Gaya Park pork soup; JA/zh-TW meta descriptions updated.
- Verification: Claude reports `sh scripts/build-static.sh` passed. The 11 audits did not complete; the Technical SEO audit workflow is `action_required`, with no completed result available. 360/390px overflow remains unverified. Deployment not verified.
- Approval needed: owner review and merge decision; native review of JA/zh-TW wording.

## Historical handoff — 2026-11-12 (ChatGPT growth and image audit)

### Completed
- Confirmed GitHub main at `60146784d5563ed4628afcb8c58eb272028ed536`; PR #383 image quality batch 1 merged and its Technical SEO audit / Growth ops checks passed.
- Reviewed `docs/ai-workspace/IMAGE-AUDIT-2026-11-12.md`: pre-#383 baseline found no body photo on 40/49 zh-TW, 33/67 EN, 39/47 JA guides; generic skyline OG fallback on 18/23/18 pages; and five EN covers lazy-loaded. #383 fixed seven core zh-TW/JA guide covers, all-language Seomyeon share image, and EN cover loading priority.
- Re-read connected GSC and GA4. GSC 2026-10-13–11-09: 353 impressions / 2 clicks; Taiwan 43, USA 28, Japan 20 impressions, with zero clicks in each target market. GA4 2026-10-15–11-11: 40 sessions, 8 users, 1 organic session, 5 affiliate_click events from 3 users, 0 transactions/revenue.
- Completed a 50-page SEO crawl: no missing alt among crawled pages; 127 URLs not crawled. A separate Lighthouse-enabled audit completed 20/20 with 0 failures; available audit endpoints did not expose numeric Lighthouse/Core Web Vitals metrics, so performance remains unverified.
- Updated the global growth, SNS, and operations automations with recurring image-quality checks covering source/license, real-place/menu fit, alt, OG/social imagery, mobile crop, responsive delivery, file weight, LCP/CLS, and approval safeguards.
- Added evidence and rebase/consolidation notes to PR #359, #382, and #320.

### Verification and limitations
- The current main SHA is verified from GitHub. Production `version.txt` was not readable in this run and Render workspace selection was not available; production deployment SHA remains unverified.
- GA4 is opt-in and undercounts; recorded countries show Korea only. Do not infer that no overseas users visited.
- GSC samples are small. Do not overinterpret positions or zero clicks at market level.
- The crawl checks alt and page-level SEO but not image licensing, visual crop, or full image delivery. Lighthouse ran 20/20 with 0 failures, but numeric performance metrics are not exposed by the available audit result endpoints.

### Open conflicts / next actions
- #320 and #311 overlap on JA/TW PNU food-guide HTML files.
- #314 and #315 overlap on EN Haeundae food guide.
- #316 and #321 overlap on 31 files. Consolidate each pair before further edits.
- Re-audit the pre-#383 image gaps after the batch: zh-TW/JA first-trip, Taiwan-travelers-busan, things-to-do; EN dialect/local-culture/Bukangi/things-to-do illustration-vs-photo decisions; Bukmun needs_review; and repeated Gimhae/Haeundae images.
- Rebase stale work onto current main and rerun build, all repository audits, and 360/390/1280 visual checks.
- Review PR #382 after current-main rebase; do not merge or deploy without owner approval.

### Approval needed
- Any PR merge or production deployment.
- Any change to GA4 consent/measurement configuration.
- Any external Instagram/Threads publishing or schedule change.

## Historical handoff — 2026-11-12 (Claude, Taiwan plan #359 Phase 0)

### Completed
- Reconciled main/production/open PRs: `docs/ai-workspace/BASELINE-TAIWAN-2026-11-12.md` (45 open PRs triaged into close / clean / conflicting).
- #362: site content from #354–#356 (KTX–SRT integration notice in EN/JA/zh-TW; zh-TW bus luggage, metro-pass exclusions, Taejongdae/Danubi winter caveats, Nampo walking order) without their conflicting social edits. Facts re-checked (see PR).
- #364: zh-TW `・` → `·` on 19 files; nakgopsae/milmyeon headings lead with Chinese names.
- Social: no duplicate live Threads slots; Threads publisher confirmed LIVE; IG drafts await first render.
- Affiliate: `affiliate_click` payload verified locally; analytics is opt-in.

### Verification
- Build + all 11 CI audits exit 0 on #362 and #364 branches; no horizontal overflow at 360/390/1280 on the changed pages.
- PR conflict status from `git merge-tree` against `19e8150`.

### Open issues / blockers
- GA4 data not readable by Claude (owner connected OpenSEO; ChatGPT to re-run #358).
- Search Console country breakdown not reachable from this session's browser (redirected); last Taiwan figure is from 11-11.
- #361 and #364 edit the same file; #352 will need a one-line rebase after #362.

### Recommended next action
- Owner: approve #362 and #364; decide on closing the PRs listed as superseded.
- ChatGPT: re-run #358 GA4 baseline by market.
- Claude: add zh-TW affiliate/next-step links on high-intent Taiwan pages (where-to-stay, airport, three-days, Haeundae/Gwangalli hubs) using existing link formats; review IG renders after the 12:00 UTC run.

### Approval needed
- Merges of #362/#364 (production deploy). Closing superseded PRs. Any change to the analytics consent model.

### zh-TW + JA affiliate CTAs (2026-11-12, Claude)
- CTA copy lives in `content/affiliate/zh-tw-cta.json` and `ja-cta.json` (not in page HTML). ChatGPT may edit the copy there; keep `aff_adid`, `dest` and `before` unless coordinated.
- If a page edit removes the `before` anchor, the build skips that CTA with a warning and CI `inject-affiliate-cta.mjs --check` fails — update the anchor in the JSON.
- Next: where-to-stay / airport pages need a content decision (hotel or transfer product) before a CTA is added.

## Handoff template

### Date and contributor
[YYYY-MM-DD — name/agent]

### Completed
- [Specific changes and links]

### Verification
- [Commands/tests and outcomes]
- [Visual checks and viewport sizes]
- [PR number and commit SHA]

### Open issues / blockers
- [Issue, impact, owner]

### Recommended next action
- [One clear next step]

### Approval needed
- [Any merge, deployment, spend, partner, or policy decision]


## Historical handoff — 2026-11-13 (ChatGPT, editorial design Phase 1)

### Completed
- Opened Draft PR #404: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/404
- Added a shared non-homepage editorial layer in assets/styles.css, reusable design tokens/components in assets/editorial-design-system.css, and the design-system specification in docs/design/GO2BUSAN-EDITORIAL-DESIGN-SYSTEM.md.
- Confirmed EN/JA/zh-TW guide indexes load the shared stylesheet and contain the targeted directory classes.

### Verification
- PR branch compares cleanly with main: 3 commits ahead, 0 behind at last check; GitHub reports mergeable.
- Actions run 43424881559 completed successfully. Public-site build and dependency-free technical SEO audit passed.
- No visual browser QA or production deployment has been performed. PR remains Draft and unmerged.

### Open issues / blockers
- Confirm the editorial CSS at 360/390/768/1280 and inspect representative food, neighborhood, transport and guide detail templates in EN/JA/zh-TW.
- Confirm homepage remains visually unchanged and check keyboard focus, contrast, long translated headings, tables and sticky navigation.
- The standalone token/component stylesheet is a foundation for later explicit template adoption; do not assume its .g2b-* components are already used on live pages.

### Recommended next action
- Complete representative visual/template QA; then create a separate food/place profile module with image-led cards, menu/price/location facts, source/visit-status labels, and related neighborhood/transport links.

### Approval needed
- Owner approval before merging PR #404 or deploying any design changes.


## Historical handoff — 2026-11-13 (ChatGPT, full-site editorial redesign)

### Completed
- Created branch `design/full-site-editorial-redesign-20261113` from the Phase 1 editorial branch.
- Applied a shared visual refresh to the common stylesheet `assets/styles.css`, targeting all non-homepage pages while keeping the dedicated EN/JA/zh-TW homepage showcase layer isolated.
- Unified editorial typography, reading widths, hero/deck/meta hierarchy, cover treatment, callouts, sidebars, navigation chips, directory cards, tables, footer, focus visibility and reduced-motion behavior.

### Verification
- Source files inspected: English homepage, Japanese homepage, Traditional Chinese homepage, guide directory, neighborhood food guide, transit-card guide, accommodation guide and Haeundae neighborhood guide.
- This change is CSS-only; no page copy, URLs, SEO metadata, JSON-LD, analytics or affiliate markup intentionally changed.
- Build, CI, screenshots and production deployment have not yet been verified for this branch.

### Open issues / blockers
- Run the full build and technical SEO/image-credit audits.
- Visually inspect 360/390/768/1280 widths across home, directory, food, neighborhood, transport, accommodation and trip-planning templates in EN/JA/zh-TW.
- Check translated long headings, mobile navigation, image credit legibility, sticky navigation, tables, keyboard focus and reduced-motion behavior.
- Existing homepage CSS has overlapping editorial/showcase layers; verify visual consistency without overriding its language-specific design.

### Recommended next action
- Claude performs verification only; no code edits, push, merge or deploy. ChatGPT continues the full-site rollout after the QA report.

### Approval needed
- Owner approval before merge or production deployment.
## Historical handoff — 2026-11-13 (ChatGPT, Claude QA corrections and market UX)

### Completed
- Reviewed Claude's browser QA report for #404/#405/#406 and implemented the homepage corrections on `design/full-site-editorial-redesign-20261113`.
- Fixed the verified Dongnae photo/alt/credit mismatch using the registered Bukmun image; corrected Gwangan Bridge photo attribution to Glabb / Public domain across all three locales.
- Removed the nonfunctional "Watch Busan in 1 Min" CTA and linked it to the first-trip guide.
- Corrected Japanese and Traditional Chinese airport-arrival and transit quick links; translated homepage editorial labels and accessibility labels.
- Added high-contrast mobile menu styling, Escape-to-close behavior, CJK heading line-break safeguards and full homepage reduced-motion overrides.

### Verification
- Claude's pre-fix QA: build + 13/13 audits passed on the inspected #406 head; browser review across 360/390/768/1280 and EN/JA/zh-TW. This does not verify the corrective commits.
- Current corrective branch still requires fresh CI and repeat browser QA. Photo crop checks were blocked by Wikimedia image loading in Claude's sandbox; real-device and Lighthouse/CWV checks remain outstanding.
- PR #406 remains Draft, unmerged and undeployed.

### Next implementation batch
- Add localized Facebook/LINE sharing near the end of high-intent guides, with native share fallback and no tracking claims.
- Add Google Maps deep links only where a verified place name/address is present; never fabricate map destinations.
- Add useful taxi/show cards with large Korean destination text on airport, attraction and neighborhood guides.
- Add clear, evidence-based labels (e.g. solo-friendly, fixed-price only when confirmed); do not apply generic trust badges without source evidence.
- Improve long-tail search coverage with intent-led titles, visible concise answers, useful warnings and FAQ content. Do not add FAQ/HowTo schema to chase deprecated Google rich results.
- Preserve owner approval requirement for merge/deploy.
## Latest handoff — full visual design batch (2026-11-13)

### Design batch delivered on the PR branch
- Completed a coordinated homepage visual composition for EN / JA / zh-TW: panoramic Busan hero, six travel shortcuts, asymmetric Editor’s Picks bento grid, conversion cards, photo-spot shortcuts, Facebook/LINE/native share, Korean taxi show-card with copy action, and mobile fixed Busan Map / Busan Pass dock.
- Repositioned the conversion/share modules directly under Editor’s Picks and preserved the existing events, neighborhood planner, editorial content, SEO metadata, analytics and existing route structure.
- Refined responsive design and cache-busting for the homepage stylesheets.
- The shared editorial styles in this PR continue to apply to guide articles, directories, map pages, sidebars, tables and FAQ presentation.

### Important content and asset handling
- Existing Wikimedia hero and image-credit records remain the source of documentary location photography. Generated mockups are design references, not real-location photographs.
- Klook link reuses the existing Visit Busan Pass affiliate destination. Hotel CTA uses the existing Agoda Busan listing.
- Taxi show-card is a visible Korean phrase that can be copied; the sample destination is Cheongsapo Station at Haeundae Blueline Park.
- Map and attraction links should be checked against live page routes before release.

### Verification status
- Static source checks passed for the three localized homepages (balanced main tags; modules placed below Editor’s Picks; share and taxi controls present; invalid pass path removed).
- No latest-head CI/browser run is available yet. Request Claude to run a fresh full verification of PR #406 after these commits. Do not claim final QA or deployment.
- PR #406 remains Draft and awaits owner approval before merge/deploy.


## Multilingual guide directory and shared editorial batch — 2026-11-13

- Extended the shared non-homepage editorial layer for EN, JA and zh-TW guide/article templates: balanced multilingual headings, cover and figure sizing, image captions, article blockquotes/dividers, responsive callouts, directory navigation and reduced-motion behavior.
- Completed a dedicated visual polish pass on all three travel-guide directory pages: editorial card surfaces, accent rail, refined typography, separated link rows, clear hover states and horizontally scrollable mobile category navigation.
- Refreshed the shared stylesheet cache key on EN/JA/zh-TW guide directory pages to `20261113-directory-polish` so all three receive the current design.
- Static internal-link audit of the three guide directories: EN 74, JA 54 and zh-TW 57 unique internal destinations checked; no missing local targets found in the repository tree.
- This is source/static verification only. Latest-head build, 13 audits and browser QA at 360/390/768/1280 remain pending. PR #406 remains Draft, unmerged and undeployed.


## Homepage QA correction batch — 2026-11-13
- Fixed the mobile homepage navigation so all navigation links are available when the menu is opened, while the closed mobile header keeps the navigation out of the crowded header row.
- Added Japanese-specific natural line wrapping to avoid the reported 360/390px and desktop heading overflow.
- Standardized outbound booking-link rel attributes to sponsored nofollow noopener noreferrer across EN / JA / zh-TW.
- Added a concise, localized affiliate disclosure directly beneath the homepage booking cards in all three locales.
- Corrected the Korean taxi destination phrase to “해운대 블루라인파크 청사포정거장으로 가주세요” in the three localized homepages and their copy actions.
- Agoda homepage links still use the generic Busan landing URL without a verified account-specific cid; no tracking parameter was fabricated. Japanese and Traditional Chinese Klook links still point to the existing en-US activity destination and require verified locale-specific destinations before changing.
- Verification status: code updated; fresh build, audit and browser QA are pending on the latest branch head. PR remains Draft; no merge or deployment.


## Responsive and food/transport page batch — 2026-11-14
- Refined homepage header spacing at tablet/mobile widths to separate the search control and language pills; retained all locale links.
- Refined Japanese homepage hero title width and line treatment to keep punctuation away from the viewport edge.
- Added safe-area-aware footer clearance beneath the fixed mobile travel dock on localized homepages.
- Added tablet-specific no-wrap rules for language switchers on non-homepage guide pages, including Traditional Chinese.
- Updated stylesheet cache keys on the homepage, guide directories and selected food/transport pages in EN / JA / zh-TW where the files were successfully updated. A final pass is still needed for the two localized transit-card pages whose cache key was not updated in this batch.
- Reviewed food guide content structure: neighborhood-led choices, dish context, practical cautions, scorecard caveat and image source/license captions are present in sampled EN/JA/zh-TW pages. Reviewed transit-card pages: practical card/transfer guidance and locale-specific Article metadata are present; no speculative fare values or unverified route claims added.
- Verification is pending against the latest head. Claude should retest the prior 360/390/768/1280 findings and verify food/transport page templates. PR remains Draft; no merge/deploy.


## Follow-up batch — 2026-11-14 (ChatGPT)

Applied to the existing #406 Draft branch; no overlapping PR created.

- Tablet header (561–820px): moved non-homepage navigation to a dedicated second row, preserving utility/language controls and preventing nav labels from colliding with search/bookmark/language controls.
- Japanese homepage hero: constrained the heading width and enabled balanced, strict Japanese line breaking so punctuation no longer hugs the viewport edge at desktop widths.
- Mobile travel dock: increased footer bottom clearance on EN/JA/zh-TW homepages, including device safe-area inset, to keep the final footer links tappable and visible above the fixed dock.
- Homepage photography: refined the per-card focal positions for the four editorial picks; source images and verified credits remain unchanged.
- Bumped homepage stylesheet cache keys on all three locale homepages to `20261114-visual-batch2`.

Pending: build, full audit suite, and cross-locale browser QA at 360/390/768/1280. Keep Draft; do not merge or deploy until verified.

- Responsive hero preload: split preload hints by viewport in EN/JA/zh-TW. Desktop/tablet preloads the 1800 request (1920px delivery tier); phones preload the same 1000 request used by the mobile hero CSS, avoiding a desktop-sized LCP preload on small screens.


## Homepage design batch 3 — 2026-11-14 (10 grouped improvements)
- Matched the mobile hero CSS background to the 1000px image preload; retained the desktop 1800 request.
- Normalized remaining oversized homepage neighborhood/editorial image requests (1200/1400) to 960 where those card dimensions are used.
- Improved editorial photo-credit chips, bento card crop/focus treatment and locale-safe title wrapping.
- Reworked the narrow-phone discovery shortcut bar into a thumb-friendly horizontal snap rail.
- Refined mobile bento hierarchy and neighborhood photo-card hover/focus behavior.
- Standardized seasonal-event card image framing, spacing and interaction states.
- Added a dedicated responsive editorial treatment to the Traditional Chinese Taiwan-traveler feature panel.
- Updated all three homepage stylesheet cache keys to `20261114-visual-batch3`.
- Preserved photo subjects, attribution text/links, routes, article copy, canonical/hreflang, metadata, JSON-LD, analytics and affiliate destinations.
- Verification is pending on this exact head: build, technical audits and Playwright screenshots at 360/390/768/1280. PR #406 remains Draft; no merge or deployment.


## Homepage design batch 4 — 2026-11-14 (10 coordinated refinements)
- Unified hero composition, copy width and headline wrapping across EN / JA / Traditional Chinese.
- Clarified hero primary/secondary actions and improved touch/keyboard states.
- Improved search field affordance, focus visibility and minimum touch target.
- Aligned desktop header logo, navigation and utility controls.
- Refined discovery shortcut icon/label alignment and focus states.
- Improved editorial bento card layering, title and photo-credit placement.
- Strengthened booking/planning card hierarchy, hover and focus treatment.
- Standardized destination photo caption behavior and image container sizing.
- Refined seasonal event and FAQ card typography, rhythm and interaction.
- Added responsive adjustments for narrow phones and CJK line wrapping; bumped all three homepage stylesheet cache keys to `20261114-visual-batch4`.

Preserved existing images, attribution records, page copy, routes, canonical/hreflang, metadata, JSON-LD, analytics and affiliate destinations. Verification on this exact head is pending; keep PR #406 Draft and do not merge/deploy before CI and visual QA.


## Busan Now winter refresh — 2026-11-14
- Replaced the English homepage's Bukangi-first Busan Now feature with a seasonal visitor-interest feature covering Millak Luce Festa, Busan Christmas Village and Haeundae Light Festival; added equivalent native Japanese and Traditional Chinese sections.
- Expanded the existing Things to Do in Busan guide in EN / JA / zh-TW with five useful experiences: three official winter events, ARTE MUSEUM Busan and Haewol Observatory.
- Added verified date windows, admission status, official information links and map links; avoided presenting generic Gwangalli photography as festival imagery.
- Added adjacent attribution for the Gwangalli Beach and Gwangan Bridge photo (Masterhatch, CC BY-SA 4.0), and refined the responsive Busan Now feature layout.
- Updated the shared search index tags and November acquisition playbook with verified facts and editorial guardrails.
- Previous homepage design batch 4 exact-head Technical SEO workflow `43525561647` passed. The Busan Now refresh is a later change and still requires its own CI and visual QA.
- These new commits are additional to merged PR #406 and need a separate PR against main; do not treat them as deployed.


## Evergreen Busan experiences — 2026-11-14
- Added a three-card editorial discovery row to EN / JA / Traditional Chinese homepages: Yeongdo coast, Busan night views and BTS public fan route.
- Expanded all three Things to Do in Busan guides with dedicated Yeongdo coastal walk, night-view and BTS route sections, localized for Japanese and Traditional Chinese readers.
- Added official tourism references, map links, residential-neighborhood etiquette, and explicit seasonal Saturday schedule for the Gwangalli M Drone Light Show.
- Added three verified Wikimedia Commons photos with visible author/license credits; responsive desktop grid becomes a swipeable snap rail on mobile.
- Expanded search-index keywords for Yeongdo, Hwangnyeongsan, Cheonghak Reservoir, Gwangalli drone show and BTS fan searches.
- This is a stacked follow-up to Draft PR #407; its base is the #407 branch so the two batches can merge in order without conflicting homepage edits. No merge or production deployment.
- Exact-head CI and screenshot QA pending.

- Added the Gwangalli M Drone Light Show to Busan Now in all three locales with the 2026 winter Saturday times (19:00 / 21:00), free admission note, official schedule link and weather-change caveat.
- Registered the Huinnyeoul (Choi2451 / CC0 1.0) and Gwangalli night (Carey Ciuro / CC BY 2.0) images in `assets/data/image-credits.json` after license verification; social metadata for the expanded guide now matches its new subject coverage.
- Initial exact-head build passed; strict audit identified two missing image registry records. Registry entries and Busan Now callouts have now been corrected; rerun CI before considering this batch verified.


## Visitor-question content batch — 2026-11-14 (ChatGPT)

### Completed
- Updated existing transit-card pages in English, Japanese and Traditional Chinese with the 2026 Busan city-bus ZeroPay QR payment distinction, fare and transfer limitations, practical physical-card advice and official links.
- Added a localized Jagalchi chojangjib explainer to all three language versions, including the first-floor purchase / second-floor dining sequence and a clear warning that table and preparation fees vary by venue.
- Added a localized rainy-day indoor shortlist to all three versions, linking ARTE MUSEUM Busan, F1963 and Spa Land official sites and prompting visitors to confirm current hours and admission conditions.
- Updated the November acquisition playbook with a verified follow-up queue for Geumjeongsanseong, Mipo Station, Songdo cable car, milmyeon and BIFF Square.

### Verification and source notes
- Official Busan City notice confirms ZeroPay QR payment on city buses from September 21, 2026; KRW 1,700 per passenger; no transit-card transfer discount. This is not a metro-gate payment method: https://www.busan.go.kr/eng/bsnews01/1758410
- Visit Busan describes transit passes and top-up options: https://www.visitbusan.net/en/index.do?menuCd=DOM_000000303012002000
- Busan Metro publishes transfer conditions: https://data.humetro.busan.kr/homepage/english/page/subLocation.do?menu_no=100601040202
- Busan City describes Jagalchi's first-floor seafood and second-floor chojangjib arrangement: https://www.busan.go.kr/bige/food/view?bbsNo=10&dataNo=70537&srchCl=Food
- Code updated; exact-head CI and page-level browser QA still required. PR #408 remains Draft, stacked on #407; no merge or deployment.
# Go2Busan Contributor Handoff

Use this file as the shared continuity point for the project owner, ChatGPT, and Claude. Keep the active task and blockers current; preserve long-term decisions in DECISIONS.md.

## Working agreement

- ChatGPT leads product/marketing, prioritization, SEO, content strategy, research, review, and continuity. It should directly perform useful supported work, including GitHub issues, documentation, editorial work, and safe repository changes/PRs.
- Claude handles code-heavy implementation, local builds, automated audits, visual QA, and deployment preparation when available.
- Claude usage exhaustion must not stop the project: ChatGPT continues tasks it can perform and leaves engineering-only work queued here and in GitHub.
- Owner's short continuation command: “읽고 진행해”. Recover priorities from this workspace and GitHub; do not ask the owner to repeat context or paste long prompts.
- Be precise about execution: an issue is assigned work, a PR is proposed work, a merged commit is repository work, and a verified production SHA is deployed work. Never conflate them.
- No merge, deployment, secret change, paid activation, or irreversible action without explicit owner approval.

## Historical handoff — 2026-11-06

### Active priorities
1. Claude: inspect and report on issue #272, including whether a safe Claude Code GitHub workflow can be configured with the available repository permissions/secrets. Do not imply an autonomous Claude runner exists until verified.
2. Claude: inspect PR #269, current checks, mergeability, and documented SEO/mobile audits. Do not merge.
3. Claude: implement the free Google Maps Embed MVP described in issue #273. The map must show only Go2Busan-curated, verified/review-status-labelled places—not every Busan venue. Provide place cards, area/category discovery where supported, and Google Maps directions links. Avoid paid Maps JavaScript/Places/Directions APIs.
4. ChatGPT: continue product decisions, curated-place data review, content/SEO improvements, and safe GitHub work without waiting for Claude.

### Constraints
- Read AGENTS.md, CONTENT_GUIDELINES.md, and the shared workspace before repository changes.
- Do not invent addresses, coordinates, hours, prices, visits, map markers, or deployment status.
- Keep mobile UX first and preserve existing URLs and multilingual SEO.
- Use focused branches and PRs; run documented build and audits before review.
- Do not merge or deploy without explicit project-owner approval.

## Handoff template

### Date and contributor
[YYYY-MM-DD — name/agent]

### Completed
- [Specific changes and links]

### Verification
- [Commands/tests and outcomes]
- [Visual checks and viewport sizes]
- [PR number and commit SHA]

### Open issues / blockers
- [Issue, impact, owner]

### Recommended next action
- [One clear next step]

### Approval needed
- [Any merge, deployment, spend, partner, or policy decision]


## Owner-controlled execution — 2026-11-07 (ChatGPT)

- Paused the recurring Go2Busan weekly automation at the owner's request.
- Added an explicit owner-invocation / immediate-stop gate to `CLAUDE.md` on the #297 branch. Do not mention or trigger Claude unless the owner explicitly requests it for a specific task.
- Updated EN/JA/zh-TW social and structured descriptions and all three search-index entries so the six-place guide consistently includes Gaya Park pork soup.
- Latest known build result: `sh scripts/build-static.sh` passed in Claude's report. Technical SEO audit workflow is `action_required`; no successful CI audit result is confirmed. 360/390px remains unverified.
- PR #297 remains open; do not merge or deploy without owner approval.


## Historical handoff — 2026-11-07 (ChatGPT, PR #297 mobile navigation)

### Completed in branch `chatgpt/jangjeon-gayapark-gukbap`
- EN/JA/zh-TW intro decks now reflect the six included recommendations, including Gaya Park pork soup.
- JA and zh-TW quick-jump menus now include all six restaurant sections; each fragment target was checked against an existing section ID.
- Added a <=680px horizontal-scroll treatment for article quick-jump links to keep navigation compact on mobile.

### Verification and release boundary
- Technical SEO audit success is confirmed for prior head `8887e94c54f2ae1fc3fbe699a40a17250fc86f89` only.
- Latest head is `d981226a176dacb398ff162f1a58640133e918af`; no CI checks are currently reported for this head. Fresh build and 360px/390px viewport/overflow checks remain unverified.
- PR #297 is open. Do not merge or deploy without explicit owner approval.


## Handoff update — 2026-11-07: search visibility + Nampo food

- Do not report that search impressions are increasing. The owner's latest shared Search Console report (Nov 3) had 0 clicks/0 impressions for 28 days and still showed data processing. No newer GSC data is available in the current session.
- Render HTTP request metrics for the last 30 days returned an empty series. Public `site:go2busan.com` search spot-check did not return a clear domain result; this does not prove deindexing.
- Sitemap audit: 167 URLs, zero hreflang links pointing to a URL absent from the sitemap; 26 entries lack alternates and should be reviewed based on whether translations exist.
- PR #297 branch adds Nampo Jjukkumi, 18beon Wandangjip (BIFF Square branch) and Kkangtong Golmok Halmae Yubu Jeongol Main Store to EN/JA/zh-TW Nampo neighborhood guides; Google Maps links and translated search-index tags added. No hours/prices asserted.
- Basic validation passed for language attributes, restaurant name presence, in-page anchors and JSON syntax. Fresh build/mobile/CI verification still pending.
- Latest known PR head `52969674e03a053c9c6fc6dfcdd898d0b4443104`; PR open, unmerged. Do not merge/deploy without explicit owner approval.


## Historical handoff — practical local-experience batch (2026-11-14, ChatGPT)

### Completed in branch content/busan-practical-guides-20261114
- Milmyeon guide (EN / JA / zh-TW): added first-time order and seasoning tips, Korean phrases and dietary notes; updated SEO titles/descriptions.
- Geumjeongsanseong village food guide (EN / JA / zh-TW): attributed black-goat charcoal grill, duck bulgogi, native chicken, acorn jelly and seasonal mountain greens to the specific Sanseongjip listing on Visit Busan; linked the Busan City makgeolli page separately. Added the official-source discrepancy for bus 203 / 90 stop names and a same-day confirmation caveat.
- Things to Do in Busan (EN / JA / zh-TW): added Mipo Station transit-first access and a 15–20 minute walking buffer, grounded in operator and Visit Busan descriptions.
- Songdo Beach guide (EN): added live operating-status and seasonal-hours checks for the marine cable car, including bad-weather suspension caveat.
- Search-index title/summary alignment for the revised Geumjeongsanseong food copy remains pending with Claude; existing route and locale URLs are unchanged.
- Social copy pack created at content/social/2026-11-14-practical-local-experience-drafts.md. It is not scheduled or approved.

### Required before merge
1. Run exact-head technical SEO / build workflow and inspect every job.
2. Verify the nine localized guide pages and Songdo guide return correct content and canonical/hreflang tags.
3. Validate all outbound official links.
4. Review mobile typography and heading wrapping at 360 / 390 px; no screenshot QA has yet been performed.
5. Confirm all external photo assets are licensed and credited before producing the Instagram cards.
6. Keep PR Draft; do not merge or deploy without owner approval.


## Active focused fix — Busan Now winter block (2026-11-14)
- Branch: `fix/busan-now-contrast-event-images-20261114`
- Contrast updated to warm light panel / dark text and clear event date rows; mobile poster sizing is constrained to avoid cropping.
- Official Christmas Village Busan 2026 poster located on Market Chango's event page and referenced in homepage feature.
- Rights blocker: organizer page does not publish image reuse/commercial license terms. Registry status is `needs_review`; do not merge/deploy until permission is documented or replace with a commercially licensed image.
- Current event dates cross-checked against Busan City event calendar and the Christmas Village organizer page.
- Remaining QA: exact-head CI and screenshot review at 360/390/768/1280.


## Winter event image licensing review (2026-11-14)
- Candidate set: 2026 Millak Luce Festa Suyeong District illustration (via Haps, Nov 12); 2026 Haeundae Light Festival official Busan City poster; Christmas Village Busan 2026 organizer poster.
- No candidate is cleared for reuse based only on public visibility. Confirm explicit rights before local hosting / commercial use.
- Millak 2025 official gallery photos are KOGL Type 2 (non-commercial use prohibition), not appropriate for commercial reuse.
- Current homepage draft retains the Christmas Village 2026 poster as `needs_review`, with visible source attribution. Do not merge/deploy without permission or a verified alternative.
- Corrected the image credit's nested-anchor HTML. SEO audit for the prior exact head passed; rerun after this commit. Responsive screenshot QA remains outstanding.


### Current task handoff — Busan Now contrast
- Work branch: `fix/busan-now-contrast-current-main-20261114`.
- Contrast-only CSS refresh is based on current `main`; current Wikimedia Gwangalli night image and attribution are retained.
- Earlier PR #413 is stale/conflicted after intervening main integrations. Do not merge #413; it also contains a poster whose commercial reuse rights are unconfirmed.
- Before merge: inspect exact diff, run CI on the latest head, and complete responsive visual QA at 360 / 390 / 768 / 1280. Do not deploy until those checks pass.


## Current homepage design task — image-led mobile batch 5 (2026-11-14)

- Branch: `design/homepage-image-mobile-batch-20261114`.
- Applied ten coordinated shared CSS refinements across EN / JA / Traditional Chinese homepages: hero photo/overlay and viewport sizing, headline wrapping, CTA touch/focus, search focus, discovery shortcuts, editorial photo-credit legibility, experience image proportions/swipe sizing, conversion-card reflow, and winter/FAQ compact-width behavior.
- Stylesheet cache key bumped to `20261114-visual-batch5` on all three homepage entry points.
- Existing image sources and credits are unchanged; no rights-unverified seasonal poster is included.
- Static source review only; no browser screenshot claim. Exact-head CI and 360 / 390 / 768 / 1280 visual QA remain outstanding.
- Keep PR Draft; do not merge or deploy without explicit owner approval.


## Image rights correction — 2026-11-14

- In Draft PR #421, replaced the English homepage's rights-unverified Market Chango Christmas Village poster with the verified Wikimedia Commons Gwangalli night photograph already used on JA / zh-TW homepages.
- Credit: Carey Ciuro, CC BY 2.0; the visible credit links to the license. The photo is presented as a Busan night atmosphere image, not as an event-specific festival photograph.
- Original organizer poster remains `needs_review` in the image registry and is excluded from homepage markup.


## Homepage design batch 6 — 2026-11-14

- Continued on `design/homepage-image-mobile-batch-20261114`, PR #421.
- Added ten shared CSS refinements: hero image fallback; mobile 3×2 shortcut grid; horizontally scrolling search suggestion chips; high-contrast live search results; editorial bento text contrast; distinct experience-photo focal crops; seasonal-event image aspect/overlay; Busan Now photo-credit legibility; thumb-sized shortlist/map controls; neighborhood photo and FAQ mobile/keyboard refinements.
- No new image assets or unverified image sources introduced.
- Static source checks only; latest exact-head CI and responsive screenshot QA remain required. Keep Draft; do not merge/deploy without explicit owner approval.


## Historical handoff — growth, measurement and mobile performance (2026-11-14, ChatGPT run 8)

### Completed / verified
- GSC baseline (final, 2026-10-15–11-11 PT): 453 impressions / 3 clicks overall; Taiwan 50 / 0 / pos 19.4, US 39 / 0 / 29.7, Japan 26 / 0 / 8.0. Mobile accounts for 319 impressions and all three clicks. Market samples remain small.
- GA4 baseline (2026-10-17–11-13 KST): 47 sessions / 8 active users / 68.1% engagement; 5 `affiliate_click` events / 3 users; transactions and purchase revenue 0. Analytics stream created Nov 2, opt-in measurement; country report only returned South Korea. `(not set)` is 4 sessions (8.5%); custom dimensions 0.
- Current site crawl `d1645faf-a25e-4510-b8ea-f27dabf72f31`: 50/50 pages crawled, 186 URLs not reached because of the page budget, 0 HTTP errors and 0 missing-alt findings. Ten non-critical SEO/heading findings.
- Lighthouse on that audit: 7/20 checks completed; 13 returned `INSUFFICIENT_CREDITS`. EN homepage mobile LCP 5.35 s / performance 79 / CLS 0.0155; desktop LCP 1.68 s / performance 92. Mobile lab trace estimates 9.87 MB total payload and 1.66 MB image-delivery savings; render-blocking resources estimate 630 ms. Accessibility findings include color contrast, touch-target size and accessible-name mismatch.
- GitHub main and Render latest live deploy commit: `840c332d79edac1c55ccbd763d1087945011c167`; deploy `dep-dbru5t6i0phs73bihth0` finished live at 04:26:39 UTC. Render auto-deploy is off. Direct public `/version.txt` and homepage fetch could not be independently read in this run.
- PR #414 reports 14 CI audits passed and 576 Playwright checks across 144 changed pages at 360/390/768/1280 with zero reported issues. #416 and #418 are merged integrations. No open PRs were returned by PR search.

### Remaining limitations / blockers
- GSC country samples are small; page/query row coverage is incomplete. Do not infer a market-level CTR problem from a handful of impressions.
- GA4 is consent-gated and only one organic session is visible in the 28-day window; GSC–GA4 join matched 1 of 43 candidates. Affiliate clicks are not partner bookings or revenue.
- Lighthouse credit exhaustion prevented JA homepage and 13 other device/page results. No 360/390/1280 browser screenshots were captured in this run.
- Public site HTTP access was unavailable to the direct web/container clients; Render's deploy record is the production commit evidence.

### Recommended next action (Claude technical lane)
1. Reproduce the EN homepage mobile LCP with a credit-backed Lighthouse run and inspect the LCP element and network waterfall; current lab estimate is 5.35 s.
2. Reduce the homepage's 9.87 MB mobile payload, especially the image candidates with estimated 1.66 MB savings; preserve source/license credits and use correctly sized responsive assets.
3. Inspect render-blocking homepage CSS and the Google Fonts request (estimated 630 ms savings); avoid regressions to the current hero preload and layout.
4. Resolve homepage contrast, touch-target and accessible-name findings, plus the generic “Learn more” disclosure link; validate keyboard and screen-reader names.
5. Re-run representative EN / JA / zh-TW mobile and desktop Lighthouse checks and visual QA at 360 / 390 / 1280. Keep all work in an independent Draft PR; no merge or deploy without owner approval.

### Approval boundary
- No merge, production deploy, external SNS publication/schedule change, GA4 consent or measurement-ID change, secret/token change, partner contract, paid activation, or personal-data collection was performed.


## Homepage mobile payload — Claude technical lane (2026-11-15)

- Branch `perf/homepage-lazy-backgrounds` (Draft PR, owner approval required before merge).
- Finding: on EN/JA/zh-TW homepages ~27 CSS background photos (`.trend-image` guide cards at ~9,900px+ and `.seasonal-event-photo`) were requested at first load, competing with the hero. Wikimedia `Special:FilePath?width=1000/1600` also rounds up to 1280/1920 px thumbnails (e.g. hero 1000 → 1280px, 208 KB; 960 → 118 KB) and adds a redirect per image.
- Change: small inline head script adds `html.g2b-bg-lazy` only when IntersectionObserver exists; those backgrounds load once within 900px of the viewport. No-JS and print keep the original behaviour. Google Fonts stylesheet now loads via `preload` + `onload` (with `<noscript>` fallback) instead of render-blocking.
- Local Playwright (external hosts blocked): images requested at load 29–31 → 7–9 (EN/JA/zh-TW, 390/1280); after scrolling every card background is applied; no-JS path unchanged. All audits + 47 SNS tests pass; no new layout overflow (existing 1280 hero-backdrop / 360–390 button wide-element notes are unchanged from main).
- Not changed (design/quality decisions for ChatGPT/owner): hero image width steps, switching to direct thumb URLs, image choice.


## Accessibility — keyboard access to wide tables (Claude, 2026-11-15)

- axe-core check (EN/JA/zh-TW homepages and key guides, 390/1280): 44 `.table-wrap` horizontal-scroll containers on 37 pages could not be reached by keyboard (`scrollable-region-focusable`, serious).
- Fix: `tabindex="0" role="region"` plus a localized `aria-label` (Scrollable table / スクロールできる表 / 可左右捲動的表格). Keyboard arrows now scroll the table, and the default focus outline is visible. No visual change otherwise.
- Remaining axe findings for ChatGPT (design lane):
  - Colour contrast: e.g. homepage `.showcase-primary` white on #e97861 = 2.86:1; `.showcase-kicker` #d36552 on #faf8f4 = 3.44:1.
  - Breadcrumb links are only 1.6:1 against the surrounding text (`link-in-text-block`).
  - Nested `aside` landmarks.
- Instagram: a local layout probe of all 37 upcoming v2 posts passed. The stale `ig-fresh15-1125-jp` QA failure (rendered 2026-11-12, before the copy fix) re-renders automatically within 36 h of its publish time.


## Handoff — issue #455 luggage cover/metadata (2026-11-15)

- Metadata work is already on main; remaining optional item is intrinsic `width`/`height` for the cover. Add the verified Commons dimensions to `content/images/cover-photos.json` (and emit them in `scripts/enhance-images.mjs`) once someone can read the file page. Do not use an unlicensed KTX locker photo.
- Visual QA at 360/390/1280 and LCP/CLS measurement are still outstanding.


## Winter-night events and foreign-taxi clarity — 2026-11-15 (ChatGPT content batch)

### Ten content pages updated
1. EN / JA / zh-TW winter travel guides: added Haeundae Light Festival hours and opening ceremony, Gwangalli winter drone-show schedule and laser-session distinction, Gwangbok-ro Street Festa date/time, and a caution against assuming a same-evening transfer is comfortable.
2. EN / JA / zh-TW late-arrival guides: clarified that k.ride's Google / Apple / email sign-up options do not guarantee every overseas phone number will pass verification without another step; advised testing registration and payment before travel. Clarified that the app documents automatic post-ride payment, not an assumed switch to direct driver payment.
3. EN / zh-TW Gwangalli drone-show guides updated; a new JA guide created to close the missing Japanese-language page.
4. EN winter lights guide updated with Haeundae 18:00–23:00 hours, 11/28 18:00 lighting ceremony, Gwangalli drone show, and Gwangbok-ro Street Festa 12/5 16:00–20:00.

### Official facts used (checked 2026-11-15)
- Busan City event listing and MCST: Haeundae Light Festival 2026-11-28 to 2027-01-10, 18:00–23:00, free; lighting ceremony 11/28 18:00.
- Busan City November drone programme: 11/21 laser session and 11/28 regular drone programme; winter Saturday sessions 19:00 and 21:00.
- Official drone-show organizer: first/third Saturday laser format, 24-minute sequence (6-minute opening laser, about 14-minute drone segment, 4-minute closing laser); regular drone show about 12 minutes. December 5 and 19 are described only as expected dates under the recurring rule pending the monthly programme.
- Visit Busan / Busan City: Gwangbok-ro Street Festa 12/5 16:00–20:00; separate Balcony Music Show listing includes 11/28 19:00–21:00.
- k.ride official service page and app listing: Google / Apple / email or social sign-up options, foreign-card / mobile payment support, and automatic payment after ride. Neither source guarantees no phone/device verification for every foreign number.

### Editorial safeguards
- Gwangbok-ro's 2026–27 lighting period is specified as a **planned** 2026-12-04–2027-01-31, 17:30–22:30 window in Jung-gu's 2026-09-08 re-notice. PR #487 is merged and deployed on main `e3a0f1616c43d5dcb9589b7eb22b62f7ad4535d3`; the period remains a procurement / operations schedule, not the final visitor programme. Ceremony, performances, admission and parking remain unconfirmed; recheck the latest district notice before travel.
- December laser dates are labelled expected, not confirmed, until the monthly programme is published.
- No fixed metro last-train time or Nampo-to-Gwangalli transfer duration was invented. Users are directed to check the route and last service for their destination.
- VisitKorea's separate Haeundae event page currently shows a conflicting date range; the article cites the newer Busan City and MCST listings for this edition and flags the conflict.
- No drone-show photo was copied from KOGL Type 2 / non-commercial sources. Existing verified imagery remains; replace only after confirming commercial-use rights and location accuracy.

### SEO and release
- Added Japanese drone-show page, reciprocal EN/JA/zh-TW hreflang links, sitemap entries, search-index entries, and Japanese guide-directory link.
- PR #487 was merged and deployed; Render run #43784672075 verified live SHA `e3a0f1616c43d5dcb9589b7eb22b62f7ad4535d3` and all 229 sitemap URLs returned HTTP 200. No SNS publishing or schedule change was made.
- Browser screenshot QA at 360 / 390 / 768 / 1280 remains unperformed.


## Historical handoff — GoodDay Unse K-culture cards (2026-11-15, ChatGPT)

### Completed
- Opened Draft PR #471 for issue #470: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/471
- Added six contextual placements across EN / JA / zh-TW existing culture-related guides, two per language.
- Added localized card copy and restrained mobile-first styling. Links use the exact GoodDay Unse locale destinations and agreed UTM structure.
- Existing global navigation, canonical/hreflang, sitemap, search index, JSON-LD, analytics consent and affiliate URLs were left untouched.

### Verification still required
1. Run `sh scripts/build-static.sh` and every audit listed in `.github/workflows/seo-audit.yml` on the exact PR head.
2. Verify every linked GoodDay Unse destination returns HTTP 200 and retains UTM parameters after redirects.
3. Browser QA at 360 / 390 / 768 / 1280 px for card wrapping, contrast, focus visibility and existing booking CTA hierarchy.
4. Confirm card placement and localized wording in rendered EN / JA / zh-TW pages.

### Release boundary
- PR #471 is Draft and unmerged. No production deployment, site-wide placement, or reverse-direction GoodDay Unse → Go2Busan change was made.
- Owner approval is required before merge/deployment.


## Owner-requested revision — GoodDay Unse card priority (2026-11-15)

### Changes made to Draft PR #471
- All six cards now lead with **2027 New Year fortune**, followed by **Saju**. Tarot removed from all six cards.
- EN: `/en/2027/` then Saju-based Korean-name experience at `/en/korean-name/`.
- JA: `/ja/2027/` then Saju-based Korean-name experience at `/ja/korean-name/`.
- zh-TW: `/tw/2027/` then dedicated `/tw/k-saju/`.
- Tracking: each destination uses `utm_source=go2busan&utm_medium=referral&utm_campaign=kculture_card&utm_content=<page-slug>-2027` or `<page-slug>-saju`.
- Six placements and article-end positions preserved. Primary 2027 link has stronger visual emphasis.
- Typography enlarged: eyebrow 11px, descriptive copy 14px, links 13px.

### Claude verification checklist
1. Verify every new destination returns HTTP 200, correct locale and valid page content; verify UTM parameters survive redirects.
2. Run `sh scripts/build-static.sh` and every command in `.github/workflows/seo-audit.yml` on the latest PR head.
3. Inspect rendered cards at 360 / 390 / 768 / 1280 px, including text wrapping, tap targets, contrast, and article-end placement.
4. Confirm exactly six cards, two per locale; no tarot URLs remain in these cards; 2027 link precedes Saju link.
5. Keep PR #471 Draft until owner approval. Do not merge or deploy.

### Separate follow-up proposal — GoodDay Unse
- Create dedicated localized Saju pages at `/en/k-saju/` and `/ja/k-saju/`, modeled on the existing `/tw/k-saju/` experience but with natural English and Japanese localization.
- Once live and verified, replace the EN/JA Korean-name second links in Go2Busan PR #471 with those dedicated Saju URLs, retaining the `-saju` UTM suffix.
- This follow-up is not included in the current Go2Busan PR and must be tracked separately in the GoodDay Unse repository.


## Haeundae local food expansion — 2026-11-16

- Branch: `content/haeundae-local-food-20261116`.
- Existing EN / JA / zh-TW Haeundae food guide pages expanded in place with two bokguk specialists (Geumsubokguk and Park Okhee Halmaejip Original Bokguk) and one local-recommended gukbap stop (Haeundae Wonjo Halmae Gukbap).
- Confirmed Wonjo Halmae Gukbap address: 33 Gunam-ro 21beon-gil, Haeundae-gu, Busan. Similar nearby listing at number 27 is not the same address; copy tells visitors to verify number 33.
- Licensed generic Busan bokguk photo added with CC BY-SA 3.0 attribution; it is not presented as a restaurant-specific photograph.
- Updated `assets/data/search-index.json`, `assets/data/image-credits.json`, `scripts/generate-busan-map.py`, and generated `guides/busan-map/index.html` (30 places).
- Required QA: run `python3 scripts/generate-busan-map.py` and confirm no generated diff; run `sh scripts/build-static.sh` and every workflow audit; validate new Visit Busan / Google Maps / DiningCode links; inspect 360 / 390 / 768 / 1280 px. Keep PR Draft; no merge/deploy without owner approval.


## Gwangbok-ro planned lighting schedule — 2026-11-16

- Official Busan Jung-gu re-notice dated 2026-09-08 specifies a **planned lighting period of 2026-12-04 to 2027-01-31, 17:30–22:30**, covering Gwangbok-ro, Gwangbokjungang-ro and hillside-road sections in Bosu-dong, Daecheong-dong and Yeongju-dong.
- This is a procurement / operations schedule, not the final visitor programme. Do not imply that the lighting ceremony, performances, admission, parking or all visitor arrangements are confirmed. The notice allows changes; recheck the district's latest public announcement before travel.
- Official e-minwon notice: https://eminwon.bsjunggu.go.kr/emwp/gov/mogaha/ntis/web/ofr/action/OfrAction.do?context=NTIS&homepage_pbs_yn=Y&jndinm=OfrNotAncmtEJB&method=selectOfrNotAncmt&methodnm=selectOfrNotAncmtRegst&not_ancmt_mgt_no=30073&subCheck=Y
- PR #487 was merged by the repository owner at 2026-11-16 10:09 KST (merge commit e3a0f1616c43d5dcb9589b7eb22b62f7ad4535d3): https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/487
- Merged PR head 74c9a2297903eb0bb29a066bea6570d94b3f536e; exact-head Technical SEO audit #1536 passed. Render deploy run #43784672075 succeeded; production version.txt matched main e3a0f1616c43d5dcb9589b7eb22b62f7ad4535d3, cached entry pages matched, and all 229 sitemap URLs returned HTTP 200.
- The planned lighting period is now live in EN / JA / zh-TW, but it remains a procurement schedule rather than the final visitor programme. Browser screenshot QA at 360 / 390 / 1280 was not performed.
- No new event photo was added; current-edition image rights were not verified. Browser QA at 360 / 390 / 1280 remains pending.


## Historical handoff — local research content batch (2026-11-16)

- Branch: `content/busan-local-research-batch-20261116` (base main `e3a0f1616c43d5dcb9589b7eb22b62f7ad4535d3`).
- Scope: taxi-app practical details in EN/zh-TW taxi comparison and JA late-arrival guide; hagfish history/photo in EN/JA/zh-TW food-story hubs; Beomeosa/Geumjeongsanseong transport clarification in EN/JA/zh-TW Beomeosa food guides.
- Image: Haeundae Market hagfish photo by Junho Jung, Wikimedia Commons CC BY-SA 3.0. Caption and image registry updated; do not describe it as a specific restaurant photo.
- Fact boundaries: k.ride does not guarantee registration without a phone number or extra verification; automatic post-ride payment only. Bus 90 serves Beomeosa; bus 203 and Geumjeong Village Bus 1 are separate Geumjeongsanseong approaches. Gijang jipbul gomjangeo is a distinct straw-roasted style.
- Localized search-index summaries and tags now include hagfish/kkomjangeo search terms in EN/JA/zh-TW. Next: run build and full relevant audits, review exact diff and verify responsive layout/image loading. Keep PR Draft; do not merge or deploy without owner approval.


## Production verification — 2026-11-16 10:12 KST

- PR #485 merged by owner at 10:09 KST (merge commit cbd7df752dd31a8e0735ac140a1c43ce15dab41a). Jagalchi / Millak comparison is live in EN / JA / zh-TW. The Millak Waterside Park alcohol-free answer links Suyeong-gu's official report documenting the 2023-05-23 designation notice and 2023-07-01 effective date.
- PR #487 merged by owner at 10:09 KST (merge commit e3a0f1616c43d5dcb9589b7eb22b62f7ad4535d3). Gwangbok-ro planned lighting dates and caveats are live in the existing EN / JA / zh-TW winter guides; no new festival URL was created.
- Render run #43784672075 completed successfully: live version.txt matched main, cached entry pages matched, core endpoints returned HTTP 200, and all 229 sitemap URLs returned HTTP 200.
- Main audit #1538 passed; 12 zh-TW sitemap omissions and 6 non-reciprocal hreflang warnings remain in issue #365. Branch-protection enforcement remains unverified / apparently off in issue #474.
- No 360 / 390 / 1280 browser screenshot QA was performed. No GA4 / GSC query or SNS schedule change.


## Map generator consistency — 2026-11-17

- PR #498 (Draft): https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/498
- Use `python3 scripts/generate-busan-map.py` as the only map-generation command. It now writes EN, JA and zh-TW from the same canonical `P` list.
- The localized generator has 30 JA descriptions and 30 zh-TW descriptions, and maps localized guide paths before applying section fragments. It preserves valid anchors for common localized guide slugs and uses the actual `haeundae-food-guide` slug.
- JA/zh-TW map metadata now says 30 places; map cards and CollectionPage ItemList URLs use the corresponding localized guides where available.
- CI now runs the one-command generator twice and checks no diff, identical place IDs, and JSON-LD ItemList counts.
- Exact-head CI still pending. Browser checks at 360 / 390 / 1280, map filters and marker interaction remain unverified. No merge or deployment.


### PR #498 technical follow-up — 2026-11-17

- Keep locale-specific map styles. `generate-busan-map-i18n.py` now reads the existing JA/zh-TW style block using a repository-root absolute path, with EN style only as a first-creation fallback.
- Localized guide paths are matched before fragments. Section aliases map EN anchors to real JA/zh-TW IDs; Dongnae localized guide now exposes stable `hurshimchung`, `history`, and `food` IDs.
- zh-TW uses its localized Kkangtong Market and Songdo guides; JA uses the available local-food neighborhood guide for Songdo and explicitly labelled English fallback where no equivalent exists.
- Both localized maps show 30 places and use the same 30-item CollectionPage URL list as the visible cards. The canonical Korean address queries and local badge metadata for the two Haeundae additions match the P dataset.
- CI includes deterministic two-pass generation, ID/count parity, JSON-LD URL parity, local target-file and fragment checks, and fallback hreflang validation. Earlier attempts detected and exposed template/style drift; the latest absolute-path style fix is awaiting exact-head CI.
- Browser QA at 360 / 390 / 1280 and map filter/marker interaction are still outstanding. No merge or deployment.


### Localized map CSS ownership — 2026-11-17

- JA and zh-TW share one verified 2,532-character CSS block, now stored as `STYLE_JA_TW`. Keep this constant and both generated localized pages synchronized when the localized map design changes. EN remains independently styled.
- Current code head at handoff: `a65f5772e458363f19acc8f15264323a3066004c`. Exact-head CI is pending; the earlier dynamic-style attempt failed and should not be treated as final validation.


### EN generator formatting alignment — 2026-11-17

- EN map generator now matches the checked-in EN CSS block boundaries exactly and preserves its three-newline card spacing. JA/zh-TW retain their shared localized CSS and one-newline card spacing.
- Code commit at this handoff: `aa4deda46f901ade40b45f573d4e1772f748b5cd`. CI on this exact code head is pending; do not report the map generator as validated until the no-diff and link/anchor checks pass.


### EN card-spacing parity — 2026-11-17

- EN map cards now use the generator's consistent three-newline separator; the checked-in page has been normalized. JA/zh-TW remain one-newline separators, matching their generator.
- Latest code commit before this note: `b217f347bb9419747dc7d8d4f85d2fd63869b92b`. Exact-head CI pending.


### Validation status — 2026-11-17

- Code head `b217f347bb9419747dc7d8d4f85d2fd63869b92b` passed CI run #1590: deterministic EN/JA/zh-TW generation twice with no diff; 30 matching place IDs; CollectionPage counts and URLs equal visible guide links; every local guide file and fragment exists; English fallbacks carry hreflang; static build and dependency-free audit passed.
- Latest PR head `09d536e3ff6bacc502b618a7e389c273a82d64fc` contains only STATUS/HANDOFF documentation updates after the passing code head.
- PR #498 remains Draft/open. No merge, production deploy, or browser QA at 360/390/1280 has occurred.


## Follow-up illustration status — 2026-11-17
- Draft PR #504 adds original inline SVG taxi-fare illustrations to the EN and zh-TW taxi-vs-subway pages; no third-party image asset or license dependency.
- Exact-head Technical SEO audit run #1622 passed on commit ac0cfff10a8bfcdfbd2dc88f119d116c517f87ad: 242 HTML pages, 6,900 local links, 0 broken local links, 0 missing descriptions/canonicals, 880 hreflang links, 0 sitemap omissions, 49 images in use / 57 registered / 9 warnings / 0 strict errors.
- PR #504 remains Draft and is not deployed. Responsive browser QA at 360 / 390 / 768 / 1280 and actual screenshots are still pending. Do not claim visual QA passed.


## Handoff — restaurant queue guidance (2026-11-18)

- Draft PR #524: https://github.com/xkrrudfbs45-afk/busan-travel-guide/pull/524 (branch `content/restaurant-queue-help-20261118`).
- Changed existing EN / JA / zh-TW neighborhood food guides only; no new URL. Added queue-app troubleshooting, timing strategies, Korean phrases and etiquette. See `docs/ai-workspace/RESEARCH-RESTAURANT-QUEUES-2026-11-18.md` for editorial guardrails and next research priorities.
- PR is Draft. No CI run or combined status was available at handoff; exact-head build / Technical SEO and responsive browser QA at 360 / 390 / 1280 remain required. Do not merge or deploy until checks pass and owner approval is present.
- No social content was scheduled or published. Do not claim that app bypass, overseas-card acceptance or staff-assisted registration is guaranteed.


### Validation update — restaurant queue PR #524
- Exact-head Technical SEO workflow #1763 passed on `5b5cf8115585f650f60d9cfcbfa74d2c1fc2ff39`: 245 HTML pages, 7,004 local links / 0 broken, 244 sitemap URLs, 892 hreflang links, 0 canonical omissions, 49 images in use / 57 registered / 9 warnings / 0 strict errors.
- Responsive browser QA at 360 / 390 / 1280 remains pending. PR remains Draft; no merge or deployment.


## Mainland China content expansion — 2026-11-18

- PR #540 branch `feature/zh-cn-mainland-entry-20261118` now includes a second zh-CN article: `/zh-cn/guides/gimhae-airport-to-city/`.
- Content covers airport light rail + Metro Line 2 via Sasang, current airport limousine routes and published fares, taxi selection, late arrivals, luggage and official source links. An original SVG route schematic is labelled as a not-to-scale diagram, not a real map or photograph.
- Guide directory and first-trip guide cross-link to the airport guide; sitemap and `scripts/build-static.sh` smoke checks include the new URL.
- Facts checked 2026-11-18 against Korea Airports Corporation's Gimhae Airport public transport page and Busan Metropolitan City's 2026-01-05 limousine revision notice. Airport source: https://www.airport.co.kr/gimhaeeng/cms/frCon/index.do?MENU_ID=110 ; Busan City notice: https://www.busan.go.kr/eng/bsnews01/1714674 ; VisitKorea transport overview: https://english.visitkorea.or.kr/svc/contents/contentsView.do?menuSn=469&vcontsId=140654
- Exact-head CI has not yet been rerun after these commits. Keep PR #540 Draft. Native Chinese review, 360/390/tablet/desktop visual QA and mainland network reachability are still required. No merge/deploy.


### CI follow-up — airport guide image metadata

- Exact-head run #1837 (head `b954b723370f7c70dcbf33d9670fb871ac9b07b0`) built successfully and passed first-trip checklist and deterministic map-generation checks, but strict image-credit audit found one stale `Gimhae_International_Airport.jpg` OG image URL left in the new page metadata.
- Corrected all remaining references to the already registered LERK / Wikimedia Commons airport-terminal photo (CC BY-SA 4.0). Exact-head run #1838 passed on `ffc9825d43c1a18f6006e98512d8caf4de6a3b95`; docs-only follow-up run #1839 also passed on `c05b3599915901460dce9fb252c7767f3b6a8ad3`.
- Do not report final CI success until #1838 completes. PR #540 remains Draft.


## Handoff — 2026 Busan Taste guidebook cross-check (2026-12-02)

- Busan City's 2026-04-07 release confirms the guidebook's 146-restaurant scope, four languages, chef / ingredient-producer stories, food-alley and local-food context, and QR-based foreign-menu information.
- The official Visit Busan resource page lists the 2026 Busan Taste guide. Its download endpoint returned an application/octet-stream binary in this run; the full PDF and complete 146-name list were not parsed. Do not claim a full guidebook extraction.
- Secondary coverage names eight Gijang entries: candidates 192–198 plus existing candidate 80 탐복 본점. Candidate 80 stays ID 80; no duplicate. The eight-row cross-check is in 2026-busan-taste-guide-crosscheck-2026-12-02.csv.
- The Busan City press-release page shows Korea Open Government License Type 4 for that press release only. The separate guidebook's asset-level license remains unverified. No guidebook image, cover, page, QR screenshot, translated passage or restaurant photo was reused.
- Existing EN, JA and zh-TW neighborhood-food pages now include a short guidebook discovery note and links. Search-index summaries/tags were updated. No new URL, photo, affiliate CTA or social post was added.
- PR #826 remains Draft / Open / Mergeable. PR #828 also changes the Japanese neighborhood-food page; coordinate the merge order and rebase/reapply one branch before merging both.
- Render static site auto-deploy is off. Latest live deploy is status live at main SHA 3fdfc126170f1b5a0b1bb0e81fcd2a4fdd2f96dc. PR #826 is not live. The Render subdomain currently serves the pre-PR Japanese page; custom-domain and version.txt checks were inaccessible.
- Exact-head CI must be checked after the latest documentation commits; earlier run #2956 does not validate subsequent commits.

## Handoff — 2026-12-15 (LINE Pay Taiwan / Jagalchi closure)

- Branch `content/line-pay-taiwan-and-jagalchi-closure-20261215`, Draft PR against main `0a7bb7a8` (live `version.txt` = `0a7bb7a866ccfcab8bf73e8a132342eb6f4205f3` at 11:00 KST).
- Changed: EN `/guides/busan-transit-card/`, JA `/ja/guides/transit-card/`, zh-TW `/zh-tw/guides/transit-card/` (LINE Pay Taiwan at all Lines 1–4 ticket machines since 2026-12-03; gate tap and T-money/Cashbee cash top-up still excluded; July 2027 in-app mobile ticket is a target only; overseas bank-card coverage paragraph now dated 2026-12-15 and scoped to cards). EN `/guides/jagalchi-market-no-surprise-bill/` and the JA/zh-TW equivalents now give the operator's 1st/3rd/5th-Tuesday closure and the dates 15 & 29 Dec 2026, 5 & 19 Jan, 2 & 16 Feb 2027.
- Next candidates from `research/daily-candidates.md` not in this PR: zh-TW food-card additions (Dammiok, Buda Myeonok; prices unpublished, photo rights uncleared) — coordinate with Draft PR #929, which edits `zh-tw/guides/busan-local-food-picks/`; a short Pyongyang-naengmyeon paragraph on the milmyeon pages.
- Not touched: PR #914 (CONFLICTING, Gijang guides), #915, #916, #928, #929. #914 still needs a rebase or a refresh decision.
