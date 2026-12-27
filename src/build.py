#!/usr/bin/env python3
"""ブライト覇王伝 公式サイトの生成スクリプト。

  python3 -I site/bright/src/build.py

src/template.html に日本語・英語の文言を流し込み、
site/bright/index.html（日本語）と site/bright/en/index.html（英語）を書き出す。
文言を直すときは、このファイルの JA / EN を直して、もう一度実行する。
"""
import html, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# 公開するときの URL（未定。決まったらここを直して再生成する）
SITE = 'https://brighthaoden.01-infinity.com/'
APP_STORE = 'https://apps.apple.com/app/id6848801595'
GOOGLE_PLAY = 'https://play.google.com/store/apps/details?id=com.brighthaoden.app'

E = html.escape

# ------------------------------------------------------------------ 文言
JA = {
  'lang': 'ja', 'logo': 'ブライト覇王伝',
  'meta.site': 'ブライト覇王伝 公式サイト',
  'meta.title': 'ブライト覇王伝 公式サイト｜戦闘力「1」の少年が、英雄の魂で成り上がる',
  'meta.desc': '15歳の測定で、戦闘力はたった「1」。S級の兄に捨てられた少年ブライトが、五英雄の魂と仲間を得て大陸に挑む。物語は最後まで無料で読める、全編イラストの王道ファンタジーRPG。iOS／Android 基本無料。',
  'meta.ogdesc': '戦闘力「1」で追放された少年が、五英雄の魂と仲間を得て大陸に挑む。物語は最後まで無料。iOS／Android 基本無料の王道ファンタジーRPG。',
  'meta.ogalt': '丘の上に立つ少年ブライトと、背後に浮かぶ五人の英雄の魂。眼下に広がる大陸。',
  'meta.locale': 'ja_JP',
  'a11y.skip': '本文へ移動', 'a11y.nav': 'サイト内の案内', 'a11y.menu': 'メニューを開く',
  'a11y.scroll': '物語へ進む', 'a11y.lightbox': '画像の拡大表示', 'a11y.close': '閉じる',
  'nav.story': '物語', 'nav.chars': '登場人物', 'nav.world': '章と舞台', 'nav.game': '遊び方',
  'nav.screens': '画面', 'nav.news': 'お知らせ', 'nav.faq': 'よくある質問',
  'langLabel': 'English', 'langOther': 'en', 'langHref': 'en/',
  'cta.short': '無料で遊ぶ', 'cta.dock': '基本無料で遊ぶ',
  'hero.alt': '丘の上に立つ少年ブライト。背後に五人の英雄の魂が浮かび、眼下には五つの国が広がる。',
  'hero.meterK': '測定結果　戦闘力', 'hero.meterLabel': '測定結果：戦闘力 1',
  'hero.catch': 'E級は、ぼくひとりだけだった。<br>――それでも少年は、英雄の魂を宿していた。',
  'hero.free': '基本無料　｜　物語は最後まで無料で読めます',
  'store.apple.s': 'App Store で', 'store.apple.l': 'ダウンロード',
  'store.google.s': 'Google Play で', 'store.google.l': '手に入れよう',
  'story.h': 'どん底から始まる、王道の物語',
  'story.alt': '測定の水晶に手を置く少年ブライト。周りの子どもたちが笑っている。',
  'story.cap': '序章「空の器」より',
  'story.body': '''
<p class="story__lead">覇国ガルドでは、十五歳になった子どもは皆、力を測られる。</p>
<p>水晶に手を置いた少年ブライトの数字は「1」。<br>その年、E級はブライトひとりだけだった。</p>
<p>立ち会ったS級の兄・ジークハルトは、冷たく言い放つ。<br>転送の光に飲まれ、目を開けると、そこは大陸の隅――魔獣の巣窟。</p>
<p>死にかけた少年を救ったのは、追われる国の王女セレス。<br>そして占い師は告げる。<br><strong>「あなたの中には、古い時代の五人の英雄の魂が眠っている」</strong></p>
<p>辺境の村ラグナで、少年は初めての仲間と出会う。<br>数字では測れない強さで、どん底から大陸へ。</p>''',
  'quote.label': '物語の一節', 'quote.text': '無能な弟など、<br>俺にはいらない。', 'quote.who': '―― S級の兄・ジークハルト',
  'chars.h': '登場人物', 'chars.laterH': '旅の先で出会う者たち',
  'world.h': '五つの国をめぐる、全七章',
  'world.lead': '序章から終章まで、ひとつながりの長編。章はさらに「話」に分かれていて、すきま時間に一話ずつ読み進められます。',
  'world.railLabel': '章の一覧（横にスクロールできます）', 'world.hint': '← 横にスワイプ →',
  'world.ep': '{n}話',
  'game.h': '手軽で、奥深い',
  'ss.h': 'ゲーム画面',
  'dl.h': 'さあ、成り上がりの旅へ。',
  'dl.body': '物語は課金なしで最後まで読めます。会話を読むのに食料はいりません。',
  'dl.note': '対応：iOS 16 以降（iPhone）／ Android 8.0 以降　基本無料（アイテム課金あり）',
  'news.h': 'お知らせ',
  'faq.h': 'よくある質問',
  'ftr.support': 'サポート・お問い合わせ', 'ftr.privacy': 'プライバシーポリシー', 'ftr.terms': '利用規約',
  'ftr.tokusho': '特定商取引法に基づく表記', 'ftr.shikin': '資金決済法に基づく表示',
  'ftr.note': 'Apple および Apple ロゴは、米国その他の国で登録された Apple Inc. の商標です。App Store は Apple Inc. のサービスマークです。Google Play および Google Play ロゴは Google LLC の商標です。',
  'ftr.owner': '株式会社インフィニティ（INFINITY GAMES）',
}

