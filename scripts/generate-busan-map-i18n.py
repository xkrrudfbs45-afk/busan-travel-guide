# Generates ja/guides/busan-map/index.html and zh-tw/guides/busan-map/index.html.
# Run from the repo root: python3 scripts/generate-busan-map-i18n.py
# Place data (names, areas, categories, Google Maps queries) comes from scripts/generate-busan-map.py,
# so the three language versions always list the same places.
import ast, json, html, os, re, urllib.parse
B = 'https://go2busan.com'
e = lambda s: html.escape(s, quote=True)
OG = 'https://commons.wikimedia.org/wiki/Special:FilePath/Busanhang_Bridge_taken_from_Yeongdo.jpg?width=1600'

src = open('scripts/generate-busan-map.py', encoding='utf-8').read()
def grab(name):
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', None) == name:
            return ast.literal_eval(node.value)
AREAS, CATS, P, MENU = grab('AREAS'), grab('CATS'), grab('P'), grab('MENU')
CULTURE = grab('CULTURE')
q = lambda s: urllib.parse.quote_plus(s)
_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
_CP = os.path.join(_ROOT, 'content', 'maps', 'busan-map-coords.json')
COORDS = json.load(open(_CP, encoding='utf-8')).get('places', {}) if os.path.exists(_CP) else {}
def coord_attrs(name):
    c = COORDS.get(name)
    if not c or c.get('status') != 'verified':
        return ''
    return f' data-lat="{c["lat"]:.6f}" data-lng="{c["lng"]:.6f}"'
_IDS = {}
def has_id(path, frag):
    # Keep a section link only when the localized page really has that id.
    f = os.path.join(_ROOT, path.strip('/'), 'index.html')
    if f not in _IDS:
        _IDS[f] = set(re.findall(r'\sid="([^"]+)"', open(f, encoding='utf-8').read())) if os.path.exists(f) else set()
    return frag in _IDS[f]

# Localized guide slug for places whose EN guide has a JA/TW counterpart (taken from sitemap.xml alternates).
# Anything not listed falls back to the English guide, labelled as English.
LOC = {
 '/guides/busan-three-days/': 'three-days',
 '/guides/haeundae-food-guide/': 'haeundae-food-guide',
 '/guides/busan-neighborhood-food-guide/': 'local-food-by-neighborhood',
 '/guides/jagalchi-market-no-surprise-bill/': 'jagalchi-market',
 '/guides/dongnae-hot-spring-half-day/': 'dongnae-hot-spring-half-day',
 '/guides/pusan-national-university-food-guide/': 'pusan-national-university-food-guide',
 '/guides/bts-in-busan/': 'bts-in-busan',
 '/guides/busan-coffee-guide/': 'busan-coffee-guide',
 '/guides/busan-michelin-guide-2027/': 'busan-michelin-guide-2027',
 '/guides/gwangalli-neighborhood-guide/': 'gwangalli-neighborhood-guide',
 '/guides/busan-sashimi-restaurants/': 'busan-sashimi-restaurants',
 '/guides/yeongdo-half-day-coastal-route/': 'yeongdo-half-day',
 '/guides/huinnyeoul-culture-village/': 'huinnyeoul-culture-village',
 '/guides/taejongdae-danubi-train-tips/': 'taejongdae',
 '/guides/sujeong-market-pork-head-suyuk/': 'sujeong-market-pork-head-suyuk',
 '/guides/busan-budget-eats/': 'busan-budget-eats',
 '/guides/busan-dwaeji-gukbap-history/': 'busan-dwaeji-gukbap-history',
 '/guides/nampo-neighborhood-guide/': 'nampo-neighborhood-guide',
 '/guides/haedong-yonggungsa-visit-tips/': 'haedong-yonggungsa',
 '/guides/beomeosa-food-guide/': 'beomeosa-food-guide',
}
LOC_BY_LANG = {
 'ko': {'/guides/haeundae-food-guide/': 'haeundae-food-guide', '/guides/gwangalli-neighborhood-guide/': 'gwangalli-neighborhood-guide', '/guides/kkangtong-market-food-guide/': 'kkangtong-market-food-guide', '/guides/dongnae-hot-spring-half-day/': 'dongnae-hot-spring-half-day', '/guides/yeongdo-half-day-coastal-route/': 'yeongdo-half-day-coastal-route', '/guides/beomeosa-food-guide/': 'beomeosa-food-guide'},
 'ja': {'/guides/songdo-beach-local-breakfast/': 'local-food-by-neighborhood'},
 'zh-tw': {
  '/guides/busan-local-food-picks/': 'busan-local-food-picks',
  '/guides/kkangtong-market-food-guide/': 'kkangtong-market-food-guide',
  '/guides/songdo-beach-local-breakfast/': 'songdo-beach-local-breakfast',
  '/guides/gijang-kkeutjip-abalone-porridge/': 'gijang-kkeutjip-abalone-porridge',
 },
}
# Translate EN section anchors to the actual IDs used by localized pages.
ANCHOR_MAP = {
 'ja': {
  '/guides/busan-three-days/': {'day-two': 'section-2', 'day-three': 'section-3'},
  '/guides/busan-neighborhood-food-guide/': {'seomyeon': 'section-2', 'nampo': 'section-3'},
  '/guides/dongnae-hot-spring-half-day/': {'hurshimchung': 'hurshimchung', 'history': 'history', 'food': 'food'},
  '/guides/songdo-beach-local-breakfast/': {'breakfast': None},
 },
 'zh-tw': {
  '/guides/busan-three-days/': {'day-two': 'section-2', 'day-three': 'section-3'},
  '/guides/busan-neighborhood-food-guide/': {'seomyeon': 'section-2', 'nampo': 'section-3'},
  '/guides/dongnae-hot-spring-half-day/': {'hurshimchung': 'hurshimchung', 'history': 'history', 'food': 'food'},
  '/guides/busan-local-food-picks/': {'dongnae-market': 'market', 'halmae-gukbap': 'gukbap'},
  '/guides/kkangtong-market-food-guide/': {'market-favorites': 'market'},
 },
}
# Places whose EN guide differs from the best localized page.
PLACE_LOC = {
 'Gaemi-jip (Beomil-dong)': {'ja': 'beomil-dong-nakgopsae', 'zh-tw': 'beomil-dong-nakgopsae'},
}

