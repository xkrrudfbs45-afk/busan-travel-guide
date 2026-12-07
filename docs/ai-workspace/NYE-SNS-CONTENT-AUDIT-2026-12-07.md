# Go2Busan 연말 콘텐츠·SNS 전수 점검 — 2026-12-07

## 1. 범위와 기준

- 기준 main SHA: `4e2a0ae6a251212162dce203b176599251be419d`
- 작업 브랜치: `content/new-year-drone-time-and-return-guide-20261207`
- 확인일: 2026-12-07 (KST)
- 웹 콘텐츠: `busan-new-year-countdown-2027` 및 `busan-winter-travel-guide` EN / JA / zh-TW 총 6개 페이지
- Instagram: 2026-12-07~12-21 현지 날짜 기준 45개 게시물(3개 시장 × 15일)
- Threads: 2026-12-07~12-21 현지 날짜 기준 90개 게시물(3개 시장 × 15일), 별도로 12월 31일 연말 게시물 점검
- 게시물 예약, publish-log, LIVE 변수, 계정 인증정보, 외부 계정은 변경하지 않음. schedule 변경은 Draft PR 제안으로만 반영.

## 2. 공식 일정 반영

부산시 영문 공지(2026-12-03)는 광안리 M 드론라이트쇼의 12월 31일 특별 공연을 **23:50 시작, 1회, 약 12분, 무료, 레이저쇼 포함**으로 안내한다. 12월 토요일 정기 공연(19:00·21:00)과 다른 일정이다. 비·강풍에 따라 취소 또는 지연될 수 있고, 전날 또는 당일 공지를 확인해야 한다.

- 공식 출처: https://www.busan.go.kr/eng/bsnews01/1766064
- 12월 31일 지하철 연장 운행: 2026년분 공식 공지 미확인. 2025년 연장 시간표를 2026–27년 운행표로 사용하지 않음.
- 광안리 상세 교통통제·임시 택시 승차장: 부산시 드론쇼 공지에 세부 정보 없음. 구체적인 통제 구간이나 승차 위치를 단정하지 않음.
- 용두산공원 시민의 종 타종행사: 행사 날짜·장소는 공식 목록에 있으나 시작 시각과 상세 진행, 교통 연장 정보는 별도 확인 필요.
- 용두산공원 행사와 광안리 23:50 드론쇼는 서로 다른 장소다. 두 행사를 연달아 모두 관람할 수 있다고 안내하지 않음.

## 3. 웹 가이드 수정

수정 페이지:
- `guides/busan-winter-travel-guide/index.html`
- `ja/guides/busan-winter-travel-guide/index.html`
- `zh-tw/guides/busan-winter-travel-guide/index.html`
- `guides/busan-new-year-countdown-2027/index.html`
- `ja/guides/busan-new-year-countdown-2027/index.html`
- `zh-tw/guides/busan-new-year-countdown-2027/index.html`

반영 사항:
1. 기존의 광안리 ‘자정·드론 2,000대’ 서술을 부산시 12월 3일 공지 기준 23:50 특별 공연으로 정정.
2. 정기 토요일 19:00·21:00 공연과 12월 31일 23:50 단독 공연을 명확히 구분.
3. 무료·약 12분·레이저쇼 포함·우천/강풍 취소 또는 지연 가능성을 EN/JA/zh-TW에 반영.
4. 부산시 공식 공지 링크를 각 페이지 공식 출처 목록에 추가.
5. FAQ 구조화 데이터와 화면 FAQ의 시간 안내를 일치시킴.
6. ‘연말 지하철 연장 운행 미확인’ 문구 유지. 2025년 운행 시간을 올해 시간표처럼 쓰지 않도록 주의 문구 유지.
7. 귀가 안내에 실제 출발 예정 시각 기준 막차, 버스 배차 간격, 환승, 마지막 도보 구간 확인법을 추가.
8. 행사장 출구 바로 앞 택시 승차를 가정하지 말고, 안전하고 승하차가 허용된 위치를 이용하며 현장 경찰·운영요원 안내를 따르도록 안내.
9. 한국어 숙소 주소, 지도 위치 저장과 휴대전화 배터리 준비를 강조.
10. 겨울 여행 가이드의 ‘연말 특별 공연 미확인’ 문구도 3개 언어에서 정정하고, 새해 카운트다운 가이드와 연결.
11. 새 URL은 만들지 않고 기존 연말·겨울 가이드 안에서 보강. 기존 대표 이미지와 사진 크레딧은 변경하지 않음.