EN = {
  'lang': 'en', 'logo': 'Bright: Hero King Saga',
  'meta.site': 'Bright: Hero King Saga — Official Site',
  'meta.title': 'Bright: Hero King Saga — Official Site | From Combat Power 1 to Hero King',
  'meta.desc': 'Combat Power: just "1". Cast out by his S-rank brother, Bright rises from rock bottom with the souls of five ancient heroes. A fully illustrated fantasy RPG whose whole story is free to read. Free to play on iOS and Android.',
  'meta.ogdesc': 'Cast out with Combat Power "1", a boy rises with the souls of five heroes. The whole story is free. Free-to-play fantasy RPG for iOS and Android.',
  'meta.ogalt': 'Bright stands on a hill, the souls of five heroes glowing behind him, a continent spread below.',
  'meta.locale': 'en_US',
  'a11y.skip': 'Skip to content', 'a11y.nav': 'Site navigation', 'a11y.menu': 'Open menu',
  'a11y.scroll': 'Go to the story', 'a11y.lightbox': 'Enlarged image', 'a11y.close': 'Close',
  'nav.story': 'Story', 'nav.chars': 'Characters', 'nav.world': 'Chapters', 'nav.game': 'Gameplay',
  'nav.screens': 'Screens', 'nav.news': 'News', 'nav.faq': 'FAQ',
  'langLabel': '日本語', 'langOther': 'ja', 'langHref': '../',
  'cta.short': 'Play free', 'cta.dock': 'Play for free',
  'hero.alt': 'Bright stands on a hill. The souls of five heroes glow behind him; five nations spread out below.',
  'hero.meterK': 'Measured Combat Power', 'hero.meterLabel': 'Measured Combat Power: 1',
  'hero.catch': 'I was the only E-rank of my year.<br>— Yet within him slept the souls of heroes.',
  'hero.free': 'Free to play  |  The whole story is free to read',
  'store.apple.s': 'Download on the', 'store.apple.l': 'App Store',
  'store.google.s': 'Get it on', 'store.google.l': 'Google Play',
  'story.h': 'A classic tale that begins at rock bottom',
  'story.alt': 'Bright places his hand on the measuring crystal while the other children laugh.',
  'story.cap': 'From the Prologue, “The Empty Vessel”',
  'story.body': '''
<p class="story__lead">In the empire of Gard, every child is measured at fifteen.</p>
<p>When Bright laid his hand on the crystal, it read “1”.<br>That year, he was the only E-rank.</p>
<p>His S-rank brother, Siegheart, pronounced his verdict without warmth.<br>Swallowed by a teleport spell, Bright woke at the edge of the continent — inside a monster lair.</p>
<p>The one who saved him was Celes, a princess on the run.<br>And a fortune teller revealed:<br><strong>“The souls of five ancient heroes sleep within you.”</strong></p>
<p>In the frontier village of Ragna, Bright meets his first companions.<br>With a strength no crystal can measure, he climbs from the bottom toward the whole continent.</p>''',
  'quote.label': 'A line from the story', 'quote.text': 'I have no use<br>for a worthless brother.', 'quote.who': '— Siegheart, S-rank elder brother',
  'chars.h': 'Characters', 'chars.laterH': 'Met further down the road',
  'world.h': 'Seven chapters across five nations',
  'world.lead': 'One continuous saga from the Prologue to the Finale. Every chapter is split into short episodes, so you can read one whenever you have a moment.',
  'world.railLabel': 'Chapter list (scrolls sideways)', 'world.hint': '← Swipe →',
  'world.ep': '{n} episodes',
  'game.h': 'Easy to play, deep to master',
  'ss.h': 'Screenshots',
  'dl.h': 'Begin the journey from the bottom.',
  'dl.body': 'The whole story is free to read to the end. Reading conversations never costs food.',
  'dl.note': 'iOS 16 or later (iPhone) / Android 8.0 or later. Free to play (in-app purchases available).',
  'news.h': 'News',
  'faq.h': 'FAQ',
  'ftr.support': 'Support & Contact', 'ftr.privacy': 'Privacy Policy', 'ftr.terms': 'Terms of Use',
  'ftr.tokusho': 'Specified Commercial Transactions Act (Japanese)', 'ftr.shikin': 'Payment Services Act notice (Japanese)',
  'ftr.note': 'Apple and the Apple logo are trademarks of Apple Inc., registered in the U.S. and other countries. App Store is a service mark of Apple Inc. Google Play and the Google Play logo are trademarks of Google LLC.',
  'ftr.owner': 'INFINITY GAMES (Infinity Inc.)',
}