LANGS = {
 'ja': dict(
  dir='ja', htmllang='ja', locale='ja_JP', gmaps='ja', pill=[('/guides/busan-map/', 'EN', 'en'), ('/zh-tw/guides/busan-map/', '繁體中文', 'zh-Hant-TW'), ('/ko/guides/busan-map/', '한국어', 'ko')],
  areas=['海雲台', '西面', '南浦・中区', '東莱・温泉場', '凡一洞', '釜山大学', '甘川・松島・沙下', '影島', '広安里・民楽', '大淵・龍湖', '釜山駅・水晶', '機張の海岸', '梵魚寺'],
  cats=['レストラン', '市場', 'カフェ', '見どころ', '温泉'],
  name_overrides={'Park Okhee Halmaejip Original Bokguk': '朴玉姫ハルメチプ元祖ポックク', 'Haeundae Wonjo Halmae Gukbap': '海雲台元祖ハルメクッパ'},
  cat_overrides={'Park Okhee Halmaejip Original Bokguk': 'フグスープ', 'Haeundae Wonjo Halmae Gukbap': 'クッパ'},
  area_overrides={'Park Okhee Halmaejip Original Bokguk': '海雲台・尾浦', 'Haeundae Wonjo Halmae Gukbap': '海雲台駅周辺'},
  badge_local='地元おすすめ', badge_guide='ガイド掲載',
  show='地図で表示', open='Googleマップで開く', dirs='ルート', read='ガイドを読む', read_en='英語ガイドを読む',
  why=[
   '釜山で最も知られたビーチ。東海岸の1日の拠点になります。',
   'ビーチから少し歩いた市場で、気軽につまめる屋台グルメ。',
   '夜の海辺で味わう海鮮。注文前にメニューと合計金額を確認しましょう。',
   '海雲台駅の裏手に広がるカフェと個人経営のレストラン。',
   '韓国焼肉の夕食に、牛ホルモンの炭火焼き。',
   '焼肉やチキン以外の選択肢として、フグのスープ（ポックク）。',
   '豚肉スープなど気軽な食事の拠点になる中心エリア。',
   '散策しながらつまむ、シアッホットクなどのストリートスナック。',
   '釜山の海鮮市場。注文前に重さ・価格・調理代を確認しましょう。',
   '地元グルメを楽しめる市場の路地とナイトマーケット。',
   'カントン市場近くの、釜山風の揚げ豚カルビ。',
   '油揚げの巾着（ユブ）が入った温かい鍋料理、ユブジョンゴル。',
   '辛さ控えめで食べやすい、味付けしたチュクミ（小ダコ）。',
   '温泉場（オンチョンジャン）にある大規模な伝統式の入浴施設。',
   '歴史ある城郭跡を歩いて、地域の歴史に触れられます。',
   '屋台をのぞきながら、気になったトッポッキをつまむ。',
   'ジャジャン麺と酢豚で知られる人気の中華料理店。',
   '温泉場駅の近くにある、MOMOSブランド発祥のカフェ。',
   'ナクコプセ。タコ、牛ホルモン、エビの入った釜山の辛い鍋。',
   '地元の人が並ぶ、豚スープご飯の日常の一杯。',
   '釜山大学近くの、カレー風味のチキン。',
   '行列のできる日本風トンカツ。',
   '日本風の家庭料理を、気軽な定食で。',
   'カラフルな丘の街並み。早めの時間に、歩きやすい靴で。',
   '近くに海辺の見どころが集まる松島の海岸沿い。',
   '松島ビーチ近くで、朝食にタラのスープ。',
   '夕日の雰囲気で知られる広いビーチ。',
   '港町の古い雰囲気が残る影島で味わうコーヒー。',
   '魚種によって価格が異なるフグスープ専門店。注文前に魚種と金額を確認してください。',
   '牛肉クッパとソンジクッパの候補。似た店名が近くにあるため、住所の33番地を確認してください。',
   '広安大橋を正面に望むビーチ。土曜の夜はドローンショーが行われます。',
   '民楽路地市場の入口にある台湾式の麺料理店。ミシュランガイド掲載店（星・ビブグルマンではありません）。',
   'ビーチの民楽側にある、1982年創業の刺身・海鮮専門店。複数フロアでコースがあります。',
   '1階で活魚を選ぶ市場。重さ・調理方法・席料を確認してから決めましょう。',
   '民楽の炭火焼きトッカルビ。2026年にミシュランのビブグルマンに新たに選ばれました。',
   '民楽のそば粉冷麺。ミシュランの2027年事前発表リストに名前があります。',
   '南川洞にある現代的な雰囲気のテジクッパ店。ミシュラン2024ビブグルマン。',
   'マリンシティのそば店。2026年ビブグルマンの新規選定店。',
   '8時間以上煮込んだ濃厚スープのテジクッパ。タルマジ道の入口近く。',
   '海雲台路にある高価格帯の日本料理（割烹）。ミシュランに新たに掲載。',
   '釜山鎮区の冷麺店。ミシュランに新たに掲載。',
   '田浦大路の牛骨スープ（コムタン）。ミシュランに新たに掲載。',
   '宝水洞の古本屋通りにある夜営業の小さな刺身店。刺身はその時期の旬の魚です。',
   '南浦洞の老舗。澄んだいりこだしのワンタンが名物。',
   'チーズたっぷりで知られる釜山の人気ピザ店。並び方（受付方法）を先に確認しましょう。',
   '青鶴洞の小さなイタリアン。午後に休憩時間があります。',
   '南浦から影島大橋を渡ってすぐの台湾料理店。公式データでは火曜定休。',
   '海を見下ろす崖沿いの路地。住宅地なので静かに歩きましょう。',
   '影島の先端にある海岸公園。行く前にダヌビ列車の運行状況を確認してください。',
   '水晶市場の小さな座敷店。1989年から豚頭肉のスユクを出しています。',
   '釜山鎮駅近くの、地元で長く愛されるハンバーグステーキ店。',
   '大淵洞で二代続く、釜山式のフグスープ（ポックク）。',
   '龍湖洞のテジクッパ店。2026年ミシュランビブグルマン。',
   'ミシュランが掲載するのは新平の店。釜山駅近くに同名の別店があります。',
   '機張の海辺で味わうアワビ粥。北東海岸の1日と組み合わせて。',
   '公須村のわら焼きコムジャンオ（ヌタウナギ）。2人前から注文。',
   '岩の上に建つ海辺の寺。雨の日は階段が滑りやすいので、滑りにくい靴で。',
   '市の北部にある山寺。ふもとに鴨料理や山菜ビビンバの店が並びます。',
   '炭火で焼くガルメギサル（豚ハラミ）。焼き網の縁で卵とキムチも一緒に焼ける。予約不可・当日並び。',
   '光復路から一歩入った所にある三代替わりの平壌・咸興冷麺の店。',
   '06:00に開くチェチョプク（しじみのスープ）の店。広安里の北、朝ごはんに向く。',
   '澄んだ釜山式と濃厚な密陽式のテジクッパを食べ比べ。豚肉のスユクも。水営駅の近く。',
  ],
  title='釜山グルメマップ：地元の店・市場・見どころ',
  desc='Go2Busanのガイドで紹介した釜山の店・市場・カフェ・見どころ{n}か所のインタラクティブ地図。エリアで絞り込み、リンク共有とGoogleマップのルート案内つき。',
  h1='釜山グルメマップ：ガイドで紹介した店・市場・見どころ',
  deck='地図のピンはすべてGo2Busanのガイドに登場する場所です。エリアや種類で絞り込み、ピンをタップすると名物とルートが表示されます。リンクをコピーすれば、そのまま友だちと共有できます。',
  eyebrow='旅の計画 · マップ', meta=['{n}か所', '{a}エリア', '訪問前に営業時間を確認'],
  menu_idx=1, menu_label='名物：', view_group='地図とリストの切り替え', view_map='地図', view_list='リスト', busan='釜山',
  privacy_note=('地図タイルはOpenStreetMapのサーバーから読み込まれ、Cookieは設定されません。「Googleマップで開く」「ルート」はGoogleのサイトに移動し、Google独自のCookieが設定される場合があります。詳しくは', 'プライバシーポリシー', 'をご覧ください。'),
  bc=('ホーム', '旅行ガイド', '釜山マップ'), skip='本文へスキップ', nav=('旅行ガイド', 'Go2Busanについて', '旅行ガイド'),
  how='このマップの使い方',
  tips=['厳選した短いリストで、釜山のすべての店を網羅したものではありません。「地元おすすめ」は、ガイドで釜山在住の寄稿者のおすすめとして紹介している場所です。',
        'ピンをタップすると、名物・ガイド・ルートをまとめた小さなカードが開きます。「ルート」を押すと、その場所を目的地にしたGoogleマップが開き、地下鉄・バス・タクシー・徒歩から選べます。',
        '営業時間・価格・行列は変わります。出発前に最新の情報を確認してください。',
        '各場所の「保存」で自分だけのリストを作れます。「Googleマップでルートを開く」は保存した順につながるルートを開きます。「この表示のリンクをコピー」を押すと、絞り込み条件と選んだ場所（例：#area=nampo&cat=food&p=place-9）がそのままリンクに入るので、受け取った人も同じ画面を開けます。'],
  interactive='インタラクティブマップ', status='インタラクティブマップにはJavaScriptが必要です。下の各スポットからGoogleマップを開けます。',
  loadbtn='インタラクティブマップを表示', openbusan='Googleマップで釜山を開く',
  note=('表示中：', '。ピンか、各場所の「地図で表示」をタップしてください。'),
  filt_place='場所を絞り込む', filt_area='エリアで絞り込む', filt_cat='種類で絞り込む', all_areas='すべてのエリア', all_cats='すべての種類',
  save_btn='保存', saved_btn='保存済み ✓', saved_count='保存した場所：{n}', saved_only='保存した場所だけ表示（{n}）', route_btn='Googleマップでルートを開く', clear_btn='クリア',
  saved_hint='各場所の「保存」を押すと、この端末にだけ保存されます。', share_btn='この表示のリンクをコピー',
  count='{n}件', empty='両方の条件に合う場所はありません。「すべてのエリア」または「すべての種類」を試してください。',
  plan='エリア別に計画する',
  plan_links=[('haeundae-neighborhood-guide', '海雲台エリアガイド'), ('seomyeon-neighborhood-guide', '西面エリアガイド'), ('where-to-stay-busan', '釜山の宿の選び方：西面・海雲台・広安里を比較'), ('local-food-by-neighborhood', 'エリア別・釜山の食べ歩きガイド'), ('three-days', '釜山3日間モデルコース（エリア別）'), ('transit-card', '釜山の交通カードと公共交通')],
  alt_og='釜山港大橋（影島から望む）',
  footer_tag='Go2Busan — 釜山を地元目線で旅するためのガイド', about='Go2Busanについて', privacy='プライバシー', disc='提携リンクについて', lang_names=('English', '日本語', '繁體中文'),
 ),
 'zh-tw': dict(
  dir='zh-tw', htmllang='zh-Hant-TW', locale='zh_TW', gmaps='zh-TW', pill=[('/guides/busan-map/', 'EN', 'en'), ('/ja/guides/busan-map/', '日本語', 'ja'), ('/ko/guides/busan-map/', '한국어', 'ko')],
  areas=['海雲臺', '西面', '南浦洞・中區', '東萊・溫泉場', '凡一洞', '釜山大學', '甘川・松島・沙下', '影島', '廣安里・民樂', '大淵・龍湖', '釜山站・水晶', '機張海岸', '梵魚寺'],
  cats=['餐廳', '市場', '咖啡館', '景點', '溫泉'],
  name_overrides={'Park Okhee Halmaejip Original Bokguk': '朴玉姬奶奶家元祖河豚湯', 'Haeundae Wonjo Halmae Gukbap': '海雲台元祖奶奶湯飯'},
  cat_overrides={'Park Okhee Halmaejip Original Bokguk': '河豚湯', 'Haeundae Wonjo Halmae Gukbap': '湯飯'},
  area_overrides={'Park Okhee Halmaejip Original Bokguk': '海雲台・尾浦', 'Haeundae Wonjo Halmae Gukbap': '海雲台站周邊'},
  badge_local='在地推薦', badge_guide='指南收錄',
  show='在地圖上顯示', open='在 Google 地圖開啟', dirs='路線', read='閱讀指南', read_en='閱讀英文版指南',
  why=[
   '釜山最知名的海灘，也是遊玩東海岸一整天的據點。',
   '離海灘不遠的傳統市場，可以輕鬆吃小吃。',
   '夜晚在海邊吃海鮮。點餐前請先確認菜單與總價。',
   '海雲臺站後方的咖啡館與獨立餐廳。',
   '炭烤牛內臟，適合韓式燒烤晚餐。',
   '河豚湯（bokguk），是燒烤與炸雞之外的另一種選擇。',
   '以豬肉湯飯等輕鬆用餐為主的市區據點。',
   '邊逛邊吃街頭小吃，例如糖餅（ssiat hotteok）。',
   '釜山的海鮮市場。點餐前請先確認重量、價格與加工費。',
   '市場巷弄與夜市，可品嚐在地小吃。',
   '富平罐頭市場附近的釜山風炸豬排骨。',
   '熱呼呼的豆皮火鍋（yubu-jeongol），內有豆皮包與高湯。',
   '調味小章魚（jjukkumi），辣度適中、不會太嗆。',
   '溫泉場（Oncheonjang）的大型傳統溫泉浴場。',
   '歷史悠久的城郭遺跡，適合邊走邊認識在地歷史。',
   '逛逛攤位，挑一份看起來不錯的辣炒年糕。',
   '以炸醬麵和糖醋肉聞名的人氣中華餐廳。',
   'MOMOS 品牌的起點咖啡館，位於溫泉場站附近。',
   'nakgopsae：以章魚、牛腸與蝦子煮成的釜山辣味火鍋。',
   '當地人排隊的日常豬肉湯飯。',
   '釜山大學附近，咖哩風味的雞肉料理。',
   '常需排隊的日式炸豬排。',
   '日式家常料理，適合簡單的定食。',
   '彩色的山坡街巷。建議早點去，並穿舒適的鞋子。',
   '松島海岸，附近有各種海濱景點。',
   '松島海水浴場附近，早餐可以喝鱈魚湯。',
   '以夕陽氛圍聞名的寬闊海灘。',
   '在影島舊港區的氛圍中喝咖啡。',
   '位於尾浦、達摩吉一帶的河豚湯專門店；點餐前請確認魚種與價格。',
   '可選牛肉湯飯或牛血塊湯飯。附近另有相似店名，請確認地址為33號。',
   '正對廣安大橋的海灘，週六晚上有無人機表演。',
   '位於民樂巷弄市場入口的台式麵店，列入米其林指南名單（非星級、非必比登）。',
   '位於海灘民樂端、1982 年開業的生魚片海鮮餐廳，有多層樓座位與套餐。',
   '在一樓挑選活魚的市場，先問清重量、處理方式與桌位費再決定。',
   '民樂的炭烤牛肉餅（떡갈비），2026 年新入選米其林必比登。',
   '民樂的蕎麥冷麵，名列米其林 2027 年預先公布名單。',
   '南川洞一家較具現代感的豬肉湯飯店，入選米其林 2024 必比登。',
   '海雲台 Marine City 的蕎麥麵店，2026 年新入選必比登。',
   '湯頭熬煮超過八小時的濃郁豬肉湯飯，位於迎月路起點附近。',
   '海雲台路上價位較高的日式割烹，米其林新收錄。',
   '釜山鎮區的冷麵店，米其林新收錄。',
   '田浦大路的牛骨湯（곰탕），米其林新收錄。',
   '寶水洞舊書街巷弄裡的小型晚間生魚片店，生魚片是當季的魚。',
   '南浦洞老店，招牌是清澈鯷魚高湯的餛飩湯（완당）。',
   '以大量起司聞名的釜山人氣披薩店，出發前先確認排隊方式。',
   '青鶴洞的小型義大利餐廳，下午有休息時間。',
   '從南浦走過影島大橋就到的台灣料理店，官方資料顯示週二公休。',
   '俯瞰大海的懸崖巷弄。這裡是住宅區，請放低音量。',
   '影島尖端的海岸公園，出發前請先確認 Danubi 列車的營運狀況。',
   '水晶市場裡的小店，自 1989 年起供應豬頭肉白切（수육）。',
   '釜山鎮站附近、長年受在地人喜愛的漢堡排餐廳。',
   '大淵洞兩代經營的釜山式河豚湯（복국）。',
   '龍湖洞的豬肉湯飯店，2026 年米其林必比登。',
   '米其林收錄的是新平這一家；釜山站附近另有一家同名店。',
   '在機張海邊吃鮑魚粥，適合搭配東北海岸一日遊。',
   '公須村的稻草烤盲鰻（곰장어），以兩人份起售。',
   '建在海邊岩石上的寺廟，雨天階梯濕滑，請穿防滑的鞋。',
   '位於城市北部的山寺，山腳下有鴨肉料理與山菜拌飯餐廳。',
   '炭火烤豬橫膈膜（갈매기살），烤網邊還能一起烤蛋和泡菜。不接受訂位，現場候位。',
   '光復路巷弄裡、第三代接手的平壤與咸興冷麵老店。',
   '早上 06:00 開門的河蜆湯（재첩국）店，位於廣安里北側，適合吃早餐。',
   '清澈的釜山式與濃郁的密陽式豬肉湯飯一起吃，還有白切豬肉。水營站附近。',
  ],
  title='釜山美食地圖：在地餐廳、市場與景點',
  desc='Go2Busan 指南收錄的 {n} 個釜山餐廳、市場、咖啡館與景點互動地圖，可依地區篩選、複製連結分享，並附 Google 地圖路線。',
  h1='釜山美食地圖：指南中的在地餐廳、市場與景點',
  deck='地圖上的每個圖釘都是 Go2Busan 指南介紹過的地點。可依地區或類型篩選，點選圖釘就能看到招牌菜與路線，複製連結即可分享給朋友。',
  eyebrow='行程規劃 · 地圖', meta=['{n} 個地點', '{a} 個地區', '出發前請確認營業時間'],
  menu_idx=2, menu_label='招牌：', view_group='切換地圖與清單', view_map='地圖', view_list='清單', busan='釜山',
  privacy_note=('地圖圖磚由 OpenStreetMap 伺服器載入，不會設定 Cookie。「在 Google 地圖開啟」與「路線」會前往 Google 網站，Google 可能設定自己的 Cookie。詳見', '隱私權政策', '。'),
  bc=('首頁', '旅遊指南', '釜山地圖'), skip='跳到主要內容', nav=('旅遊指南', '關於 Go2Busan', '旅遊指南'),
  how='如何使用這張地圖',
  tips=['這是精選的簡短清單，並未涵蓋釜山所有店家。「在地推薦」是指南中標示為釜山在地作者推薦的地點。',
        '點選圖釘會開啟小卡片，顯示招牌菜、指南與路線。點選「路線」會開啟 Google 地圖並以該地點為目的地，可選擇地鐵、公車、計程車或步行。',
        '營業時間、價格與排隊情況會變動，出發前請查看最新資訊。',
        '點選任一地點的「收藏」即可建立自己的清單。「在 Google 地圖開啟路線」會依收藏順序串起這些地點；按下「複製這個檢視的連結」，篩選條件與選取的地點（例如 #area=nampo&cat=food&p=place-9）都會放進連結，對方打開就是同一個畫面。'],
  interactive='互動地圖', status='互動地圖需要 JavaScript。您仍可透過下方各地點開啟 Google 地圖。',
  loadbtn='顯示互動地圖', openbusan='在 Google 地圖開啟釜山',
  note=('目前顯示：', '。點選圖釘或任一地點的「在地圖上顯示」。'),
  filt_place='篩選地點', filt_area='依地區篩選', filt_cat='依類型篩選', all_areas='所有地區', all_cats='所有類型',
  save_btn='收藏', saved_btn='已收藏 ✓', saved_count='收藏的地點：{n}', saved_only='只顯示收藏的地點（{n}）', route_btn='在 Google 地圖開啟路線', clear_btn='清除',
  saved_hint='點選地點的「收藏」即可加入清單（只儲存在這台裝置）。', share_btn='複製這個檢視的連結',
  count='{n} 個地點', empty='沒有同時符合兩個條件的地點，請試試「所有地區」或「所有類型」。',
  plan='依地區規劃行程',
  plan_links=[('haeundae-neighborhood-guide', '海雲臺地區指南'), ('seomyeon-neighborhood-guide', '西面地區指南'), ('where-to-stay-busan', '釜山住哪裡：西面、海雲臺與廣安里比較'), ('local-food-by-neighborhood', '釜山各區美食指南'), ('three-days', '釜山三天兩夜行程（依地區安排）'), ('transit-card', '釜山交通卡與大眾運輸')],
  alt_og='從影島望向釜山港大橋',
  footer_tag='Go2Busan — 用在地視角旅行釜山', about='關於 Go2Busan', privacy='隱私權', disc='聯盟連結說明', lang_names=('English', '日本語', '繁體中文'),
 ),
 'ko': dict(
  dir='ko', htmllang='ko', locale='ko_KR', gmaps='ko', pill=[('/guides/busan-map/', 'EN', 'en'), ('/ja/guides/busan-map/', '日本語', 'ja'), ('/zh-tw/guides/busan-map/', '繁體中文', 'zh-Hant-TW')],
  own_loc_only=True, ko_primary=True,
  areas=['해운대', '서면·전포', '남포·중구', '동래·온천장', '범일동', '부산대', '감천·송도·사하', '영도', '광안리·민락', '대연·용호', '부산역·수정동', '기장 해안', '범어사'],
  cats=['맛집', '시장', '카페', '볼거리', '온천'],
  badge_local='로컬 추천', badge_guide='가이드 수록',
  show='지도에서 보기', open='구글 지도에서 열기', dirs='길찾기', read='가이드 읽기', read_en='영문 가이드 읽기',
  why=['부산을 대표하는 해변. 동부산 하루 코스의 출발점으로 좋다.', '해변에서 걸어서 금방인 시장. 떡볶이·어묵 같은 분식을 가볍게 맛보기 좋다.', '바다 앞에서 먹는 저녁 해산물. 주문 전에 메뉴판과 총액을 꼭 확인하자.', '해운대역 뒤편 옛 주택가에 들어선 카페·작은 식당 골목.', '양·대창 등 소 특수부위 구이. 고기 좋아하는 일행의 저녁 선택지.', '해운대 복국의 대표 노포 중 하나. 1층 국 식당은 24시간 운영으로 안내돼 있다.', '돼지국밥과 밀면 등 부산 일상 음식을 먹기 좋은 도심 거점.', '씨앗호떡 같은 길거리 간식을 먹으며 둘러보기 좋은 구도심.', '부산 대표 수산시장. 주문 전 무게·가격·상차림비를 확인하자.', '골목 먹거리와 야시장이 있는 시장.', '깡통시장 근처의 부산식 돼지갈비 튀김.', '유부주머니를 넣은 따뜻한 유부전골 한 그릇.', '맵기가 과하지 않은 양념 쭈꾸미.', '온천장의 대형 전통 온천 목욕 시설.', '동래의 역사를 따라 걷기 좋은 읍성 터.', '시장을 둘러보다 마음에 드는 떡볶이를 골라 먹는 재미.', '짜장면과 탕수육으로 유명한 중식당.', '온천장역 근처, 모모스 브랜드가 시작된 카페.', '낙지·곱창·새우를 넣은 부산식 매운 전골, 낙곱새.', '동네 사람들이 줄 서는 돼지국밥 한 그릇.', '부산대 앞 카레 양념 치킨.', '줄이 긴 일본식 돈카츠 집.', '간단한 일본식 가정식 정식.', '언덕을 따라 이어지는 알록달록한 마을. 이른 시간에, 편한 신발로.', '송도 해안 산책과 주변 볼거리를 묶기 좋은 해변.', '송도해수욕장 근처에서 아침으로 먹는 대구탕.', '노을 풍경으로 잘 알려진 넓은 해변.', '옛 항구 동네 분위기 속에서 마시는 커피.', '달맞이길 쪽 복국집. 주문 전에 어종과 가격을 확인하자.', '소고기국밥·선지국밥 추천 맛집. 비슷한 이름의 가게가 있으니 33번지를 확인.', '광안대교를 정면으로 보는 해변. 토요일 밤에는 드론쇼가 열린다.', '민락골목시장 입구의 대만 우육탕면 집. 미쉐린 가이드 수록(별·빕구르망 아님).', '광안리 민락 쪽 끝의 1982년부터 이어 온 횟집. 층별 좌석과 코스가 있다.', '1층에서 활어를 고르는 직판장. 무게·손질 방식·상차림비를 먼저 물어보자.', '민락동 숯불 떡갈비. 2026년 미쉐린 빕구르망에 새로 선정됐다.', '민락동 메밀냉면. 미쉐린 2027 사전 공개 명단에 올랐다.', '남천동의 세련된 분위기 돼지국밥. 미쉐린 2024 빕구르망.', '마린시티 메밀국수. 2026년 빕구르망 신규 선정.', '8시간 넘게 끓인 진한 국물의 돼지국밥. 달맞이길 초입.', '해운대로의 가격대 높은 일식 갓포. 미쉐린 신규 수록.', '부산진구 냉면집. 미쉐린 신규 수록.', '전포대로의 곰탕집. 미쉐린 신규 수록.', '보수동 책방골목의 저녁 횟집. 그때그때 제철 생선으로 회를 낸다.', '남포동 노포. 맑은 멸치 육수의 완당이 대표 메뉴.', '넉넉한 치즈로 유명한 부산 피자집. 대기 방식을 먼저 확인하자.', '청학동의 작은 이탈리안. 오후 브레이크타임이 있다.', '남포에서 영도대교를 건너면 바로인 대만 음식점. 공식 자료상 화요일 휴무.', '바다 위 절벽을 따라 난 골목. 주민이 사는 곳이니 조용히.', '영도 끝자락의 해안 공원. 다누비열차 운행 상황을 먼저 확인하자.', '수정시장의 작은 가게. 1989년부터 돼지머리 수육을 낸다.', '부산진역 근처, 오래 사랑받은 함박스테이크 집.', '대연동에서 2대째 이어 온 부산식 복국.', '용호동 돼지국밥집. 2026 미쉐린 빕구르망.', '미쉐린이 수록한 곳은 신평점. 부산역 근처의 같은 이름 가게와 다르다.', '기장 바닷가에서 먹는 전복죽. 동부산 해안 코스와 묶기 좋다.', '공수마을의 짚불 곰장어. 2인분부터 판다.', '바닷가 바위 위의 절. 비 오는 날 계단이 미끄러우니 미끄럼 방지 신발 추천.', '도심 북쪽의 산사. 아래쪽에 오리 요리·산채비빔밥 식당이 모여 있다.', '숯불에 굽는 갈매기살. 그릴 가장자리에서 계란과 김치도 함께 익힌다. 예약은 받지 않는다.', '광복로에서 한 블록 들어간 3대째 평양·함흥냉면집.', '06:00에 문을 여는 재첩국집. 광안리 북쪽이라 아침 식사로 좋다.', '맑은 부산식과 진한 밀양식 돼지국밥을 함께 낸다. 수육도. 수영역 근처.'],
  menu_idx=None, menu_label='대표 메뉴:', menu_text={'Palpal Yangdaechang': '양대창 구이', 'Geumsubokguk': '복국(복지리·복매운탕)', 'Kkang Dwaehu': '돼지갈비 튀김', 'Kkangtong Golmok Halmae Yubu Jeongol': '유부전골', 'Nampo Jjukkumi': '쭈꾸미볶음', 'Mimiru': '짜장면·탕수육', 'MOMOS Coffee Oncheon Flagship': '스페셜티 커피', 'Gaemi-jip (Beomil-dong)': '낙곱새', '60-Year-Old Traditional Halmae Gukbap': '돼지국밥', 'Hoho Chicken House': '카레 치킨', 'Tonshou': '돈카츠', 'Yamabento': '일본식 정식', 'Soksihwonhae Daegutang (Songdo)': '대구탕', 'MOMOS Coffee Yeongdo Roastery': '스페셜티 커피', 'Park Okhee Halmaejip Original Bokguk': '복국', 'Haeundae Wonjo Halmae Gukbap': '소고기국밥·선지국밥', 'Yongkangzzie': '우육탕면', 'THE Bangpaje': '제철 회 코스', 'Millak Fishermen’s Live Fish Direct Market': '활어 즉석 손질', 'Songheonjip': '숯불 떡갈비', 'Yangkyungoak': '메밀냉면', 'Anmok': '돼지국밥', 'Moemiljip': '메밀국수', 'Geodae Dwaeji Gukbap': '돼지국밥', 'Jyugajeonghyo': '일식 갓포 코스', 'Yujinok': '냉면', 'Busan Hyoja Gukbap': '곰탕', 'Yonggwang Hoetjip': '제철 회(미나리 곁들임)', '18 Beon Wandangjip': '완당', 'Lee Jae Mo Pizza': '치즈 피자', 'Grazie': '감자 뇨키·먹물 리소토', 'Ttosia': '홍소우육면·꿔바로우', '88 Suyuk': '돼지머리 수육', 'Gogwan Hambak': '함박스테이크', 'Chowon Bokguk': '복국', 'Hapcheon Gukbapjip': '돼지국밥', 'Jeongjitgan (Sinpyeong)': '돼지국밥', 'Gijang Kkeutjip (Jukseong)': '전복죽', 'Gijang Haebyeon Jjippul Gomjangeo': '짚불 곰장어', 'Obanjang': '숯불 갈매기살', 'Wonsanmyeonok 1953': '평양냉면·함흥냉면', 'Halmae Jaecheopguk Busan Main Branch': '재첩국·재첩정식', 'Umyongbaek Dwaeji Gukbap': '돼지국밥·돼지수육'},
  title='부산 맛집 지도: 로컬 식당·시장·볼거리 한눈에',
  desc='Go2Busan 가이드에 소개된 부산 맛집·시장·카페·볼거리 {n}곳을 한 장의 지도에. 동네별로 골라 보고, 링크 하나로 친구와 공유하세요.',
  h1='부산 맛집 지도: 가이드에 소개한 식당·시장·볼거리',
  deck='지도 위 핀은 모두 Go2Busan 가이드에 나온 곳입니다. 동네·종류로 걸러 보고, 핀을 누르면 대표 메뉴와 길찾기가 뜹니다. 링크를 복사하면 보고 있는 화면 그대로 공유됩니다.',
  eyebrow='여행 준비 · 지도', meta=['{n}곳', '{a}개 지역', '방문 전 영업시간 확인'],
  view_group='지도·목록 전환', view_map='지도', view_list='목록', busan='부산',
  bc=('홈', '여행 가이드', '부산 맛집 지도'), skip='본문 바로가기', nav=('여행 가이드', 'Go2Busan 소개', '주요 메뉴'),
  how='이 지도 사용법',
  tips=['부산의 모든 가게를 담은 목록이 아니라 가이드에서 직접 다룬 곳만 골랐습니다. ‘로컬 추천’은 부산에 사는 필자가 추천한 곳이라고 가이드에 밝힌 곳입니다.',
        '핀을 누르면 대표 메뉴·가이드·길찾기를 담은 작은 카드가 열립니다. ‘길찾기’는 그 장소를 도착지로 한 구글 지도를 엽니다.',
        '영업시간·가격·대기는 수시로 바뀝니다. 출발 전에 최신 정보를 확인하세요.',
        '‘저장’을 누르면 이 기기에만 나만의 목록이 만들어집니다. ‘이 화면 링크 복사’를 누르면 필터와 선택한 장소(예: #area=nampo&cat=food&p=place-9)가 링크에 담겨, 받은 사람도 같은 화면을 엽니다.'],
  interactive='인터랙티브 지도', status='인터랙티브 지도는 자바스크립트가 필요합니다. 아래 각 장소에서 구글 지도를 열 수 있습니다.',
  loadbtn='지도 보기', openbusan='구글 지도에서 부산 열기',
  note=('선택한 곳: ', '. 핀이나 각 장소의 ‘지도에서 보기’를 눌러 보세요.'),
  privacy_note=('지도 타일은 OpenStreetMap 서버에서 불러오며 쿠키를 남기지 않습니다. ‘구글 지도에서 열기’와 ‘길찾기’는 구글 사이트로 이동하며, 구글이 자체 쿠키를 설정할 수 있습니다. 자세한 내용은 ', '개인정보 처리방침', '을 참고하세요.'),
  filt_place='장소 필터', filt_area='지역으로 고르기', filt_cat='종류로 고르기', all_areas='전체 지역', all_cats='전체 종류',
  save_btn='저장', saved_btn='저장됨 ✓', saved_count='저장한 곳: {n}', saved_only='저장한 곳만 보기 ({n})', route_btn='구글 지도에서 경로 열기', clear_btn='비우기',
  saved_hint='장소의 ‘저장’을 누르면 이 기기에만 저장됩니다.', share_btn='이 화면 링크 복사',
  count='{n}곳', empty='두 조건에 모두 맞는 곳이 없습니다. ‘전체 지역’이나 ‘전체 종류’를 눌러 보세요.',
  plan='지역별로 둘러보기',
  plan_links=[('haeundae-food-guide', '해운대 맛집 가이드'), ('gwangalli-neighborhood-guide', '광안리 가이드'), ('kkangtong-market-food-guide', '남포·깡통시장 먹거리'), ('dongnae-hot-spring-half-day', '동래 반나절 코스'), ('yeongdo-half-day-coastal-route', '영도 반나절 해안 코스'), ('beomeosa-food-guide', '범어사 맛집 가이드')],
  alt_og='영도에서 바라본 부산항대교',
  footer_tag='Go2Busan — 부산 사람이 쓰는 부산 여행 가이드', about='Go2Busan 소개', privacy='개인정보 처리방침', disc='제휴 링크 안내', lang_names=('English', '日本語', '繁體中文'),
 ),
}

