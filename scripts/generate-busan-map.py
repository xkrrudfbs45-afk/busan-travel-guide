# Generates guides/busan-map/index.html. Run from the repo root: python3 scripts/generate-busan-map.py
import json, html, os, urllib.parse, subprocess, sys
B = 'https://go2busan.com'
e = lambda s: html.escape(s, quote=True)
OG = 'https://commons.wikimedia.org/wiki/Special:FilePath/Busanhang_Bridge_taken_from_Yeongdo.jpg?width=1600'

AREAS = [
 ('haeundae', 'Haeundae'),
 ('seomyeon', 'Seomyeon'),
 ('nampo', 'Nampo & Jung-gu'),
 ('dongnae', 'Dongnae & Oncheonjang'),
 ('beomil', 'Beomil-dong'),
 ('pnu', 'Pusan National University'),
 ('west', 'Gamcheon, Songdo & Saha'),
 ('yeongdo', 'Yeongdo'),
 ('gwangalli', 'Gwangalli & Millak'),
 ('namgu', 'Daeyeon & Yongho'),
 ('east', 'Busan Station & Sujeong'),
 ('gijang', 'Gijang coast'),
 ('beomeosa', 'Beomeosa'),
]
CATS = [('food', 'Restaurants'), ('market', 'Markets'), ('cafe', 'Cafés'), ('sight', 'Sights'), ('spa', 'Hot springs')]