## 4. Instagram 전수 점검

### 12월 7~21일 활성 예약 원고 45개
- 구성: TW 15 / JP 15 / US 15
- 상태: approved + verified 34개, draft + verified 8개, draft + needs_check 3개
- 45/45 게시물: 카드 5장, 장면 프롬프트 5개, AI 일러스트 표기 존재
- 45/45: 각 시장에 맞는 가이드 URL 존재. 언어 경로 오류 0건
- 정확히 같은 캡션 중복 0건
- needs_check 3개는 태종대 Danubi 열차 상태 관련 원고(US/JP/TW). 열차 운행과 임시 셔틀의 현재 상태가 서로 다른 자료에서 충돌하므로 계속 보류.
- 12월 8일 크리스마스 빌리지 원고 3개(US/JP/TW)의 주말 입장시간을 분리해 명시:
  - 목·금 16:00–22:00
  - 주말 11:00–15:00 및 16:00–22:00 (15:00–16:00 신규 입장 불가)
  - 12월 24~25일 11:00–22:00
  - 12월 8일 휴관, 다음 운영일 12월 10일
- 12월 31일 연말용 Instagram 캐러셀 3개(US/JP/TW)를 추가했으나 모두 draft / needs_check. 세 언어의 공통 배경 아트 세트로 등록하고, 출처 레지스터에 부산시 공지 및 재확인 시점을 추가. Instagram 회귀 테스트의 게시물 수 기준도 129→132로 갱신. 현지 시간 정오 예약 시각만 제안했고 승인하지 않음.
- 연말 캐러셀은 각 5장, 5개 장면 프롬프트. 광안리 해변·광안대교·드론·레이저·겨울 바람·귀가 지도 장면을 각 시장 언어에 맞게 구성. 불꽃놀이를 그리거나 확정 프로그램으로 표현하지 않음.

### 이미지 검수 한계
- 이번 작업에서 새로 추가한 것은 이미지 장면 프롬프트와 카드 카피다. 실제 JPEG 렌더링과 사람의 시각 검수는 수행하지 않음.
- 12월 7~21일 기존 45개 원고의 모든 JPEG에 대한 최신 QA 산출물은 이번 점검 경로에서 확인하지 못함. 이전 12월 6일 점검 문서도 모든 JPEG의 수동 시각 검수가 완료되지 않았다고 기록한다.
- 따라서 이미지 제작 완료 또는 모바일 시각 QA 통과로 표시하지 않음. 게시 승인 전 4:5 비율, 글자 넘침, 카드 간 일관성, 320/360/390px 화면, 장소·활동과 장면의 일치, AI 표기 확인 필요.

## 5. Threads 전수 점검

### 12월 7~21일 활성 예약 원고 90개
- 구성: TW 30 / JP 30 / US 30 (각 시장 하루 2개)
- 상태: approved 74개(evergreen 58 + verified 16), draft 16개(verified 10 + needs_check 6)
- 언어별 가이드 링크 답글 74개, 대화형·질문형 링크 없는 원고 16개
- 정확히 같은 게시 문안 중복 0건
- needs_check 6개:
  - Danubi 열차 상태 충돌 3개(TW/JP/US)
  - 12월 12일 광복로 행사 관련 3개(TW/JP/US)
- 12월 12일 미국 계정 `d38-us-2`의 광복로 행사를 17:00–20:00으로 잘못 적은 부분을 수정. 12월 12일 Street Festa & Balcony Music Show는 15:00–22:00, 12월 19일 Balcony Music Show는 별도 행사로 17:00–20:00로 구분. 해당 원고는 draft / needs_check 유지.
- 크리스마스 빌리지 12월 8일 원고 3개(JP/US/TW)의 주말 입장시간을 위와 같이 분리해 수정.
- 수정된 Threads 문안 9개는 원본 `marketing/threads-december-2026-calendar.md`에도 반영. 예약 JSON과 원본 캘린더의 미기록 문안 차이 0건.

### 12월 31일 원고
- 일본어 `d58-jp-1`, 영어 `d58-us-1`, 번체 `d57-tw-1`을 23:50 단독 공연 안내로 갱신.
- 세 원고 모두 기존 승인 상태를 해제하고 draft / needs_check로 되돌림. 이유: 기상 취소·지연과 연말 교통 공지를 게시 직전에 다시 확인해야 함.
- 정기 토요일 19:00·21:00와 연말 23:50 특별 공연을 구분하고, 지하철 연장 운행 미확인·한국어 숙소 주소·안전한 택시 승차 위치를 포함.
- 새해 인사형 원고 3개는 행사 정보가 없는 evergreen 문안으로 유지.