# The existing JA and zh-TW maps intentionally retain their own visual system.
# Keep this shared CSS in sync with both localized map pages; EN has a separate design.
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
STYLE_JA_TW = "\n.g2b-map-layout{display:grid;gap:20px;padding-bottom:48px}\n.g2b-map-panel{border:1px solid rgba(0,0,0,.1);border-radius:16px;overflow:hidden;background:#eef3f2}\n.g2b-map-frame{display:block;width:100%;height:min(60vh,420px);border:0}\n.g2b-map-placeholder{padding:20px;display:grid;gap:12px;min-height:180px;align-content:center}\n.g2b-map-placeholder p{margin:0}\n.g2b-map-load{justify-self:start;min-height:44px;padding:10px 18px;border-radius:999px;border:0;background:#155e57;color:#fff;font:inherit;font-weight:600;cursor:pointer}\n.g2b-map-note{font-size:.9rem;opacity:.8;margin:0;padding:10px 14px;background:#fff}\n.g2b-filters{display:grid;gap:10px}\n.g2b-filter-row{display:flex;flex-wrap:wrap;gap:8px}\n.g2b-filter-row button{min-height:40px;padding:6px 14px;border-radius:999px;border:1px solid rgba(0,0,0,.18);background:#fff;font:inherit;font-size:.92rem;cursor:pointer}\n.g2b-filter-row button.is-active{background:#155e57;border-color:#155e57;color:#fff}\n.g2b-place-list{list-style:none;margin:0;padding:0;display:grid;gap:12px}\n.g2b-place{border:1px solid rgba(0,0,0,.1);border-radius:14px;padding:14px 16px;background:#fff}\n.g2b-place.is-selected{border-color:#155e57;box-shadow:0 0 0 2px rgba(21,94,87,.25)}\n.g2b-place h3{margin:6px 0 2px;font-size:1.1rem;overflow-wrap:anywhere}\n.g2b-place h3 span{font-weight:400;font-size:.9rem;opacity:.75;word-break:keep-all;display:inline-block}\n.g2b-place p{margin:4px 0}\n.g2b-place-area{font-size:.88rem;opacity:.75}\n.g2b-place-top{display:flex;gap:8px;flex-wrap:wrap;font-size:.78rem;text-transform:uppercase;letter-spacing:.04em}\n.g2b-place-badge{padding:2px 8px;border-radius:999px;background:#eef3f2}\n.g2b-place-badge.is-local{background:#fde7c8}\n.g2b-place-actions{display:flex;flex-wrap:wrap;gap:8px 14px;margin-top:10px;align-items:center}\n.g2b-place-actions a,.g2b-place-actions button{min-height:40px;display:inline-flex;align-items:center;font:inherit;font-size:.95rem}\n.g2b-place-show{padding:6px 14px;border-radius:999px;border:1px solid #155e57;background:#fff;color:#155e57;font-weight:600;cursor:pointer}\n.g2b-map-count{margin:0;font-size:.92rem}\n.g2b-savedbar{display:grid;gap:8px;border:1px solid rgba(0,0,0,.1);border-radius:14px;padding:12px 14px;background:#fff}\n.g2b-savedbar-count{margin:0;font-size:.9rem;font-weight:600}\n.g2b-savedbar-actions{display:flex;flex-wrap:wrap;gap:8px}\n.g2b-savedbar-btn{min-height:40px;display:inline-flex;align-items:center;padding:6px 14px;border-radius:999px;border:1px solid rgba(0,0,0,.18);background:#fff;font:inherit;font-size:.9rem;cursor:pointer}\n.g2b-savedbar-btn:disabled{opacity:.55;cursor:not-allowed}\n.g2b-savedbar-btn.is-active{background:#155e57;border-color:#155e57;color:#fff}\n.g2b-savedbar-route{border-color:#155e57;color:#155e57;text-decoration:none}\n.g2b-savedbar-hint{margin:0;font-size:.82rem;opacity:.75;line-height:1.5}\n.g2b-share-row{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0}\n.g2b-map-share{min-height:40px;padding:6px 13px;border-radius:999px;border:1px dashed rgba(0,0,0,.25);background:#fff;font:inherit;font-size:.82rem;cursor:pointer}\n.g2b-map-share-status{font-size:.82rem;color:#155e57}\n.g2b-place-save{padding:6px 14px;border-radius:999px;border:1px solid rgba(0,0,0,.18);background:#fff;font-weight:600;cursor:pointer}\n.g2b-place-save[aria-pressed=\"true\"]{border-color:#155e57;background:#e7f1ef;color:#155e57}\n.g2b-place.is-saved{border-color:#155e57}\n.g2b-map-layout [hidden]{display:none!important}\n@media (max-width:899px){.g2b-filter-row{flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch;padding-bottom:4px;scrollbar-width:thin}.g2b-filter-row button{flex:0 0 auto}}\n@media (min-width:900px){.g2b-map-layout{grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);align-items:start}.g2b-map-sticky{position:sticky;top:84px}.g2b-map-frame{height:560px}}\n"