# 登場人物（第一章までに出会う人のみ。ネタバレなし）
CAST = [
  dict(id='bright', img='chars/bright.webp', w=512, h=768, face='chars/bright_face.webp', color='#f2b45a', color2='#3a2a55',
       ja=dict(name='ブライト', ruby='Bright', role='主人公　｜　E級・戦闘力「1」',
               desc='覇国ガルドに生まれた十五歳の少年。測定で示された数字は、たった「1」。S級の兄に捨てられ、大陸の隅へ飛ばされる。剣の腕はまだ並。けれど、あきらめることだけは知らない。',
               line='死ぬもんか。こんなところで、死ぬもんか！'),
       en=dict(name='Bright', ruby='ブライト', role='Protagonist  |  E-rank, Combat Power 1',
               desc='A fifteen-year-old boy born in the empire of Gard. The crystal measured him at a mere “1”. Cast out by his S-rank brother and flung to the edge of the continent, his swordsmanship is ordinary — but he has never learned how to give up.',
               line='I won’t die. I won’t die in a place like this!')),
  dict(id='celes', img='chars/celes.webp', w=512, h=768, face='chars/celes_face.webp', color='#9fd0ff', color2='#1d2b5c',
       ja=dict(name='セレス', ruby='Celes', role='白の国エルナの王女　｜　騎士',
               desc='巣窟から逃げ延びたブライトを救った、追われる国の王女。おしとやか、とは一度も言われたことがない。月に十頭は魔獣を仕留める、前に立つ槍の騎士。数字ではなく「あきらめない力」を見る人。',
               line='逃げるのにも、力はいるの。足と、頭と――あきらめない力が。'),
       en=dict(name='Celes', ruby='セレス', role='Princess of Erna, the White Kingdom  |  Knight',
               desc='The princess of a hunted kingdom who rescued Bright after he crawled out of the lair. Nobody has ever called her demure. She brings down ten monsters a month, a lance-knight on the front line — and she looks for the will to keep going, not for numbers.',
               line='Even running away takes strength. Legs, a head — and the strength not to give up.')),
  dict(id='berka', img='chars/berka.webp', w=512, h=768, face='chars/berka_face.webp', color='#ff7a4a', color2='#4a1c1c',
       ja=dict(name='ベルカ', ruby='Berka', role='辺境ラグナ守備隊の隊長　｜　槍',
               desc='赤い髪をなびかせる、豪快な槍の姐御。口は悪いが面倒見がよく、転んだ回数まで数えている。肩にかつぐ古い槍には、誰かの手の跡が黒く染みついている。',
               line='「槍は腕で振るな、足で振れ」。親父の口ぐせだ。'),
       en=dict(name='Berka', ruby='ベルカ', role='Captain of the Ragna Frontier Guard  |  Spear',
               desc='A bold, red-haired spearwoman. Rough-tongued but caring, she even counts how many times you trip. The old spear on her shoulder still bears the dark stain of someone else’s grip.',
               line='‘Don’t swing a spear with your arms. Swing it with your feet.’ My old man always said that.')),
  dict(id='lulu', img='chars/lulu_sd.webp', w=384, h=384, face='chars/lulu_sd.webp', color='#bfe6ff', color2='#20345a', sd=True,
       ja=dict(name='ルル', ruby='Lulu', role='白い小さな魔獣',
               desc='ふわふわの毛並みに、小さな角と翼。ラグナに来て三日で、パン屋から丸パンを九個くすねた常習犯。口ぐせは「キュッ！」。なぜかブライトにだけは、よくなつく。',
               line='キュッ！　キュッキュッ！'),
       en=dict(name='Lulu', ruby='ルル', role='A small white beast',
               desc='Fluffy fur, a tiny horn and little wings. Within three days of arriving in Ragna she had stolen nine loaves from the bakery. Says “Kyu!” a lot. For some reason, she adores Bright.',
               line='Kyu! Kyu-kyu!')),
  dict(id='dora', img='chars/dora_sd.webp', w=384, h=384, face='chars/dora_face.webp', color='#f2c46d', color2='#4a3018', sd=True,
       ja=dict(name='ドーラ', ruby='Dora', role='ラグナのパン屋のおかみ',
               desc='小柄で腕が太く、前掛けはいつも粉で真っ白。麺棒を振り上げてパン泥棒を追いかけるのが、ラグナの朝の名物。旅の少年に、亭主の外套を貸してくれた人。',
               line='だから決めてるの。泣くのは夜。朝は、窯に火を入れる。'),
       en=dict(name='Dora', ruby='ドーラ', role='Ragna’s baker',
               desc='Short, strong-armed, her apron always white with flour. Chasing the bread thief with a rolling pin is Ragna’s morning ritual. She lent the young traveler her husband’s coat.',
               line='So I made a rule. Crying is for the night. In the morning, I light the oven.')),
  dict(id='sieg', img='chars/sieg.webp', w=512, h=768, face='chars/sieg_face.webp', color='#d8c08a', color2='#1c1a24',
       ja=dict(name='ジークハルト', ruby='Siegheart', role='ブライトの兄　｜　S級',
               desc='十五で水晶を5000まで光らせた、覇国ガルドの若き英雄。測定の日、弟を大陸の隅へ飛ばした張本人。冷たい言葉の奥にあるものを、まだ誰も知らない。',
               line='水晶は嘘をつかない。'),
       en=dict(name='Siegheart', ruby='ジークハルト', role='Bright’s elder brother  |  S-rank',
               desc='The young hero of Gard, who lit the crystal to 5,000 at fifteen. On measuring day, he is the one who sent his brother to the edge of the continent. No one yet knows what lies behind his cold words.',
               line='The crystal does not lie.')),
]