## 6. 발행 로그와 운영 상태

- 2026-12-07 09:40 KST 확인 시 12월 7~21일 대상 Instagram 45개와 Threads 90개는 publish-log 기록 0건.
- 이 시각 기준 Instagram 12월 7일 정오 슬롯은 아직 도래 전. Threads의 일부 08:00 현지 슬롯은 예정 시각이 지난 지 2시간 이내로 6시간 지연 허용 구간 안에 있으므로 missed로 단정하지 않음. 미국 08:00 슬롯 등 나머지는 현지 시간 기준 도래 전.
- 이번 PR은 외부 발행, 재발행, publish-log 수정, state 브랜치 변경, LIVE 변수 변경을 수행하지 않음.

## 7. 게시 전 남은 확인 사항

1. 12월 30~31일 광안리 운영자의 기상 취소·지연 공지 재확인.
2. 부산교통공사·부산시 버스의 2026년 연말 특별수송 공지 확인. 발표 전까지 연장 운행 시각을 쓰지 않음.
3. 광안리·용두산공원 현장 교통통제와 택시 승차 위치가 발표되면 안전한 귀가 안내 갱신.
4. Instagram 렌더러로 12월 31일 3개 캐러셀을 생성한 뒤 실제 JPEG와 모바일 크롭을 시각 검수.
5. 12월 7~21일 기존 Instagram 카드도 렌더링 산출물과 QA 파일을 확인하고, 미검수 카드는 승인하지 않음.

## 8. 배포 상태

- 작업 브랜치에만 반영.
- Draft PR #856 생성·공개 검토 대기 중.
- 병합·배포·외부 SNS 게시 없음.


## 9. 추가 로컬 콘텐츠 보강 — 2026-12-07

기존 페이지를 우선 보강하고 신규 URL은 만들지 않았다.

### 혼밥·회센터 안내 (EN / JA / zh-TW)
- 기존 `solo-dining-busan` 3개 언어판에 민락회타운의 시장형 구매 방식을 추가.
- Visit Busan은 1층 활어시장과 상층 식당 구조를 안내한다. 다만 소량 판매, 포장 가능 여부, 최소 주문량, 개별 점포 운영시간 및 초장집 상차림비는 매장별 확인 사항으로 남겼다.
- 한국어 주문 문장(소량 포장, 별도 상차림비, 총액 확인)을 추가.
- 특정 점포의 가격·운영시간·1인 주문 가능 여부를 추천하거나 확정하지 않았다.
- 공식 출처: https://www.visitbusan.net/index.do?lang_cd=en&menuCd=DOM_000000301003001000&uc_seq=293

### 비 오는 날·월요일 휴관 정보 정정 (EN / JA / zh-TW)
- 기존 실내 관광 안내에 부산시립미술관의 월요일·1월 1일 휴관, 월요일 공휴일이면 다음 날 휴관, 폐관 1시간 전 입장 마감 정보를 추가.
- 중요한 정정: 제공된 리서치의 '뮤지엄원 매주 월요일 휴무'는 공식 사이트에서 확인되지 않았다. 현재 공식 홈페이지는 전시와 예매 정보를 제공하므로 방문 당일 확인하도록 안내했다.
- 중요한 정정: 제공된 리서치의 'F1963 매월 첫째 주 월요일 휴무'는 Visit Busan 정보와 맞지 않는다. Visit Busan은 월~일 운영으로 안내하고, 개별 시설·매장별 운영시간이 다르다고 명시한다.
- 따라서 '부산 실내 명소는 월요일에 모두 닫는다'는 식의 일반화는 금지.
- 공식 출처: https://art.busan.go.kr/index.nm?menuCd=57 / https://www.visitbusan.net/index.do?lang_cd=en&menuCd=DOM_000000301001001000&uc_seq=376 / https://museum1.co.kr/

### 야경 접근·귀가 (EN / JA / zh-TW)
- 영문·번체 야경 가이드 및 일본어 겨울 여행 가이드에 해변과 언덕형 전망대의 이동 난이도 비교 추가.
- 해변은 대체로 지하철·식사·산책과 결합하기 쉽지만 바람에 노출될 수 있다. 황령산·영도 고지대는 마지막 오르막 또는 별도 택시 구간이 있을 수 있고, 하산 택시를 보장할 수 없으므로 일몰 전에 귀가편을 확인하도록 했다.
- 확인되지 않은 이동 시간, 택시 대기, 승차 지점은 단정하지 않았다.