# Korean-only summary under the map: every area with its restaurants/markets/cafés as links to the
# matching pin (#area=..&p=place-N), then hand-picked themes. Names resolve against P by Korean name.
KO_THEMES = [
 ('해장·국밥', '아침 일찍 여는 집과 국밥·복국·대구탕부터', ['금수복국', '속시원해대구탕 송도본점', '할매재첩국 부산본점', '해운대원조할매국밥', '60년전통할매국밥', '부산효자국밥', '합천국밥집', '거대 돼지국밥', '엄용백 돼지국밥', '안목', '정짓간', '박옥희할매집원조복국', '초원복국']),
 ('시장 먹거리', '시장 골목에서 골라 먹는 한 접시', ['부평깡통시장', '해운대시장', '자갈치시장', '민락어민활어직판장', '깡돼후', '깡통골목할매유부전골', '남포쭈꾸미', '18번완당집', '동래시장', '남포동·BIFF광장']),
 ('숯불·구이', '고기 저녁이 필요할 때', ['팔팔양대창', '오반장', '송헌집', '88돼지집', '기장해변짚불곰장어']),
 ('미쉐린 수록', '별·빕구르망과 함께 가이드에 오른 곳', ['융캉찌에', '송헌집', '양경옥', '뫼밀집', '거대 돼지국밥', '쥬가정효', '유진옥', '부산효자국밥', '합천국밥집', '안목', '정짓간']),
 ('커피·카페', '커피 한 잔과 골목 산책', ['모모스커피 온천장 본점', '모모스커피 영도 로스터리', '해리단길', '그라치에', '또시아']),
 ('바다·야경 코스', '맛집과 묶어 걷기 좋은 곳', ['광안리해수욕장', '해운대해수욕장', '송도해수욕장', '다대포해수욕장', '흰여울문화마을', '태종대', '해동용궁사', '범어사', '동래읍성']),
]