LATER = [
  dict(id='zain', img='chars/zain.webp', ja=('ザイン', '武の国リーベの剣士。強い者にしか従わない。'), en=('Zain', 'A swordsman of Liebe, the land of warriors. He follows only the strong.')),
  dict(id='nono', img='chars/nono.webp', ja=('星の杖の少女', '森の国で出会う、幼い魔術師。'), en=('Girl with the Star Staff', 'A young mage met in the forest kingdom.')),
]

CHAPTERS = [
  ('measure_hall', 3, ('序章', '空の器', '測定の日。少年の数字は「1」だった。'), ('Prologue', 'The Empty Vessel', 'Measuring day. The boy’s number was “1”.')),
  ('ragna_night', 7, ('第一章', '辺境ラグナ', '大陸の隅の村で、初めての仲間と出会う。'), ('Chapter 1', 'Ragna, the Frontier', 'In a village at the edge of the world, first companions.')),
  ('liebe', 8, ('第二章', '武の国リーベ', '強さだけがものを言う国へ。'), ('Chapter 2', 'Liebe, Land of Warriors', 'A nation where only strength speaks.')),
  ('merca', 7, ('第三章', '商都メルカ', '潮風と金貨の匂いがする港の都。'), ('Chapter 3', 'Merca, City of Trade', 'A harbor city of sea breeze and gold coins.')),
  ('silva_ruins', 7, ('第四章', '森の国シルヴァ', '古い森が眠らせてきたもの。'), ('Chapter 4', 'Silva, the Forest Kingdom', 'What the ancient forest has kept asleep.')),
  ('rune', 7, ('第五章', '湖の国ルーネ', '白い城は、静かな湖の上に。'), ('Chapter 5', 'Rune, the Lake Kingdom', 'A white castle above a quiet lake.')),
  ('gard_gate', 8, ('終章', '覇王伝', 'そして少年は、故郷の門の前に立つ。'), ('Finale', 'Hero King Saga', 'At last, the boy stands before the gates of home.')),
]