### 밀면 먹는 법 (EN / JA / zh-TW)
- 밀면 가이드에 다대기를 먼저 걷어내 맑은 육수를 맛본 뒤 조금씩 섞는 방법과 한약재 향의 배경을 추가.
- 감초·황기·계피는 부산일보가 소개한 일부 육수 레시피의 재료로 표현했으며, 모든 가게의 공통 조리법이라고 쓰지 않았다.
- 다대기를 따로 요청하는 한국어 표현을 추가.
- 출처: https://www.busan.com/view/busan/view.php?code=2025081415084718866 (2025-08-15)

### 1330·응급 정보의 사실관계
- 기존 사이트 공통 도움말은 1330을 관광정보·통역 지원으로, 112는 경찰, 119는 화재·구급으로 구분하고 있다.
- 제공된 자료의 '1330 매일 07:00~24:00, 9개 언어'는 현재 한국관광공사 공식 안내와 다르다. 공식 안내는 영어·일본어·중국어 등을 포함한 24시간 서비스를 설명하며, 러시아어·베트남어·태국어·말레이/인도네시아어는 08:00~19:00 제한이 있다고 안내한다. 언어 수는 자료별 표기 차이가 있으므로 숫자를 단정하지 않는다.
- 전봇대·가로등 관리번호로 위치를 전달하는 요령은 이번 확인에서 공식 1차 출처를 확보하지 못해 신규 문구에 넣지 않았다. 위치 공유, 지도 핀, 도로명 주소, 가까운 건물명·교차로를 우선 안내한다.
- 공식 출처: https://english.visitkorea.or.kr/enu/TRV/TV_ENG_3_1.jsp / https://eng.safekorea.go.kr/safekorea-eng/userful/links/eng/userfulLinks.do

## 10. 신규 SNS 원고 제안

- `content/social/drafts/2026-12-07-local-guides-social-drafts.md` 생성.
- 주제: 1인 회 주문, 비 오는 날 월요일 휴관, 해변 vs 언덕 야경.
- 영문·일본어·번체중문 Instagram 캐러셀 및 Threads 문안을 작성.
- 모두 draft only. 기존 승인 게시물, 예약 시각, publish-log, state 브랜치, LIVE 설정, 외부 계정은 변경하지 않았다.
- 게시 전에는 실제 캘린더의 빈 슬롯 확인, 최신 사실 재검증, Instagram 4:5 JPEG 렌더링과 모바일 시각 QA가 필요하다.


## 11. First-trip emergency guidance clarification — 2026-12-07
- Updated EN `guides/busan-first-time-guide`, JA `ja/guides/first-trip`, zh-TW `zh-tw/guides/first-trip`.
- Explicitly distinguish 112 (police) and 119 (fire / ambulance) from 1330 (tourism information and interpretation, not an emergency number).
- Clarify that KTO lists 24-hour English, Japanese and Chinese support, while some additional language services have limited hours; no blanket claim that all supported languages are 24/7.
- Add practical location-sharing fallback: map pin, accommodation's Korean address, or nearby landmark.
- Avoided the unsupported utility-pole / streetlight asset-number tip because a current authoritative primary source was not verified.


## 12. Instagram 이미지 저장소 실물 재점검 — 2026-12-07 후속