def ko_curated():
    id_by_ko = {p[1]: i for i, p in enumerate(P, 1)}
    area_by_ko = {p[1]: p[2] for p in P}
    by_area = {}
    for i, (name, ko, area, cat, why, guide, query, local) in enumerate(P, 1):
        label = CULTURE.get(name, {}).get('ko', {}).get('name', ko)
        by_area.setdefault(area, []).append((i, label, cat))
    def link(i, ko, area):
        return f'<a href="#area={area}&amp;p=place-{i}">{e(ko)}</a>'
    rows = []
    labels = LANGS['ko']['areas']
    for j, (key, _en_label) in enumerate(AREAS):
        label = labels[j]
        here = by_area.get(key, [])
        if not here:
            continue
        food = [r for r in here if r[2] in ('food', 'market', 'cafe')]
        other = [r for r in here if r[2] in ('sight', 'spa')]
        places = ' · '.join(link(i, ko, key) for i, ko, cat in food)
        sights = ''
        if other:
            sights = '<span class="ko-area-sights">볼거리·온천: ' + ' · '.join(link(i, ko, key) for i, ko, cat in other) + '</span>'
        rows.append(f'<li><p class="ko-area-name"><a href="#area={key}"><strong>{e(label)}</strong></a> <span class="ko-area-count">{len(here)}곳</span></p><p class="ko-area-places">{places}</p>{sights}</li>')
    themes = []
    for title, desc, kos in KO_THEMES:
        links = []
        for ko in kos:
            assert ko in id_by_ko, ko
            links.append(link(id_by_ko[ko], ko, area_by_ko[ko]))
        themes.append(f'<li><strong>{e(title)}</strong> <span class="ko-theme-desc">{e(desc)}</span><p>{' · '.join(links)}</p></li>')
    return ('<section class="shell ko-curated" aria-labelledby="ko-curated-title">'
            '<h2 id="ko-curated-title">동네별·테마별로 한눈에 보기</h2>'
            '<p class="ko-curated-lead">동네 이름을 누르면 그 지역만 지도에 남습니다. 가게 이름을 누르면 그 핀으로 지도가 이동하고 카드가 열립니다.</p>'
            f'<ul class="ko-area-list">{"".join(rows)}</ul>'
            '<h3>테마로 고르기</h3>'
            f'<ul class="ko-themes">{"".join(themes)}</ul>'
            '</section>')