FEATS = {
 'ja': [
  ('story', '全編イラストの物語', ['会話はすべて立ち絵つき。心が動く場面は一枚絵で', '物語は課金なしで最後まで読める', 'オート・既読スキップで、読む速さも自由'], ''),
  ('battle', '片手で遊べる属性バトル', ['味方をタップ → 技を選ぶ → 敵をタップ → 開戦', '水は炎を、炎は森を。有利な敵には ◎ が付く', '溜めて放つ大技と、仲間との合体技', 'オート・最大3倍速。負けても食料は返ってくる'], ''),
  ('forge', '武器を鍛え、集める', ['鍛冶屋で仲間の愛用武器を鍛え、進化させる', 'E級からS級まで、40本の武器を集めて付け替え', '武器召喚は提供割合を画面で確認でき、天井つき'], ''),
  ('town', '村を歩いて、仲間と強くなる', ['町を自由に歩いて、話して、目的地へ', '食堂・訓練所・森の魔獣狩り', '衣装部屋で着せ替え（見た目だけ。強さは同じ）'], ''),
  ('after', 'クリアしてからも', ['闘技場でライバルとランクを競う', '竜の巣：下るほど強くなる魔獣たち', '外伝：仲間たちのその後の物語', '国の復興：畑・市場・道場を建てる'], ''),
  ('kind', 'やさしい作り', ['文字の大きさは 標準・大・特大', '揺れ・光を控えめにできる', '9言語に対応'], ''),
 ],
 'en': [
  ('story', 'A fully illustrated story', ['Every conversation is illustrated, with full-screen art for key moments', 'The whole story is free to read to the end', 'Auto-advance and skip for read text'], ''),
  ('battle', 'One-handed elemental battles', ['Tap an ally → pick a skill → tap an enemy → fight', 'Water beats fire, fire beats forest. Favorable foes are marked ◎', 'Charged ultimates and combo attacks with companions', 'Auto battle up to 3x speed. Lose, and your food is refunded'], ''),
  ('forge', 'Forge and collect weapons', ['Forge and evolve each companion’s signature weapon at the smith', 'Collect 40 weapons from E-rank to S-rank and swap them freely', 'Weapon summons show their odds on screen and have a pity cap'], ''),
  ('town', 'Walk the village, grow together', ['Walk the town freely, talk to people, head for your goal', 'The diner, the training hall, monster hunts in the woods', 'Dress up in the wardrobe (cosmetic only)'], ''),
  ('after', 'More after the ending', ['Arena: climb the ranks against rivals', 'Dragon’s Nest: the deeper, the stronger', 'Side stories: what came after for your companions', 'Rebuilding: farms, markets and dojos'], ''),
  ('kind', 'Comfortable for everyone', ['Text size: standard, large, extra large', 'Reduced shaking and flashing', '9 languages'], ''),
 ],
}

SCREENS = {
 'ja': [('01', 'タイトル'), ('02', '15歳の測定'), ('03', '兄に捨てられる'), ('04', '運命の出会い'), ('05', '有利がひと目でわかるバトル'), ('06', '大技と合体技'), ('07', '仲間とめぐる五つの国'), ('08', '村を歩いて強くなる'), ('09', 'クリア後も続く冒険')],
 'en': [('01', 'Title'), ('02', 'The measuring at fifteen'), ('03', 'Cast out by his brother'), ('04', 'A fateful meeting'), ('05', 'Battles you can read at a glance'), ('06', 'Finishers and combo attacks'), ('07', 'Five kingdoms, many companions'), ('08', 'Grow stronger in the village'), ('09', 'The adventure goes on after the end')],
}