# q = the exact Google Maps search query already used in the linked guide.
# local=True only where the guide itself labels it a local recommendation.
P = [
 # Haeundae
 ('Haeundae Beach', '해운대해수욕장', 'haeundae', 'sight', 'Busan’s best-known beach and the base for an east-coast day.', '/guides/busan-three-days/#day-two', 'Haeundae Beach Busan', False),
 ('Haeundae Market', '해운대시장', 'haeundae', 'market', 'Casual market bites a short walk from the beach.', '/guides/haeundae-food-guide/#market', 'Haeundae Traditional Market Busan', False),
 ('Haeundae Food Stall Town', '해운대 포장마차촌', 'haeundae', 'food', 'Seafood by the shore in the evening. Check the menu and total price first.', '/guides/haeundae-food-guide/#seafood', 'Haeundae Food Stall Town Busan', False),
 ('Haeridan-gil', '해리단길', 'haeundae', 'cafe', 'Cafés and independent restaurants behind Haeundae Station.', '/guides/haeundae-food-guide/#haeridan', 'Haeridan-gil Busan', False),
 ('Palpal Yangdaechang', '팔팔양대창', 'haeundae', 'food', 'Grilled beef offal for a Korean barbecue dinner.', '/guides/haeundae-food-guide/#bbq', '팔팔양대창 해운대본점', False),
 ('Geumsubokguk', '금수복국', 'haeundae', 'food', 'A long-running Haeundae specialist for bokguk (Korean pufferfish soup).', '/guides/haeundae-food-guide/#bokguk', '금수복국 부산 해운대구 중동1로43번길 23', False),
 # Seomyeon
 ('Seomyeon food streets', '서면', 'seomyeon', 'food', 'A central base for pork soup and casual meals.', '/guides/busan-neighborhood-food-guide/#seomyeon', 'Seomyeon Busan', False),
 # Nampo
 ('Nampo-dong & BIFF Square', '남포동·BIFF광장', 'nampo', 'market', 'Street snacks such as ssiat hotteok while you browse.', '/guides/busan-neighborhood-food-guide/#nampo', 'Nampo-dong BIFF Square Busan', False),
 ('Jagalchi Market', '자갈치시장', 'nampo', 'market', 'Busan’s seafood market. Confirm weight, price and cooking fees before you order.', '/guides/jagalchi-market-no-surprise-bill/', 'Jagalchi Market Busan', False),
 ('Bupyeong Kkangtong Market', '부평깡통시장', 'nampo', 'market', 'Market lanes and a night market for local food.', '/guides/kkangtong-market-food-guide/', 'Bupyeong Kkangtong Market Busan', False),
 ('Kkang Dwaehu', '깡돼후', 'nampo', 'food', 'Busan-style fried pork galbi near Kkangtong Market.', '/guides/kkangtong-market-food-guide/#kkangdwaehu', '깡돼후 부산', False),
 ('Kkangtong Golmok Halmae Yubu Jeongol', '깡통골목할매유부전골', 'nampo', 'food', 'A warm bowl of yubu-jeongol (fried tofu pockets in broth).', '/guides/kkangtong-market-food-guide/#market-favorites', '깡통골목할매유부전골', False),
 ('Nampo Jjukkumi', '남포쭈꾸미', 'nampo', 'food', 'Seasoned small octopus with moderate, not overwhelming, heat.', '/guides/kkangtong-market-food-guide/#market-favorites', '남포쭈꾸미 부산', True),
 # Dongnae
 ('Hurshimchung', '허심청', 'dongnae', 'spa', 'A large traditional hot-spring bathing facility in Oncheonjang.', '/guides/dongnae-hot-spring-half-day/#hurshimchung', 'Hurshimchung Busan', False),
 ('Dongnae Eupseong', '동래읍성', 'dongnae', 'sight', 'A historic fortress site for a walk through local history.', '/guides/dongnae-hot-spring-half-day/#history', 'Dongnae Eupseong Busan', False),
 ('Dongnae Market', '동래시장', 'dongnae', 'market', 'Browse the stalls and pick a tteokbokki snack that looks good.', '/guides/busan-local-food-picks/#dongnae-market', 'Dongnae Market Busan', True),
 ('Mimiru', '미미루', 'dongnae', 'food', 'A popular Chinese restaurant known for jjajangmyeon and sweet-and-sour pork.', '/guides/dongnae-hot-spring-half-day/#food', 'Mimiru 91-1 Oncheonjang-ro Busan', False),
 ('MOMOS Coffee Oncheon Flagship', '모모스커피 온천장 본점', 'dongnae', 'cafe', 'The café where the MOMOS brand began, near Oncheonjang Station.', '/guides/busan-coffee-guide/', 'MOMOS COFFEE Oncheon Flagship Store Busan', False),
 # Beomil-dong
 ('Gaemi-jip (Beomil-dong)', '개미집 범일동', 'beomil', 'food', 'Nakgopsae: a spicy Busan hot pot of octopus, beef intestines and shrimp.', '/guides/busan-local-food-picks/#gaemijip', 'Gaemi-jip Beomil-dong Busan', False),
 ('60-Year-Old Traditional Halmae Gukbap', '60년전통할매국밥', 'beomil', 'food', 'An everyday bowl of pork soup with rice, where locals queue.', '/guides/busan-local-food-picks/#halmae-gukbap', '60년전통할매국밥 Busan Beomil-dong', False),
 # PNU
 ('Hoho Chicken House', '호호닭집', 'pnu', 'food', 'Curry-seasoned chicken near Pusan National University.', '/guides/pusan-national-university-food-guide/#hoho', 'Hoho Chicken House 68 Geumgang-ro 335beon-gil Busan', False),
 ('Tonshou', '톤쇼우', 'pnu', 'food', 'Japanese-style tonkatsu with long queues.', '/guides/pusan-national-university-food-guide/#tonshou', 'Tonshou Pusan National University Busan', False),
 ('Yamabento', '야마벤또', 'pnu', 'food', 'Japanese-style home cooking for a simple set meal.', '/guides/pusan-national-university-food-guide/#yamabento', 'Yamabento Pusan National University Busan', False),
 # West
 ('Gamcheon Culture Village', '감천문화마을', 'west', 'sight', 'Colorful hillside streets. Go earlier in the day and wear comfortable shoes.', '/guides/busan-three-days/#day-three', 'Gamcheon Culture Village Busan', False),
 ('Songdo Beach', '송도해수욕장', 'west', 'sight', 'The Songdo waterfront, with coastal attractions nearby.', '/guides/songdo-beach-local-breakfast/', 'Songdo Beach Busan', False),
 ('Soksihwonhae Daegutang (Songdo)', '속시원해대구탕 송도본점', 'west', 'food', 'Codfish soup for breakfast near Songdo Beach.', '/guides/songdo-beach-local-breakfast/#breakfast', '속시원해대구탕 송도본점', False),
 ('Dadaepo Beach', '다대포해수욕장', 'west', 'sight', 'A broad beach known for its sunset atmosphere.', '/guides/bts-in-busan/', 'Dadaepo Beach, Busan', False),
 # Yeongdo
 ('MOMOS Coffee Yeongdo Roastery', '모모스커피 영도 로스터리', 'yeongdo', 'cafe', 'Coffee with the atmosphere of Busan’s old harbor district.', '/guides/busan-coffee-guide/', 'MOMOS COFFEE Yeongdo Roastery Coffee Bar', False),
 ('Park Okhee Halmaejip Original Bokguk', '박옥희할매집원조복국', 'haeundae', 'food', 'A Haeundae bokguk specialist near Dalmaji-gil; confirm fish type and price before ordering.', '/guides/haeundae-food-guide/#bokguk', '박옥희할매집원조복국 부산 해운대구 달맞이길62번길 28', False),
 ('Haeundae Wonjo Halmae Gukbap', '해운대원조할매국밥', 'haeundae', 'food', 'A local-recommended stop for beef and seonji gukbap. Confirm the address at number 33.', '/guides/haeundae-food-guide/#gukbap', '해운대원조할매국밥 부산 해운대구 구남로21번길 33', True),
 # 2027-01 expansion: places already verified in other Go2Busan guides (address in the guide).
 # Gwangalli & Millak
 ('Gwangalli Beach', '광안리해수욕장', 'gwangalli', 'sight', 'The beach facing Gwangan Bridge, with the drone show on Saturday evenings.', '/guides/gwangalli-neighborhood-guide/', '광안리해수욕장', False),
 ('Yongkangzzie', '융캉찌에', 'gwangalli', 'food', 'A Michelin-listed Taiwanese noodle shop at the entrance to Millak Alley Market (a listing, not a star).', '/guides/gwangalli-neighborhood-guide/#food', '융캉찌에 부산 수영구 광안해변로277번길 10', False),
 ('THE Bangpaje', 'THE 방파제', 'gwangalli', 'food', 'A multi-floor sashimi and seafood restaurant at the Millak end of the beach, open since 1982.', '/guides/busan-sashimi-restaurants/#the-bangpaje', 'THE 방파제 부산 수영구 광안해변로294번길 24', False),
 ('Millak Fishermen’s Live Fish Direct Market', '민락어민활어직판장', 'gwangalli', 'market', 'Pick live fish downstairs; ask about weight, preparation and table fees before you agree.', '/guides/gwangalli-neighborhood-guide/#food', '민락어민활어직판장 부산 수영구 광안해변로312번길 60', False),
 ('Songheonjip', '송헌집', 'gwangalli', 'food', 'Charcoal-grilled tteokgalbi in Millak, added to the Michelin Bib Gourmand list in 2026.', '/guides/busan-michelin-guide-2027/#new-bib-2026', '송헌집 부산 수영구 민락로19번길 18', False),
 ('Yangkyungoak', '양경옥', 'gwangalli', 'food', 'Cold buckwheat noodles in Millak, named in Michelin’s 2027 pre-release list.', '/guides/busan-michelin-guide-2027/#pre-release-2027', '양경옥 부산 수영구 민락본동로31번길 16', False),
 ('Anmok', '안목', 'gwangalli', 'food', 'A more contemporary pork-soup shop in Namcheon-dong, on Michelin’s 2024 Bib Gourmand list.', '/guides/busan-local-food-picks/#busan-gukbap', '안목 부산 수영구 광남로22번길 3', False),
 # Haeundae additions
 ('Moemiljip', '뫼밀집', 'haeundae', 'food', 'Buckwheat noodles in Marine City, a 2026 Michelin Bib Gourmand addition.', '/guides/busan-michelin-guide-2027/#new-bib-2026', '뫼밀집 부산 해운대구 마린시티3로 23', False),
 ('Geodae Dwaeji Gukbap', '거대 돼지국밥', 'haeundae', 'food', 'Pork rice soup with a thick broth simmered for more than eight hours, near the start of Dalmaji-gil.', '/guides/busan-michelin-guide-2027/#pre-release-2027', '거대 돼지국밥 부산 해운대구 달맞이길 16-2', False),
 ('Jyugajeonghyo', '쥬가정효', 'haeundae', 'food', 'A higher-priced Japanese kappo counter on Haeundae-ro, newly listed by Michelin.', '/guides/busan-michelin-guide-2027/#new-labels', '쥬가정효 부산 해운대구 해운대로 620', False),
 # Seomyeon & Jeonpo
 ('Yujinok', '유진옥', 'seomyeon', 'food', 'Naengmyeon (cold noodles) in Busanjin-gu, newly listed by Michelin.', '/guides/busan-michelin-guide-2027/#new-labels', '유진옥 부산 부산진구 서전로57번길 7', False),
 ('Busan Hyoja Gukbap', '부산효자국밥', 'seomyeon', 'food', 'Beef-bone soup on Jeonpo-daero, newly listed by Michelin.', '/guides/busan-michelin-guide-2027/#new-labels', '부산효자국밥 부산 부산진구 전포대로 226-13', False),
 # Nampo additions
 ('Yonggwang Hoetjip', '용광횟집', 'nampo', 'food', 'A small evening fish restaurant in the Bosu-dong book-street lanes; the sashimi is whatever fish is in season.', '/guides/busan-sashimi-restaurants/#yonggwang', '용광횟집 부산 중구 보수대로106번길 35', False),
 ('18 Beon Wandangjip', '18번완당집', 'nampo', 'food', 'A long-running Nampo-dong shop for wantang, dumplings in a clear anchovy broth.', '/guides/busan-local-food-picks/#nampo', '18번완당집 부산 중구 비프광장로 31', False),
 ('Lee Jae Mo Pizza', '이재모피자', 'nampo', 'food', 'One of Busan’s best-known pizza restaurants, known for its generous cheese. Check the queue system first.', '/guides/busan-local-food-picks/#ijaemo', '이재모피자 부산 중구', False),
 # Yeongdo additions
 ('Grazie', '그라치에', 'yeongdo', 'food', 'A small Italian restaurant in Cheonghak-dong with a break in the afternoon.', '/guides/yeongdo-half-day-coastal-route/#where-to-eat', '그라치에 부산 영도구 청학동로 12', False),
 ('Ttosia', '또시아', 'yeongdo', 'food', 'Taiwanese food just across Yeongdo Bridge from Nampo; closed on Tuesdays per official data.', '/guides/yeongdo-half-day-coastal-route/#where-to-eat', '또시아 부산 영도구 절영로 6', False),
 ('Huinnyeoul Culture Village', '흰여울문화마을', 'yeongdo', 'sight', 'Cliff-side lanes above the sea. It is a residential area, so keep voices low.', '/guides/huinnyeoul-culture-village/', '흰여울문화마을', False),
 ('Taejongdae', '태종대', 'yeongdo', 'sight', 'A coastal park at the tip of Yeongdo. Check the Danubi train status before you go.', '/guides/taejongdae-danubi-train-tips/', '태종대유원지', False),
 # Busan Station & Sujeong
 ('88 Suyuk', '88돼지집', 'east', 'food', 'A tiny sit-down room in Sujeong Market serving pork-head suyuk since 1989.', '/guides/sujeong-market-pork-head-suyuk/', '88돼지집 부산 동구 진성로9번길 52', False),
 ('Gogwan Hambak', '고관함박', 'east', 'food', 'A long-running local favourite for Korean-style hambak steak near Busanjin Station.', '/guides/busan-budget-eats/', '고관함박 부산 동구 중앙대로349번길 14', False),
 # Nam-gu
 ('Chowon Bokguk', '초원복국', 'namgu', 'food', 'Busan-style pufferfish soup in Daeyeon-dong from a two-generation kitchen.', '/guides/busan-local-food-picks/#chowon-bokguk', '초원복국 부산 남구 황령대로492번길 30', False),
 ('Hapcheon Gukbapjip', '합천국밥집', 'namgu', 'food', 'A Yongho-dong pork-soup shop on the 2026 Michelin Bib Gourmand list.', '/guides/busan-dwaeji-gukbap-history/', '합천국밥집 부산 남구 용호로 235', False),
 # West
 ('Jeongjitgan (Sinpyeong)', '정짓간', 'west', 'food', 'The Sinpyeong pork-soup shop Michelin lists. A different shop with the same name is near Busan Station.', '/guides/busan-michelin-guide-2027/#jeongjitgan', '정짓간 부산 사하구 비봉로 6', False),
 # Gijang coast
 ('Gijang Kkeutjip (Jukseong)', '기장끝집 죽성본점', 'gijang', 'food', 'Abalone porridge by the Gijang coast, worth pairing with a northeast-coast day.', '/guides/gijang-kkeutjip-abalone-porridge/', '기장끝집 죽성본점 부산 기장군 기장읍 기장해안로 895', False),
 ('Gijang Haebyeon Jjippul Gomjangeo', '기장해변짚불곰장어', 'gijang', 'food', 'Straw-fire grilled hagfish in Gonsu village, sold by the two-person portion.', '/guides/busan-local-food-picks/#gijang-hagfish', '기장해변짚불곰장어 부산 기장군 기장읍 공수2길 11', False),
 ('Haedong Yonggungsa', '해동용궁사', 'gijang', 'sight', 'A seaside temple on the rocks. The steps can be slippery when wet, so wear shoes with grip.', '/guides/haedong-yonggungsa-visit-tips/', '해동용궁사', False),
 # Beomeosa
 ('Beomeosa Temple', '범어사', 'beomeosa', 'sight', 'A mountain temple in the north of the city, with duck and sanchae bibimbap restaurants below it.', '/guides/beomeosa-food-guide/#beomeosa', '범어사 부산 금정구', False),
 # 2027-01-01 expansion: four restaurants confirmed in Go2Busan guides (EN/JA/zh-TW, checked 1 Jan 2027).
 # Appended after place-58 so the existing place-1…58 IDs (saved lists) never change.
 ('Obanjang', '오반장', 'haeundae', 'food', 'Charcoal-grilled galmaegisal (pork skirt meat), with egg and kimchi cooking on the grill ring. Walk-in only.', '/guides/haeundae-food-guide/#obanjang', '오반장 부산 해운대구 구남로24번길 20', False),
 ('Wonsanmyeonok 1953', '원산면옥 1953', 'nampo', 'food', 'Pyongyang and Hamheung naengmyeon (cold noodles) a step off Gwangbok-ro, run by the third generation.', '/guides/nampo-neighborhood-guide/#wonsanmyeonok', '원산면옥 1953 부산 중구 광복로 56-8', False),
 ('Halmae Jaecheopguk Busan Main Branch', '할매재첩국 부산본점', 'gwangalli', 'food', 'Jaecheop-guk (marsh-clam soup) from 06:00 — an early breakfast north of Gwangalli Beach.', '/guides/gwangalli-neighborhood-guide/#halmae-jaecheopguk', '할매재첩국 부산본점 부산 수영구 광남로120번길 8', False),
 ('Umyongbaek Dwaeji Gukbap', '엄용백 돼지국밥', 'gwangalli', 'food', 'Clear Busan-style and rich Miryang-style pork soup side by side, plus pork suyuk, near Suyeong Station.', '/guides/busan-dwaeji-gukbap-history/#umyongbaek', '엄용백 돼지국밥 부산 수영구 수영로680번길 39', False),
]