STYLE_KO_CURATED = "\n.ko-curated{padding:0 0 44px}\n.ko-curated h2{font-family:var(--serif);font-size:1.5rem;line-height:1.3;margin:0 0 6px}\n.ko-curated h3{font-family:var(--serif);font-size:1.2rem;margin:6px 0 10px}\n.ko-curated-lead{margin:0 0 16px;color:#526174;font-size:.95rem;line-height:1.7}\n.ko-area-list{list-style:none;margin:0 0 28px;padding:0;display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(270px,1fr))}\n.ko-area-list li{border:1px solid #dce5ef;border-radius:14px;padding:14px 16px;background:#fff}\n.ko-area-name{margin:0 0 6px;font-size:1.06rem}\n.ko-area-name a{color:#0a192f;text-decoration:none}\n.ko-area-count{font-size:.82rem;color:#617084;font-weight:600}\n.ko-area-places{margin:0;font-size:.92rem;line-height:1.9;color:#344256}\n.ko-area-places a,.ko-themes a{color:#145bc5;text-decoration:none;border-bottom:1px solid #c6d5e8}\n.ko-area-sights{display:block;margin-top:6px;font-size:.84rem;line-height:1.9;color:#617084}\n.ko-themes{list-style:none;margin:0;padding:0;display:grid;gap:10px}\n.ko-themes li{border:1px dashed #dce5ef;border-radius:12px;padding:12px 14px;background:#fbfdff;line-height:1.9;font-size:.95rem}\n.ko-themes p{margin:2px 0 0}\n.ko-theme-desc{color:#617084;font-size:.86rem}\n"