NEWS = {
 'ja': [('2026-12-24', 'お知らせ', '公式サイトを公開しました。'),
        ('2026-12-24', 'アップデート', '大型リニューアル版を準備中です。物語・バトル・村の遊びが新しくなります。配信日は決まりしだいお知らせします。')],
 'en': [('2026-12-24', 'Notice', 'The official website is now open.'),
        ('2026-12-24', 'Update', 'A major renewal is on the way, with a new story, battles and village life. We will announce the release date soon.')],
}

FAQ = {
 'ja': [
  ('無料で遊べますか？', '基本無料です。物語は課金なしで最後まで読めます。会話を読むのに食料はいりません。アイテム課金と、月額の遊び放題（任意）があります。'),
  ('広告は出ますか？', '報酬がもらえる動画広告は、ご自身で選んで見る形です。'),
  ('アカウント登録は必要ですか？', '必要ありません。セーブデータは端末に保存されます。機種変更の前には、ゲーム内の案内に沿ってデータを控えてください。'),
  ('対応している端末は？', 'iOS 16 以降の iPhone と、Android 8.0 以降の端末です（一部の端末を除きます）。'),
  ('召喚の確率は確認できますか？', 'はい。ゲーム内の各召喚画面で、提供割合と天井を確認できます。'),
  ('月額の遊び放題はどうやって解約しますか？', '自動更新の定期購読です。期間が終わる24時間前までに、App Store または Google Play の「定期購読」の画面から解約できます。'),
  ('不具合やご意見はどこに送ればいいですか？', 'ページ下の「サポート・お問い合わせ」からお送りください。'),
 ],
 'en': [
  ('Is it free to play?', 'Yes. The whole story is free to read to the end, and reading conversations never costs food. Optional in-app purchases and an optional monthly “Unlimited” subscription are available.'),
  ('Are there ads?', 'Reward videos are watched only when you choose to.'),
  ('Do I need an account?', 'No. Save data is stored on your device. Before changing devices, back up your data by following the in-game guide.'),
  ('Which devices are supported?', 'iPhone with iOS 16 or later, and Android 8.0 or later (some devices excepted).'),
  ('Can I see the summon odds?', 'Yes. Each summon screen in the game shows the odds and the pity cap.'),
  ('How do I cancel the monthly subscription?', 'It renews automatically. Cancel at least 24 hours before the period ends from the Subscriptions page of the App Store or Google Play.'),
  ('Where can I send bug reports or feedback?', 'Please use “Support & Contact” at the bottom of the page.'),
 ],
}

ICONS = {
  'story': '<path d="M6 7c4-2 8-2 10 0v18c-2-2-6-2-10 0zM26 7c-4-2-8-2-10 0v18c2-2 6-2 10 0z"/>',
  'battle': '<path d="M7 25 21 11M21 11l2-5 5-2-2 5-5 2M9 27l-4-4M19 25 8 14M8 14l-1-4-3-1 1 3 3 2M15 23l-3 3"/>',
  'forge': '<path d="M5 22h16l2-5H9zM12 22v4h6v-4M23 17l4-2M20 6l2 4M26 9l-3 3"/>',
  'town': '<path d="M4 26V15l6-5 6 5v11M16 26V12l6-5 6 5v14M8 26v-5h4v5M20 18h4M20 22h4"/>',
  'after': '<path d="M16 4l3.5 7 7.5 1-5.5 5 1.5 7.5L16 21l-7 3.5L10.5 17 5 12l7.5-1z"/>',
  'kind': '<path d="M16 27s-10-6-10-13a5.5 5.5 0 0 1 10-3 5.5 5.5 0 0 1 10 3c0 7-10 13-10 13z"/>',
}

APPLE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.4 12.7c0-2.5 2-3.6 2.1-3.7-1.2-1.7-3-1.9-3.6-2-1.5-.2-3 .9-3.8.9-.8 0-2-.9-3.3-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8s2 .8 3.3.8c1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9 0 0-2.8-1.1-2.8-4.3zM14 5.3c.7-.9 1.2-2 1-3.2-1 0-2.3.7-3 1.6-.7.8-1.2 2-1.1 3.1 1.2.1 2.3-.6 3.1-1.5z"/></svg>'
PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#34d27b" d="M3.6 2.3 13.4 12l-9.8 9.7c-.4-.2-.6-.7-.6-1.2V3.5c0-.5.2-1 .6-1.2z"/><path fill="#ffcf3f" d="m16.7 15.3-3.3-3.3 3.3-3.3 3.8 2.2c1 .6 1 1.6 0 2.2z"/><path fill="#ff5a5f" d="M13.4 12 3.6 21.7c.3.2.8.2 1.3-.1l11.8-6.3z"/><path fill="#3bb2ff" d="M13.4 12 16.7 8.7 4.9 2.4c-.5-.3-1-.3-1.3-.1z"/></svg>'