# Signature dish shown on the card and in the map pin popup: (en, ja, zh-tw).
# Only dishes the linked guide itself names.
MENU = {
 'Palpal Yangdaechang': ('grilled beef tripe (yangdaechang)', '牛ホルモン焼き（ヤンデチャン）', '烤牛腸（양대창）'),
 'Geumsubokguk': ('bokguk (pufferfish soup)', 'ポックク（フグのスープ）', '河豚湯（복국）'),
 'Kkang Dwaehu': ('fried pork galbi', '揚げ豚カルビ', '炸豬排骨'),
 'Kkangtong Golmok Halmae Yubu Jeongol': ('yubu-jeongol (tofu-pocket hot pot)', 'ユブジョンゴル（油揚げ巾着鍋）', '油豆腐福袋鍋（유부전골）'),
 'Nampo Jjukkumi': ('stir-fried jjukkumi (small octopus)', 'チュクミ炒め（小ダコ）', '辣炒小章魚（쭈꾸미）'),
 'Mimiru': ('jjajangmyeon and sweet-and-sour pork', 'ジャジャン麺・酢豚', '炸醬麵、糖醋肉'),
 'MOMOS Coffee Oncheon Flagship': ('specialty coffee', 'スペシャルティコーヒー', '精品咖啡'),
 'Gaemi-jip (Beomil-dong)': ('nakgopsae (octopus, intestine and shrimp hot pot)', 'ナクコプセ（タコ・ホルモン・エビ鍋）', '章魚牛腸蝦鍋（낙곱새）'),
 '60-Year-Old Traditional Halmae Gukbap': ('dwaeji-gukbap (pork rice soup)', 'テジクッパ（豚肉スープご飯）', '豬肉湯飯（돼지국밥）'),
 'Hoho Chicken House': ('curry-seasoned fried chicken', 'カレー風味のチキン', '咖哩風味炸雞'),
 'Tonshou': ('tonkatsu', 'とんかつ', '炸豬排'),
 'Yamabento': ('Japanese-style set meal', '日本風定食', '日式定食'),
 'Soksihwonhae Daegutang (Songdo)': ('daegutang (codfish soup)', 'テグタン（タラのスープ）', '鱈魚湯（대구탕）'),
 'MOMOS Coffee Yeongdo Roastery': ('specialty coffee', 'スペシャルティコーヒー', '精品咖啡'),
 'Park Okhee Halmaejip Original Bokguk': ('bokguk (pufferfish soup)', 'ポックク（フグのスープ）', '河豚湯（복국）'),
 'Haeundae Wonjo Halmae Gukbap': ('beef gukbap and seonji gukbap', '牛肉クッパ・ソンジクッパ', '牛肉湯飯、牛血湯飯'),
 'Yongkangzzie': ('Taiwanese beef noodle soup', '台湾風牛肉麺', '台式牛肉麵（우육탕면）'),
 'THE Bangpaje': ('seasonal sashimi set courses', '季節の刺身コース', '當季生魚片套餐'),
 'Millak Fishermen’s Live Fish Direct Market': ('live fish, prepared to order', '活魚をその場でさばいてもらう', '現撈活魚、現場處理'),
 'Songheonjip': ('charcoal-grilled tteokgalbi', '炭火焼きトッカルビ', '炭烤牛肉餅（떡갈비）'),
 'Yangkyungoak': ('cold buckwheat naengmyeon', 'そば粉の冷麺', '蕎麥冷麵'),
 'Anmok': ('dwaeji-gukbap (pork rice soup)', 'テジクッパ（豚肉スープご飯）', '豬肉湯飯（돼지국밥）'),
 'Moemiljip': ('buckwheat noodles', 'そば（メミルグクス）', '蕎麥麵'),
 'Geodae Dwaeji Gukbap': ('dwaeji-gukbap (pork rice soup)', 'テジクッパ（豚肉スープご飯）', '豬肉湯飯（돼지국밥）'),
 'Jyugajeonghyo': ('Japanese kappo course', '日本料理（割烹）', '日式割烹'),
 'Yujinok': ('naengmyeon (cold noodles)', '冷麺', '冷麵'),
 'Busan Hyoja Gukbap': ('gomtang (beef-bone soup)', 'コムタン（牛骨スープ）', '牛骨湯（곰탕）'),
 'Yonggwang Hoetjip': ('seasonal sashimi with minari', '季節の刺身（セリ添え）', '當季生魚片佐水芹'),
 '18 Beon Wandangjip': ('wantang (dumplings in clear broth)', 'ワンタン（澄んだスープ）', '餛飩湯（완당）'),
 'Lee Jae Mo Pizza': ('cheese-heavy pizza', 'チーズたっぷりのピザ', '大量起司的披薩'),
 'Grazie': ('potato gnocchi, squid-ink risotto', 'じゃがいものニョッキ、イカ墨リゾット', '馬鈴薯麵疙瘩、墨魚燉飯'),
 'Ttosia': ('braised-beef noodles, kkwobarou (sweet-and-sour pork)', '紅焼牛肉麺、鍋包肉', '紅燒牛肉麵、鍋包肉'),
 '88 Suyuk': ('pork-head suyuk (boiled pork)', '豚頭肉のスユク', '豬頭肉白切（수육）'),
 'Gogwan Hambak': ('hambak steak', 'ハンバーグステーキ', '漢堡排'),
 'Chowon Bokguk': ('bokguk (pufferfish soup)', 'ポックク（フグのスープ）', '河豚湯（복국）'),
 'Hapcheon Gukbapjip': ('dwaeji-gukbap (pork rice soup)', 'テジクッパ（豚肉スープご飯）', '豬肉湯飯（돼지국밥）'),
 'Jeongjitgan (Sinpyeong)': ('dwaeji-gukbap (pork rice soup)', 'テジクッパ（豚肉スープご飯）', '豬肉湯飯（돼지국밥）'),
 'Gijang Kkeutjip (Jukseong)': ('abalone porridge (jeonbokjuk)', 'アワビ粥（チョンボクチュク）', '鮑魚粥（전복죽）'),
 'Gijang Haebyeon Jjippul Gomjangeo': ('straw-fire grilled hagfish', 'わら焼きのコムジャンオ（ヌタウナギ）', '稻草烤盲鰻（곰장어）'),
 'Obanjang': ('charcoal-grilled galmaegisal (pork skirt meat)', '炭火焼きのガルメギサル（豚ハラミ）', '炭火烤豬橫膈膜（갈매기살）'),
 'Wonsanmyeonok 1953': ('Pyongyang and Hamheung naengmyeon (cold noodles)', '平壌冷麺・咸興冷麺', '平壤冷麵、咸興冷麵'),
 'Halmae Jaecheopguk Busan Main Branch': ('jaecheop-guk (marsh-clam soup)', 'チェチョプク（しじみのスープ）', '河蜆湯（재첩국）'),
 'Umyongbaek Dwaeji Gukbap': ('dwaeji-gukbap (Busan and Miryang style) and pork suyuk', 'テジクッパ（釜山式・密陽式）と豚肉のスユク', '豬肉湯飯（釜山式、密陽式）與白切豬肉'),
}