def build(code, L):
    L = dict(L, desc=L['desc'].format(n=len(P)))
    locale_page_path = os.path.join(ROOT, L['dir'], 'guides', 'busan-map', 'index.html')
    style = f"<style>{STYLE_JA_TW}{STYLE_KO_CURATED if code == 'ko' else ''}</style>"
    assert len(L['why']) == len(P), f'{code}: {len(L["why"])} descriptions for {len(P)} places'
    url = f"{B}/{L['dir']}/guides/busan-map/"
    en_url, ja_url, tw_url = f'{B}/guides/busan-map/', f'{B}/ja/guides/busan-map/', f'{B}/zh-tw/guides/busan-map/'
    cards, items = [], []
    for i, (name, ko, area, cat, why, guide, query, local) in enumerate(P, 1):
        cul = CULTURE.get(name, {}).get(code)
        if cul:
            links = ''.join(f'<a href="{e("https://www.google.com/maps/search/?api=1&query=" + q(t))}" target="_blank" rel="noopener noreferrer" data-map-open>{e(label)}</a>' for t, label in cul['map_searches'])
            h3 = e(cul['name']) if not cul['span'] else e(cul['name']) + ' <span lang="ko">' + e(cul['span']) + '</span>'
            cards.append(f'''<li class="g2b-place" id="place-{i}" data-area="{area}" data-cat="{cat}" data-query="{e(cul['query'])}">
<div class="g2b-place-top"><span class="g2b-place-cat">{e(cul['cat'])}</span><span class="g2b-place-badge">{e(cul['badge'])}</span></div>
<h3>{h3}</h3>
<p class="g2b-place-area">{e(cul['area'])}</p>
<p class="g2b-place-menu"><strong>{e(cul['menu_label'])}</strong> {e(cul['menu'])}</p><p class="g2b-place-why">{e(cul['why'])}</p>
<div class="g2b-place-actions"><button type="button" class="g2b-place-save" data-place-save aria-pressed="false">{e(L['save_btn'])}</button>{links}<a href="{e(cul['guide'])}"{cul['attrs']} data-map-guide>{e(cul['read'])}</a></div>
</li>''')
            items.append({"@type": "ListItem", "position": i, "name": cul['name'], "url": B + cul['guide']})
            continue
        guide_path, has_fragment, guide_fragment = guide.partition('#')
        place_slug = PLACE_LOC.get(name, {}).get(L['dir'])
        guide_slug = LOC_BY_LANG.get(L['dir'], {}).get(guide_path) or (None if L.get('own_loc_only') else LOC.get(guide_path))
        if place_slug:
            href, lang_attr, label = f"/{L['dir']}/guides/{place_slug}/", '', L['read']
        elif guide_slug:
            anchor = guide_fragment
            if has_fragment:
                anchor = ANCHOR_MAP.get(L['dir'], {}).get(guide_path, {}).get(guide_fragment, guide_fragment)
            if anchor and not has_id(f"/{L['dir']}/guides/{guide_slug}/", anchor):
                anchor = None
            suffix = f"#{anchor}" if anchor else ''
            href, lang_attr, label = f"/{L['dir']}/guides/{guide_slug}/{suffix}", '', L['read']
        else:
            href, lang_attr, label = guide, ' hreflang="en" lang="en"', L['read_en']
        badge = f'<span class="g2b-place-badge is-local">{e(L["badge_local"])}</span>' if local else f'<span class="g2b-place-badge">{e(L["badge_guide"])}</span>'
        ai = [k for k, _ in AREAS].index(area); ci = [k for k, _ in CATS].index(cat)
        name_out = L.get('name_overrides', {}).get(name, name)
        cat_out = L.get('cat_overrides', {}).get(name, L['cats'][ci])
        area_out = L.get('area_overrides', {}).get(name, L['areas'][ai])
        search = f'https://www.google.com/maps/search/?api=1&query={q(query)}'
        dirs = f'https://www.google.com/maps/dir/?api=1&destination={q(query)}'
        mi = L['menu_idx']
        menu = f'<p class="g2b-place-menu"><strong>{e(L["menu_label"])}</strong> {e(MENU[name][mi])}</p>' if name in MENU and mi is not None else (f'<p class="g2b-place-menu"><strong>{e(L["menu_label"])}</strong> {e(L["menu_text"][name])}</p>' if name in L.get('menu_text', {}) else '')
        cards.append(f'''<li class="g2b-place" id="place-{i}" data-area="{area}" data-cat="{cat}" data-query="{e(query)}"{coord_attrs(name)}>
<div class="g2b-place-top"><span class="g2b-place-cat">{e(cat_out)}</span>{badge}</div>
<h3>{e(ko) if L.get('ko_primary') else e(name_out) + ' <span lang="ko">' + e(ko) + '</span>'}</h3>
<p class="g2b-place-area">{e(area_out)}</p>
{menu}<p class="g2b-place-why">{e(L['why'][i-1])}</p>
<div class="g2b-place-actions"><button type="button" class="g2b-place-save" data-place-save aria-pressed="false">{e(L['save_btn'])}</button><button type="button" class="g2b-place-show" data-map-show hidden>{e(L['show'])}</button><a href="{e(search)}" target="_blank" rel="noopener noreferrer" data-map-open>{e(L['open'])}</a><a href="{e(dirs)}" target="_blank" rel="noopener noreferrer" data-map-directions>{e(L['dirs'])}</a><a href="{e(href)}"{lang_attr} data-map-guide>{e(label)}</a></div>
</li>''')
        items.append({"@type": "ListItem", "position": i, "name": ko if L.get('ko_primary') else name_out, "url": B + href})
    area_chips = f'<button type="button" class="is-active" data-filter-area="all" aria-pressed="true">{e(L["all_areas"])}</button>' + ''.join(f'<button type="button" data-filter-area="{k}" aria-pressed="false">{e(L["areas"][j])}</button>' for j, (k, _) in enumerate(AREAS))
    cat_chips = f'<button type="button" class="is-active" data-filter-cat="all" aria-pressed="true">{e(L["all_cats"])}</button>' + ''.join(f'<button type="button" data-filter-cat="{k}" aria-pressed="false">{e(L["cats"][j])}</button>' for j, (k, _) in enumerate(CATS))
    page_ld = {"@context": "https://schema.org", "@type": "CollectionPage", "@id": url + "#page", "name": L['h1'], "description": L['desc'], "url": url, "inLanguage": L['htmllang'], "isPartOf": {"@type": "WebSite", "name": "Go2Busan", "url": B + "/"}, "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": L['bc'][0], "item": f"{B}/{L['dir']}/"}, {"@type": "ListItem", "position": 2, "name": L['bc'][1], "item": f"{B}/{L['dir']}/guides/"}, {"@type": "ListItem", "position": 3, "name": L['bc'][2], "item": url}]}
    pills = ''.join(f'<a class="language-pill" href="{h}" lang="{lg}">{t}</a>' for h, t, lg in L['pill'])
    meta = ''.join(f'<span>{e(m.format(n=len(P), a=len(AREAS)))}</span>' for m in L['meta'])
    plan = ''.join(f'<li><a href="/{L["dir"]}/guides/{s}/">{e(t)}</a></li>' for s, t in L['plan_links'])
    curated = ko_curated() if code == 'ko' else ''
    tips = ''.join(f'<li>{e(t)}</li>' for t in L['tips'])
    en_n, ja_n, tw_n = L['lang_names']
    return f'''<!doctype html>
<html lang="{L['htmllang']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(L['title'])} | Go2Busan</title>
<meta name="description" content="{e(L['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{en_url}"><link rel="alternate" hreflang="ja" href="{ja_url}"><link rel="alternate" hreflang="zh-TW" href="{tw_url}"><link rel="alternate" hreflang="ko" href="{B}/ko/guides/busan-map/"><link rel="alternate" hreflang="x-default" href="{en_url}">
<link rel="stylesheet" href="/assets/styles.css"><link rel="stylesheet" href="/assets/vendor/leaflet-1.9.4/leaflet.css"><link rel="stylesheet" href="/assets/busan-map.css"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:site_name" content="Go2Busan"><meta property="og:type" content="website"><meta property="og:locale" content="{L['locale']}">
<meta property="og:title" content="{e(L['title'])}">
<meta property="og:description" content="{e(L['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG}">
<meta property="og:image:alt" content="{e(L['alt_og'])}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(L['title'])}">
<meta name="twitter:description" content="{e(L['desc'])}">
<meta name="twitter:image" content="{OG}">
<script type="application/ld+json">{json.dumps(page_ld, ensure_ascii=False, separators=(',', ':'))}</script>
<script type="application/ld+json">{json.dumps(bc, ensure_ascii=False)}</script>
{style}
</head>
<body><a class="skip-link" href="#main">{e(L['skip'])}</a>
<header class="site-header"><div class="shell nav-wrap"><a class="brand" href="/{L['dir']}/"><span class="brand-mark brand-mark-image"><img src="/assets/go2busan-mark.svg" alt=""></span><span>Go2Busan</span></a><nav aria-label="{e(L['nav'][2])}"><a href="/{L['dir']}/guides/">{e(L['nav'][0])}</a><a href="/about.html">{e(L['nav'][1])}</a></nav><div style="display:flex;gap:8px;align-items:center">{pills}</div></div></header>
<main id="main">
<section class="article-hero shell"><div class="breadcrumbs"><a href="/{L['dir']}/">{e(L['bc'][0])}</a> / <a href="/{L['dir']}/guides/">{e(L['bc'][1])}</a> / {e(L['bc'][2])}</div><p class="eyebrow">{e(L['eyebrow'])}</p><h1>{e(L['h1'])}</h1><p class="article-deck">{e(L['deck'])}</p><div class="article-meta">{meta}</div></section>
<section class="quick-summary shell" aria-label="{e(L['how'])}"><p class="quick-summary-title">{e(L['how'])}</p><ul>{tips}</ul></section>
<div class="shell g2b-map-layout" data-view="both">
<div class="g2b-view-toggle" role="group" aria-label="{e(L['view_group'])}"><button type="button" data-view-btn="map" aria-pressed="false">{e(L['view_map'])}</button><button type="button" data-view-btn="list" aria-pressed="false">{e(L['view_list'])}</button></div>
<div class="g2b-map-sticky">
<div class="g2b-map-panel" data-map-panel>
<div class="g2b-map-placeholder" data-map-placeholder>
<p><strong>{e(L['interactive'])}</strong></p>
<p data-map-status>{e(L['status'])}</p>
<p><a href="https://www.google.com/maps/search/?api=1&amp;query=Busan" target="_blank" rel="noopener noreferrer">{e(L['openbusan'])}</a></p>
</div>
<p class="g2b-map-note" data-map-note hidden>{e(L['note'][0])}<span data-map-current>{e(L['busan'])}</span>{e(L['note'][1])}</p>
<p class="g2b-map-privacy">{e(L['privacy_note'][0])}<a href="/privacy.html">{e(L['privacy_note'][1])}</a>{e(L['privacy_note'][2])}</p>
</div>
</div>
<div>
<div class="g2b-filters" role="group" aria-label="{e(L['filt_place'])}">
<div class="g2b-filter-row" role="group" aria-label="{e(L['filt_area'])}">{area_chips}</div>
<div class="g2b-filter-row" role="group" aria-label="{e(L['filt_cat'])}">{cat_chips}</div>
<p class="g2b-map-count" aria-live="polite" data-map-count>{e(L['count'].format(n=len(P)))}</p>
<div class="g2b-savedbar" data-saved-bar>
<p class="g2b-savedbar-count" aria-live="polite" data-saved-count>{e(L['saved_count'].format(n=0))}</p>
<div class="g2b-savedbar-actions">
<button type="button" class="g2b-savedbar-btn" data-saved-only aria-pressed="false" disabled>{e(L['saved_only'].format(n=0))}</button>
<a class="g2b-savedbar-btn g2b-savedbar-route" data-saved-route target="_blank" rel="noopener noreferrer" hidden>{e(L['route_btn'])}</a>
<button type="button" class="g2b-savedbar-btn" data-saved-clear disabled>{e(L['clear_btn'])}</button>
</div>
<p class="g2b-savedbar-hint" data-saved-hint>{e(L['saved_hint'])}</p>
<p class="g2b-savedbar-hint" data-saved-note hidden></p>
<p class="g2b-share-row"><button type="button" class="g2b-map-share" data-map-share>{e(L['share_btn'])}</button><span class="g2b-map-share-status" role="status" aria-live="polite" data-map-share-status hidden></span></p>
</div>
</div>
<ul class="g2b-place-list" data-place-list>
{chr(10).join(cards)}
</ul>
<p data-map-empty hidden>{e(L['empty'])}</p>
</div>
</div>
{curated}
<section class="shell" style="padding:0 0 48px"><h2>{e(L['plan'])}</h2><ul>{plan}</ul></section>
</main>
<footer class="site-footer"><div class="shell"><p>{e(L['footer_tag'])}</p><div class="footer-links"><a href="/guides/busan-map/">{en_n}</a><a href="/ja/guides/busan-map/">{ja_n}</a><a href="/zh-tw/guides/busan-map/">{tw_n}</a><a href="/about.html">{e(L['about'])}</a><a href="/privacy.html">{e(L['privacy'])}</a> <a href="/disclosure.html">{e(L['disc'])}</a></div></div></footer>
<script defer src="/assets/js/analytics.js"></script>
<script defer src="/assets/vendor/leaflet-1.9.4/leaflet.js"></script>
<script defer src="/assets/js/busan-map.js"></script>
</body></html>
'''

for code, L in LANGS.items():
    locale_page_path = os.path.join(ROOT, L['dir'], 'guides', 'busan-map', 'index.html')
    os.makedirs(os.path.dirname(locale_page_path), exist_ok=True)
    open(locale_page_path, 'w', encoding='utf-8').write(build(code, L))
    print(code, 'title chars', len(L['title']) + 10)