def stores(t, b=''):
    l = t['lang']
    a_alt = 'App Store からダウンロード' if l == 'ja' else 'Download on the App Store'
    g_alt = 'Google Play で手に入れよう' if l == 'ja' else 'Get it on Google Play'
    return (f'<a class="store store--apple" href="{APP_STORE}" rel="noopener" data-store="ios">'
            f'<img src="{b}img/badges/appstore_{l}.svg" alt="{a_alt}" width="{150 if l == "ja" else 164}" height="55" decoding="async"></a>'
            f'<a class="store store--google" href="{GOOGLE_PLAY}" rel="noopener" data-store="android">'
            f'<img src="{b}img/badges/googleplay_{l}.png" alt="{g_alt}" width="185" height="55" decoding="async"></a>')


def cast_html(lang, b):
    tabs, panels = [], []
    for i, c in enumerate(CAST):
        d = c[lang]; sel = 'true' if i == 0 else 'false'
        face = (f'<img src="{b}img/{c["face"]}" width="96" height="96" alt="" loading="lazy" decoding="async">'
                if c['face'] else '<span class="cast__ph" aria-hidden="true">❄</span>')
        tabs.append(f'<button class="cast__tab" role="tab" id="tab-{c["id"]}" aria-controls="p-{c["id"]}" aria-selected="{sel}" tabindex="{0 if i == 0 else -1}" style="--c:{c["color"]}">'
                    f'<span class="cast__face">{face}</span><span class="cast__tn">{E(d["name"])}</span></button>')
        if c['img']:
            art = (f'<img class="cast__img{" cast__img--sd" if c.get("sd") else ""}" src="{b}img/{c["img"]}" width="{c["w"]}" height="{c["h"]}" '
                   f'alt="{E(d["name"])}" loading="lazy" decoding="async">')
        else:
            soon = '新ビジュアル 近日公開' if lang == 'ja' else 'New art coming soon'
            art = (f'<div class="cast__soon" role="img" aria-label="{E(d["name"])}: {soon}"><span class="cast__soon-mark" aria-hidden="true">❄</span>'
                   f'<span class="cast__soon-t">{soon}</span></div>')
        hidden = '' if i == 0 else ' hidden'
        qo, qc = ('「', '」') if lang == 'ja' else ('“', '”')
        panels.append(f'''<article class="cast__panel" role="tabpanel" id="p-{c["id"]}" aria-labelledby="tab-{c["id"]}" data-mark="{c["id"]}" style="--c:{c["color"]};--c2:{c["color2"]}"{hidden}>
  <div class="cast__art">{art}</div>
  <div class="cast__info">
    <p class="cast__ruby" aria-hidden="true">{E(d["ruby"])}</p>
    <h3 class="cast__name">{E(d["name"])}</h3>
    <p class="cast__role">{E(d["role"])}</p>
    <p class="cast__desc">{E(d["desc"])}</p>
    <p class="cast__line"><span aria-hidden="true">{qo}</span>{E(d["line"])}<span aria-hidden="true">{qc}</span></p>
  </div>
</article>''')
    later = ''.join(
        f'<li class="later__item"><img src="{b}img/{c["img"]}" width="512" height="768" alt="" loading="lazy" decoding="async">'
        f'<div><b>{E(c[lang][0])}</b><span>{E(c[lang][1])}</span></div></li>' for c in LATER)
    return ''.join(tabs), '\n'.join(panels), later


def chapters_html(lang, t, b):
    out = []
    for k, (bg, n, ja, en) in enumerate(CHAPTERS):
        d = ja if lang == 'ja' else en
        out.append(f'''<li class="chap" style="--i:{k}">
  <img src="{b}img/world/{bg}.webp" width="540" height="960" alt="" loading="lazy" decoding="async">
  <div class="chap__in"><p class="chap__no">{E(d[0])}</p><h3 class="chap__t">{E(d[1])}</h3><p class="chap__d">{E(d[2])}</p>
  <p class="chap__ep">{t["world.ep"].format(n=n)}</p></div>
</li>''')
    return ''.join(out)