# Food-culture notes, not confirmed venues. No Gaemi-jip branch was found in Beomil-dong
# (checked 2027-01-01), so place-19 stays in the list as a culture entry with no restaurant
# search or directions links. Each locale gives its own card copy and guide link.
CULTURE = {
 'Gaemi-jip (Beomil-dong)': {
  'en': {
   'query': 'Beomil-dong Jobang nakji food culture Busan',
   'cat': 'Food culture', 'badge': 'Branch not verified',
   'name': 'Beomil-dong nakgopsae food culture', 'span': '조방낙지', 'area': 'Beomil-dong · Jobang',
   'menu_label': 'Dish:', 'menu': 'Busan-style nakgopsae (octopus, beef tripe and shrimp)',
   'why': 'A neighbourhood food tradition, not a confirmed Gaemi-jip branch. Read the cultural guide before choosing a restaurant.',
   'guide': '/guides/beomil-dong-nakgopsae/', 'attrs': '', 'read': 'Read the food-culture guide',
   'map_searches': [('Beomil-dong Busan', 'Open Beomil-dong in Google Maps'), ('nakgopsae Busan', 'Search Busan nakgopsae on Google Maps')],
  },
  'ja': {
   'query': 'Beomil-dong Jobang nakji food culture Busan',
   'cat': '食文化', 'badge': '支店未確認',
   'name': '凡一洞のナッコプセ文化', 'span': '조방낙지', 'area': '凡一洞・チョバン',
   'menu_label': '料理：', 'menu': '釜山式ナッコプセ（タコ・牛ホルモン・エビ）',
   'why': '地域の食文化を紹介する項目です。凡一洞のケミチプ支店は確認できていません。',
   'guide': '/ja/guides/beomil-dong-nakgopsae/', 'attrs': '', 'read': '食文化ガイドを読む',
   'map_searches': [('Beomil-dong Busan', 'Googleマップで凡一洞を開く'), ('nakgopsae Busan', 'Googleマップで釜山のナッコプセを検索')],
  },
  'zh-tw': {
   'query': 'Beomil-dong Jobang nakji food culture Busan',
   'cat': '飲食文化', 'badge': '分店尚未確認',
   'name': '凡一洞 낙곱새 飲食文化', 'span': '조방낙지', 'area': '凡一洞・朝紡一帶',
   'menu_label': '料理：', 'menu': '釜山風味 낙곱새（章魚、牛腸與蝦）',
   'why': '此項目介紹街區飲食文化，並非已確認的螞蟻家（개미집）凡一洞分店。',
   'guide': '/zh-tw/guides/beomil-dong-nakgopsae/', 'attrs': '', 'read': '閱讀飲食文化指南',
   'map_searches': [('Beomil-dong Busan', '在 Google 地圖開啟凡一洞'), ('nakgopsae Busan', '在 Google 地圖搜尋釜山 낙곱새')],
  },
  'ko': {
   'query': '범일동 조방낙지 음식문화 부산',
   'cat': '음식문화', 'badge': '지점 미확인',
   'name': '범일동 조방낙지 음식문화', 'span': '', 'area': '범일동 · 조방 일대',
   'menu_label': '음식:', 'menu': '부산식 낙곱새(낙지·곱창·새우)',
   'why': '지역 음식문화 소개 항목입니다. 범일동 개미집 지점은 확인되지 않았으며 특정 식당 위치를 안내하지 않습니다.',
   'guide': '/guides/beomil-dong-nakgopsae/', 'attrs': ' hreflang="en" lang="en"', 'read': '음식문화 가이드 읽기 (영문)',
   'map_searches': [('범일동 부산', '구글 지도에서 범일동 열기'), ('낙곱새 부산', '구글 지도에서 부산 낙곱새 검색')],
  },
 },
}