- `instagram-state` 브랜치 최신 커밋 `de140024cf2293048b35587cc53866092fdb8327`의 Git tree를 직접 조회했다.
- 최초 점검 시 45개 게시물의 배경 이미지 225개가 모두 존재했다. 시각 검수 후 12월 7일 북항, 12월 8일 크리스마스 빌리지, 12월 10일 태종대 아트 세트 3개를 새 버전으로 교체했다. 세 세트는 각 5장으로, 총 15개 새 배경 이미지가 생성 대기다. 현재 36/45 게시물의 배경이 현행 프롬프트와 일치하는 파일로 확인된다.
- 기존 렌더 기록은 12개 게시물에 존재했으나, 12월 7·8일 6개 게시물은 아트 세트 ID 변경으로 기존 `spec_hash`가 낡았다. 이 6개는 기존 JPEG와 QA를 최신 결과로 인정하지 않는다. 12월 10일 Taejongdae 아트 세트와 12월 12일 Hamilton 가격 문구도 변경해, 기존 렌더 12개 모두 현재 명세와 불일치한다. 따라서 현재 프롬프트 기준 유효한 렌더·자동 QA는 0/45개다.
- 12월 7·8일 북항·크리스마스 빌리지, 12월 10일 Taejongdae의 9개 게시물은 새 배경 이미지 15장 생성과 카드 재렌더링이 필요하다. 나머지 36개 게시물은 기존 배경은 있으나 카드 JPEG와 QA 파일이 아직 없다. 전체 45개 모두 현재 명세 기준 카드 렌더링·QA를 다시 완료해야 한다. 따라서 45개 전체의 렌더링·자동 레이아웃 QA가 완료됐다고 표현하지 않는다.
- 대상 45개 모두 `publish-log.json`에 발행 기록이 없다. 이번 점검에서 예약·발행 상태를 변경하지 않았다.
- 자동 QA는 렌더러의 글자 넘침·안전영역·타이틀/본문 줄 수·브랜드·마지막 CTA 검사를 뜻한다. 사람의 이미지 적합성·색감·카드 간 통일성·실제 휴대전화 화면 시각 검수는 별도이며 아직 완료로 간주하지 않는다.
- 렌더러 워크플로는 `INSTAGRAM_LIVE=true` 조건 아래 카드 생성 및 발행 단계까지 연결돼 있다. 이번 PR 브랜치에서 실발행을 유발할 수 있는 워크플로를 실행하지 않았다.


## 13. Rendered-card visual spot check and art-prompt remediation — 2026-12-07

- Opened the actual five-card JPEG sets for the Dec 7 US North Port post and Dec 8 US Christmas Village post from `instagram-state`; this is a visual spot check, not a full 60-card human review.
- Dec 7 set: the rendered background for the shark-status card did not visibly match the schedule's shark-silhouette prompt; several frames read as generic coastal skyline imagery. The set was renamed to `ig-dec20-1207-northport-v2` so the stale images cannot be silently reused. New prompts distinguish harbor, symbolic shark silhouette, temporary barrier, commercial port and empty waterfront scenes.
- Dec 8 set: one generated frame showed cherry-blossom-like spring foliage in a winter event carousel; another had a high-contrast horizontal image artifact crossing the ticket-price text area. The set was renamed to `ig-dec20-1208-xmas-village-v2`; prompts require winter foliage, evergreen decorations, no blossoms, a clear ticket illustration and no lines crossing the lower text area.
- Both replacement sets are shared across EN/JA/zh-TW, matching the regression test's same-topic art-sharing rule.
- Updated all nine language variants across the three dates and added all three replacement sets to `art-gate.json`. This forces fresh background generation rather than reusing stale `instagram-state/art` files.
- Replacement JPEGs have not yet been generated or visually approved. They must be produced by the controlled Instagram art workflow after the revised schedule is merged; this work did not enable LIVE, run a publisher, or post anything.


### 후속 프롬프트 세트 추가
- 일본어 북항 게시물은 영어·번체중문과 동일한 `ig-dec20-1207-northport-v2` 세트를 공유하도록 맞췄다. 기존 회귀 테스트가 3개 언어 버전의 공통 배경 공유를 요구해 이를 유지했다.
- 새로 생성해야 할 아트 세트는 총 3개(북항·크리스마스 빌리지·태종대, 각 EN/JA/zh-TW 공용), 배경 이미지 15장이다.


## 14. Additional rendered-card spot check — 2026-12-07

- Reviewed all five rendered US cards for the Dec 10 Danubi/Taejongdae set and the Dec 12 Hamilton set.
- **Danubi/Taejongdae rejected:** the images repeatedly depict a generic urban Busan skyline, Gwangan Bridge and a rail vehicle, while the copy concerns the natural cliffs and walking access at Taejongdae and a suspended park shuttle. The background is materially off-topic and could mislead visitors about the location. All three language variants now point to a new shared set `ig-dec20-1210-taejongdae-v2`; prompts explicitly require natural sea cliffs, park paths and an empty shuttle stop, and prohibit city towers, bridges and train/rail imagery. Existing cards are stale and must be regenerated.
- **Hamilton price card rejected pending rerender:** the rendered won symbol/price line appears struck through, making the ticket price look crossed out. Updated EN/JA/zh-TW card copy to spell out KRW/won/韓元 rather than use the won glyph. The entire three-language carousel must be rerendered and checked again before approval.
- The other Hamilton cards are contextually relevant (theatre exterior, auditorium, lobby and stage); however, the full set remains unapproved until the price-card fix is rendered and visually checked.
- This expands the regeneration queue to three shared art sets: North Port, Christmas Village and Taejongdae. Hamilton requires text-only rerendering across three languages (15 cards) but no new art set at this point.