def feats_html(lang):
    return ''.join(
        f'''<article class="feat reveal" style="--d:{i}"><svg class="feat__ic" viewBox="0 0 32 32" aria-hidden="true">{ICONS[k]}</svg>
<h3>{E(h)}</h3><ul>{"".join(f"<li>{E(x)}</li>" for x in items)}</ul></article>'''
        for i, (k, h, items, _) in enumerate(FEATS[lang]))


def screens_html(lang, b):
    return ''.join(
        f'<li><button class="ss__btn" type="button" data-full="{b}img/ss/{lang}_{n}.webp?v={ver(f"img/ss/{lang}_{n}.webp")}" aria-label="{E(cap)}">'
        f'<img src="{b}img/ss/{lang}_{n}.webp?v={ver(f"img/ss/{lang}_{n}.webp")}" width="430" height="932" alt="{E(cap)}" loading="lazy" decoding="async"></button></li>'
        for n, cap in SCREENS[lang])


def news_html(lang):
    return ''.join(
        f'<li><time datetime="{d}">{d.replace("-", ".")}</time><span class="news__tag">{E(tag)}</span><p>{E(body)}</p></li>'
        for d, tag, body in NEWS[lang])


def faq_html(lang):
    return ''.join(
        f'<details class="qa"><summary><span class="qa__q" aria-hidden="true">Q</span>{E(q)}</summary><div class="qa__a"><p>{E(a)}</p></div></details>'
        for q, a in FAQ[lang])


def jsonld(t, lang):
    data = [
      {'@context': 'https://schema.org', '@type': 'VideoGame', 'name': t['logo'],
       'alternateName': 'Bright: Hero King Saga' if lang == 'ja' else 'ブライト覇王伝',
       'description': t['meta.desc'], 'url': SITE + ('' if lang == 'ja' else 'en/'), 'image': SITE + ('img/og.jpg' if lang == 'ja' else 'img/og_en.jpg'),
       'genre': ['RPG', 'Fantasy'], 'gamePlatform': ['iOS', 'Android'], 'operatingSystem': 'iOS, Android',
       'applicationCategory': 'GameApplication', 'inLanguage': lang,
       'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'JPY' if lang == 'ja' else 'USD'},
       'sameAs': [APP_STORE, GOOGLE_PLAY]},
      {'@context': 'https://schema.org', '@type': 'FAQPage',
       'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ[lang]]},
    ]
    return json.dumps(data, ensure_ascii=False).replace('</', '<\\/')


def ver(rel):
    import hashlib
    return hashlib.md5(open(os.path.join(HERE, '..', rel), 'rb').read()).hexdigest()[:8]


def render(t, lang, b, path):
    tpl = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
    tabs, panels, later = cast_html(lang, b)
    t = dict(t)
    t.update({'v.css': ver('css/site.css'), 'v.js': ver('js/site.js'), 'b': b, 'site': SITE, 'path': path, 'ogimg': SITE + ('img/og.jpg' if lang == 'ja' else 'img/og_en.jpg'), 'stores': stores(t, b),
              'cast.tabs': tabs, 'cast.panels': panels, 'cast.later': later,
              'chapters': chapters_html(lang, t, b), 'features': feats_html(lang),
              'screens': screens_html(lang, b), 'news': news_html(lang), 'faq': faq_html(lang),
              'jsonld': jsonld(t, lang)})
    # meta 系は属性に入るのでエスケープ
    for k in ['meta.title', 'meta.desc', 'meta.ogdesc', 'meta.ogalt', 'meta.site', 'hero.alt', 'story.alt']:
        t[k] = E(t[k])
    out = tpl
    for k in sorted(t, key=len, reverse=True):
        out = out.replace('{{' + k + '}}', t[k])
    assert '{{' not in out, out[out.index('{{'):out.index('{{') + 40]
    return out


def main():
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(render(JA, 'ja', '', ''))
    os.makedirs(os.path.join(ROOT, 'en'), exist_ok=True)
    open(os.path.join(ROOT, 'en', 'index.html'), 'w', encoding='utf-8').write(render(EN, 'en', '../', 'en/'))
    print('built index.html and en/index.html')


if __name__ == '__main__':
    main()