def culture_map_links(cul):
    return ''.join(f'<a href="{e("https://www.google.com/maps/search/?api=1&query=" + q(t))}" target="_blank" rel="noopener noreferrer" data-map-open>{e(label)}</a>' for t, label in cul['map_searches'])

# Pin coordinates: written by scripts/geocode-busan-map.py from OpenStreetMap
# (Nominatim) and checked against each guide's address. Places without a verified
# coordinate stay in the list, without a pin.
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
COORDS_PATH = os.path.join(ROOT, 'content', 'maps', 'busan-map-coords.json')
COORDS = json.load(open(COORDS_PATH, encoding='utf-8')).get('places', {}) if os.path.exists(COORDS_PATH) else {}
def coord_attrs(name):
    c = COORDS.get(name)
    if not c or c.get('status') != 'verified':
        return ''
    return f' data-lat="{c["lat"]:.6f}" data-lng="{c["lng"]:.6f}"'

AREA = dict(AREAS); CAT = dict(CATS)
def q(s): return urllib.parse.quote_plus(s)

cards = []
items = []
for i, (name, ko, area, cat, why, guide, query, local) in enumerate(P, 1):
    pid = f'place-{i}'
    cul = CULTURE.get(name, {}).get('en')
    if cul:
        cards.append(f'''<li class="g2b-place" id="{pid}" data-area="{area}" data-cat="{cat}" data-query="{e(cul['query'])}">
<div class="g2b-place-top"><span class="g2b-place-cat">{e(cul['cat'])}</span><span class="g2b-place-badge">{e(cul['badge'])}</span></div>
<h3>{e(cul['name'])} <span lang="ko">{e(cul['span'])}</span></h3>
<p class="g2b-place-area">{e(cul['area'])}</p>
<p class="g2b-place-menu"><strong>{e(cul['menu_label'])}</strong> {e(cul['menu'])}</p><p class="g2b-place-why">{e(cul['why'])}</p>
<div class="g2b-place-actions"><button type="button" class="g2b-place-save" data-place-save aria-pressed="false">Save</button>{culture_map_links(cul)}<a href="{e(cul['guide'])}" data-map-guide>{e(cul['read'])}</a></div>
</li>''')
        items.append({"@type": "ListItem", "position": i, "name": cul['name'], "url": B + cul['guide']})
        continue
    search = f'https://www.google.com/maps/search/?api=1&query={q(query)}'
    dirs = f'https://www.google.com/maps/dir/?api=1&destination={q(query)}'
    badge = '<span class="g2b-place-badge is-local">Local pick</span>' if local else '<span class="g2b-place-badge">In our guide</span>'
    menu = f'<p class="g2b-place-menu"><strong>Signature:</strong> {e(MENU[name][0])}</p>' if name in MENU else ''
    cards.append(f'''<li class="g2b-place" id="{pid}" data-area="{area}" data-cat="{cat}" data-query="{e(query)}"{coord_attrs(name)}>
<div class="g2b-place-top"><span class="g2b-place-cat">{e(CAT[cat])}</span>{badge}</div>
<h3>{e(name)} <span lang="ko">{e(ko)}</span></h3>
<p class="g2b-place-area">{e(AREA[area])}</p>
{menu}<p class="g2b-place-why">{e(why)}</p>
<div class="g2b-place-actions"><button type="button" class="g2b-place-save" data-place-save aria-pressed="false">Save</button><button type="button" class="g2b-place-show" data-map-show hidden>Show on map</button><a href="{e(search)}" target="_blank" rel="noopener noreferrer" data-map-open>Open in Google Maps</a><a href="{e(dirs)}" target="_blank" rel="noopener noreferrer" data-map-directions>Directions</a><a href="{e(guide)}" data-map-guide>Read the guide</a></div>
</li>''')
    items.append({"@type": "ListItem", "position": i, "name": name, "url": B + guide})