### 최종 렌더 상태 정정
- 12월 10일 Taejongdae 프롬프트 세트 변경 및 12월 12일 Hamilton EN/JA/zh-TW 가격 문구 수정으로 기존 12개 렌더는 모두 현재 스펙 해시와 불일치한다. 따라서 최신 사양에 맞는 카드 JPEG·QA는 현재 0/45개다.
- 전체 45개 카드 세트는 새 스펙 기준으로 렌더링해야 한다. 배경이 새로 필요한 것은 3개 공용 아트 세트(15장), 나머지 36개 게시물은 기존 배경을 쓰되 카드 재렌더링과 검수가 필요하다.


## 15. Production deployment and safe artwork-generation follow-up — 2026-12-07

- PR #857 was merged into `main` at commit `4ddb43e3f7f07a0e20feb94cfaa913324c36ee8e`.
- Render static-site deployment `dep-dcb19n7lk1mc73buis90` for that exact commit is `live` (completed 2026-12-07 02:07:36 UTC). This verifies the guide and editorial updates are deployed; it does not mean Instagram images were regenerated or published.
- The per-image human approval gate and empty `instagram-state/art-review.json` are present. The empty approvals object intentionally blocks every unreviewed AI image.
- A separate follow-up PR #863 proposes a manual `generate_art_only` workflow input. It will generate backgrounds and render previews while explicitly skipping the publish step and publish-log writes. It remains a draft pending checks/review; no workflow was dispatched and no image API spend was initiated.
- The Instagram art regeneration and 45-carousel QA queue remains open. The three replacement background sets (15 images) and all 45 latest-spec card renders still require generation and visual inspection. No image is approved by inference or by passing layout QA alone.


## 16. Full existing-render visual review across three markets — 2026-12-07

- Opened all 60 existing JPEG cards for the 12 rendered Dec 7, 8, 10 and 12 posts (four dates × US/JP/TW × five cards). This is a visual review of every existing render in the Dec 7–21 batch; it does not imply the remaining 33 posts have renders.
- **North Port (US/TW): reject all 10 cards.** The shark-status and safety-barrier cards show generic city skyline, bridges, towers and waterfront scenes rather than the promised shark silhouette, barrier and commercial harbour. The Japanese set is also wrong for its Busan Station–Choryang walking guide. The US/TW posts keep the new North Port set; JP is split into a station-neighbourhood set.
- **Christmas Village (JP/TW): reject all 10 cards.** Multiple cards contain pink cherry-blossom-like spring foliage and generic urban skyline/bridge scenes rather than a winter Christmas event plaza. The ticket-price cards also show a strike-through-like rendering across the won currency line. The shared winter replacement set and text-only price fix are in the schedule, but all cards need regeneration/rerendering.
- **Taejongdae (JP/TW): reject all 10 cards.** Natural coastal-park copy is paired with generic apartment towers, bridges and urban waterfront scenes; no convincing sea-cliff, pine-forest or park-trail imagery. The revised four-language? no — all three locale variants now use the new shared Taejongdae prompt set, which explicitly excludes city skyline, bridge and rail imagery.
- **Hamilton (JP/TW): background imagery is contextually appropriate** (theatre exterior, curtain, lobby/stairs, stage lights and evening street). However, both existing price cards still visibly render the won symbol/amount with a strike-through-like line. The source schedule has been changed to spell out the currency in Japanese and Traditional Chinese; all 15 cards in the three-language set must be rerendered before review.
- Card text, language labels, CTA and brand placement remained legible in these 60 previews; no separate text overflow was observed in this spot check. This does not replace the automated 1280/390/360px site-layout check or the per-card render QA.
- **Current regeneration queue:** four replacement art sets × five backgrounds = 20 new background images; all 45 scheduled posts require current-spec card rendering and QA (225 cards total). The existing 60 renders are stale or rejected and cannot be approved. The other 33 posts have no rendered cards yet.
- The empty `instagram-state/art-review.json` remains intentional. No image has been approved, no Instagram post was published, and no image-generation workflow was dispatched during this review.