area_chips = '<button type="button" class="is-active" data-filter-area="all" aria-pressed="true">All areas</button>' + ''.join(f'<button type="button" data-filter-area="{k}" aria-pressed="false">{e(v)}</button>' for k, v in AREAS)
cat_chips = '<button type="button" class="is-active" data-filter-cat="all" aria-pressed="true">All types</button>' + ''.join(f'<button type="button" data-filter-cat="{k}" aria-pressed="false">{e(v)}</button>' for k, v in CATS)

url = B + '/guides/busan-map/'
title = 'Busan Food Map: Local Restaurants, Markets and Sights'
desc = f'An interactive Busan food map: {len(P)} restaurants, markets, cafés and sights from Go2Busan guides, with area filters, shareable links and Google Maps directions.'
h1 = 'Busan Food Map: Restaurants, Markets and Sights from Our Guides'
page_ld = {"@context": "https://schema.org", "@type": "CollectionPage", "@id": url + "#page", "name": h1, "description": desc, "url": url, "inLanguage": "en", "isPartOf": {"@type": "WebSite", "name": "Go2Busan", "url": B + "/"}, "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}}
bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": B + "/"}, {"@type": "ListItem", "position": 2, "name": "Travel guides", "item": B + "/guides/"}, {"@type": "ListItem", "position": 3, "name": "Busan map", "item": url}]}

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | Go2Busan</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{url}"><link rel="alternate" hreflang="ja" href="{B}/ja/guides/busan-map/"><link rel="alternate" hreflang="zh-TW" href="{B}/zh-tw/guides/busan-map/"><link rel="alternate" hreflang="ko" href="{B}/ko/guides/busan-map/"><link rel="alternate" hreflang="x-default" href="{url}">
<link rel="stylesheet" href="/assets/styles.css"><link rel="stylesheet" href="/assets/vendor/leaflet-1.9.4/leaflet.css"><link rel="stylesheet" href="/assets/busan-map.css"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:site_name" content="Go2Busan"><meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG}">
<meta property="og:image:alt" content="Busanhang Bridge seen from Yeongdo, Busan">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{OG}">
<script type="application/ld+json">{json.dumps(page_ld, ensure_ascii=False, separators=(',', ':'))}</script>
<script type="application/ld+json">{json.dumps(bc, ensure_ascii=False)}</script>
<style>
.g2b-map-layout{{display:grid;gap:22px;padding-bottom:64px}}
.g2b-map-panel{{border:1px solid #dce5ef;border-radius:18px;overflow:hidden;background:#f1f5f9;box-shadow:0 14px 34px rgba(10,25,47,.08)}}
.g2b-map-placeholder{{padding:clamp(22px,4vw,34px);display:grid;gap:13px;min-height:210px;align-content:center}}
.g2b-map-placeholder p{{margin:0}}
.g2b-map-load{{justify-self:start;min-height:46px;padding:11px 20px;border-radius:8px;border:0;background:#0a192f;color:#fff;font:inherit;font-weight:700;cursor:pointer}}
.g2b-map-load:hover{{background:#1769e0}}
.g2b-map-note{{font-size:.85rem;color:#526174;margin:0;padding:12px 16px;background:#fff;border-top:1px solid #e2e8f0}}
.g2b-filters{{display:grid;gap:11px;margin:18px 0}}
.g2b-filter-row{{display:flex;flex-wrap:wrap;gap:8px}}
.g2b-filter-row button{{min-height:40px;padding:7px 15px;border-radius:999px;border:1px solid #dce5ef;background:#fff;color:#344256;font:inherit;font-size:.86rem;font-weight:650;cursor:pointer}}
.g2b-filter-row button:hover{{border-color:#1769e0;color:#1769e0}}
.g2b-filter-row button.is-active{{background:#0a192f;border-color:#0a192f;color:#fff}}
.g2b-place-list{{list-style:none;margin:0;padding:0;display:grid;gap:13px}}
.g2b-place{{border:1px solid #e2e8f0;border-radius:14px;padding:17px 18px;background:#fff;transition:border-color .18s ease,box-shadow .18s ease}}
.g2b-place:hover{{border-color:#c6d5e8;box-shadow:0 8px 24px rgba(10,25,47,.06)}}
.g2b-place.is-selected{{border-color:#1769e0;box-shadow:0 0 0 2px rgba(23,105,224,.16)}}
.g2b-place h3{{margin:8px 0 3px;color:#0a192f;font-family:Georgia,"Times New Roman",serif;font-size:1.22rem;line-height:1.3;overflow-wrap:anywhere}}
.g2b-place h3 span{{font-family:inherit;font-weight:400;font-size:.88rem;color:#617084;word-break:keep-all;display:inline-block}}
.g2b-place p{{margin:5px 0;color:#43536a;font-size:.92rem;line-height:1.65}}
.g2b-place-area{{font-size:.82rem!important;color:#718096!important}}
.g2b-place-top{{display:flex;gap:7px;flex-wrap:wrap;font-size:.7rem;text-transform:uppercase;letter-spacing:.06em;font-weight:750}}
.g2b-place-badge{{padding:4px 9px;border-radius:999px;background:#eff4fa;color:#43536a}}
.g2b-place-badge.is-local{{background:#fff2e8;color:#96512e}}
.g2b-place-actions{{display:flex;flex-wrap:wrap;gap:8px 14px;margin-top:13px;align-items:center}}
.g2b-place-actions a,.g2b-place-actions button{{min-height:40px;display:inline-flex;align-items:center;font:inherit;font-size:.88rem;font-weight:650}}
.g2b-place-show{{padding:7px 14px;border-radius:8px;border:1px solid #1769e0;background:#fff;color:#145bc5;font-weight:700;cursor:pointer}}
.g2b-place-show:hover{{background:#f2f7ff}}
.g2b-map-count{{margin:0;font-size:.88rem;color:#617084}}
.g2b-savedbar{{display:grid;gap:8px;border:1px solid #dce5ef;border-radius:14px;padding:12px 14px;background:#fff}}
.g2b-savedbar-count{{margin:0;font-size:.88rem;font-weight:700;color:#0a192f}}
.g2b-savedbar-actions{{display:flex;flex-wrap:wrap;gap:8px}}
.g2b-savedbar-btn{{min-height:40px;display:inline-flex;align-items:center;padding:7px 14px;border-radius:999px;border:1px solid #dce5ef;background:#fff;color:#344256;font:inherit;font-size:.86rem;font-weight:650;cursor:pointer}}
.g2b-savedbar-btn:hover:not(:disabled){{border-color:#1769e0;color:#1769e0}}
.g2b-savedbar-btn.is-active{{background:#0a192f;border-color:#0a192f;color:#fff}}
.g2b-savedbar-btn:disabled{{opacity:.55;cursor:not-allowed}}
.g2b-savedbar-route{{border-color:#1769e0;color:#145bc5;text-decoration:none}}
.g2b-savedbar-hint{{margin:0;font-size:.8rem;color:#617084;line-height:1.5}}
.g2b-share-row{{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0}}
.g2b-map-share{{min-height:40px;padding:6px 13px;border-radius:999px;border:1px dashed #c6d5e8;background:#fff;color:#344256;font:inherit;font-size:.82rem;font-weight:650;cursor:pointer}}
.g2b-map-share:hover{{border-color:#1769e0;color:#1769e0}}
.g2b-map-share-status{{font-size:.8rem;color:#145bc5}}
.g2b-place-save{{padding:7px 14px;border-radius:8px;border:1px solid #dce5ef;background:#fff;color:#344256;font-weight:650;cursor:pointer}}
.g2b-place-save:hover{{border-color:#1769e0;color:#1769e0}}
.g2b-place-save[aria-pressed="true"]{{border-color:#1769e0;background:#eef5ff;color:#145bc5}}
.g2b-place.is-saved{{border-color:#1769e0}}
.g2b-map-layout [hidden]{{display:none!important}}
@media (max-width:899px){{.g2b-filter-row{{flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch;padding:3px 0 7px;scrollbar-width:thin}}.g2b-filter-row button{{flex:0 0 auto}}.g2b-map-sticky{{position:relative}}}}
@media (min-width:900px){{.g2b-map-layout{{grid-template-columns:minmax(0,1.02fr) minmax(0,.98fr);align-items:start;gap:28px}}.g2b-map-sticky{{position:sticky;top:94px}}.g2b-map-frame{{height:560px}}}}
@media(prefers-reduced-motion:reduce){{.g2b-place{{transition:none}}}}
</style>
</head>
<body><a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="shell nav-wrap"><a class="brand" href="/"><span class="brand-mark brand-mark-image"><img src="/assets/go2busan-mark.svg" alt=""></span><span>Go2Busan</span></a><nav aria-label="Main navigation"><a href="/guides/">Travel guides</a><a href="/about.html">Our approach</a></nav><div style="display:flex;gap:8px;align-items:center"><a class="language-pill" href="/ja/guides/busan-map/" lang="ja">日本語</a><a class="language-pill" href="/zh-tw/guides/busan-map/" lang="zh-Hant-TW">繁體中文</a><a class="language-pill" href="/ko/guides/busan-map/" lang="ko">한국어</a></div></div></header>
<main id="main">
<section class="article-hero shell"><div class="breadcrumbs"><a href="/">Home</a> / <a href="/guides/">Travel guides</a> / Busan map</div><p class="eyebrow">TRIP PLANNING · MAP</p><h1>{e(h1)}</h1><p class="article-deck">Every pin on this map is a place from a Go2Busan guide. Filter by area or type, tap a pin for the signature dish and directions, and copy the link to share your shortlist.</p><div class="article-meta"><span>{len(P)} PLACES</span><span>{len(AREAS)} AREAS</span><span>CHECK HOURS BEFORE VISITING</span></div></section>
<section class="quick-summary shell" aria-label="How to use this map"><p class="quick-summary-title">How to use this map</p><ul><li>This is a short, curated list, not every venue in Busan. “Local pick” marks places our guides describe as a Busan-based contributor’s recommendation.</li><li>Tap a pin for a short card with the signature dish, the guide and directions. “Directions” opens Google Maps with the place as your destination, so you can choose subway, bus, taxi or walking.</li><li>Hours, prices and queues change. Check the place’s current listing before you travel.</li><li>Tap “Save” on any place to keep your own list on this device. “Open route in Google Maps” links your saved places in the order you added them, and “Copy link to this view” keeps your filter and the place you selected (for example #area=nampo&amp;cat=food&amp;p=place-9), so a friend opens the same view.</li></ul></section>
<div class="shell g2b-map-layout" data-view="both">
<div class="g2b-view-toggle" role="group" aria-label="Map or list view"><button type="button" data-view-btn="map" aria-pressed="false">Map</button><button type="button" data-view-btn="list" aria-pressed="false">List</button></div>
<div class="g2b-map-sticky">
<div class="g2b-map-panel" data-map-panel>
<div class="g2b-map-placeholder" data-map-placeholder>
<p><strong>Interactive map</strong></p>
<p data-map-status>The interactive map needs JavaScript. Every place below still opens in Google Maps.</p>
<p><a href="https://www.google.com/maps/search/?api=1&amp;query=Busan" target="_blank" rel="noopener noreferrer">Open Busan in Google Maps</a></p>
</div>
<p class="g2b-map-note" data-map-note hidden>Showing: <span data-map-current>Busan</span>. Tap a pin, or “Show on map” on any place.</p>
<p class="g2b-map-privacy">Map tiles load from OpenStreetMap’s servers and set no cookies. “Open in Google Maps” and “Directions” take you to Google, which may set its own cookies. See our <a href="/privacy.html">privacy policy</a>.</p>
</div>
</div>
<div>
<h2 class="g2b-places-title" style="font-size:1.15rem;margin:0 0 10px">Places from our guides</h2>
<div class="g2b-filters" role="group" aria-label="Filter places">
<div class="g2b-filter-row" role="group" aria-label="Filter by area">{area_chips}</div>
<div class="g2b-filter-row" role="group" aria-label="Filter by type">{cat_chips}</div>
<p class="g2b-map-count" aria-live="polite" data-map-count>{len(P)} places</p>
<div class="g2b-savedbar" data-saved-bar>
<p class="g2b-savedbar-count" aria-live="polite" data-saved-count>Saved places: 0</p>
<div class="g2b-savedbar-actions">
<button type="button" class="g2b-savedbar-btn" data-saved-only aria-pressed="false" disabled>Show saved only (0)</button>
<a class="g2b-savedbar-btn g2b-savedbar-route" data-saved-route target="_blank" rel="noopener noreferrer" hidden>Open route in Google Maps</a>
<button type="button" class="g2b-savedbar-btn" data-saved-clear disabled>Clear</button>
</div>
<p class="g2b-savedbar-hint" data-saved-hint>Tap “Save” on a place to add it to your list. Saved on this device only.</p>
<p class="g2b-savedbar-hint" data-saved-note hidden></p>
<p class="g2b-share-row"><button type="button" class="g2b-map-share" data-map-share>Copy link to this view</button><span class="g2b-map-share-status" role="status" aria-live="polite" data-map-share-status hidden></span></p>
</div>
</div>
<h2 id="all-places">Explore all {len(P)} places</h2>
<h2 class="section-title">Browse {len(P)} places in Busan</h2>
<ul class="g2b-place-list" data-place-list>
{(chr(10) * 3).join(cards)}
</ul>
<p data-map-empty hidden>No places match both filters. Try “All areas” or “All types”.</p>
</div>
</div>
<section class="shell" style="padding:0 0 48px"><h2>Plan by area</h2><ul><li><a href="/guides/haeundae-neighborhood-guide/">Haeundae neighborhood guide</a></li><li><a href="/guides/seomyeon-neighborhood-guide/">Seomyeon neighborhood guide</a></li><li><a href="/guides/nampo-neighborhood-guide/">Nampo-dong neighborhood guide</a></li><li><a href="/guides/gwangalli-neighborhood-guide/">Gwangalli neighborhood guide</a></li><li><a href="/guides/where-to-stay-busan/">Where to stay in Busan: compare Seomyeon, Haeundae and Gwangalli</a></li><li><a href="/guides/busan-neighborhood-food-guide/">Where to eat in Busan by neighborhood</a></li><li><a href="/guides/busan-three-days/">Three days in Busan, grouped by area</a></li><li><a href="/guides/busan-transit-card/">Busan transit cards and public transport</a></li></ul></section>
</main>
<footer class="site-footer"><div class="shell footer-inner"><a class="brand footer-brand" href="/"><span class="brand-mark brand-mark-image"><img src="/assets/go2busan-mark.svg" alt=""></span><span>Go2Busan</span></a><div class="footer-links"><a href="/about.html">About</a><a href="/disclosure.html">Disclosure</a><a href="/privacy.html">Privacy</a></div><p>Busan-based perspectives on local food, neighborhoods and independent travel.</p><p class="footer-disclosure"><strong>Affiliate disclosure:</strong> Some links on this site are affiliate links. We may earn a commission at no extra cost to you. <a href="/disclosure.html">Learn more</a>.</p></div></footer>
<script defer src="/assets/js/analytics.js"></script>
<script defer src="/assets/vendor/leaflet-1.9.4/leaflet.js"></script>
<script defer src="/assets/js/busan-map.js"></script>
</body></html>
'''
os.makedirs('guides/busan-map', exist_ok=True)
open('guides/busan-map/index.html', 'w').write(page)
print('places', len(P), 'title', len(title) + 10)
# Keep EN, JA and zh-TW maps generated from the same canonical P dataset.
subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'generate-busan-map-i18n.py')], check=True)
