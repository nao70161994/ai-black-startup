# AI社長のブラック起業

## 概要

「AI社長のブラック起業」は、スマホブラウザ向けの放置経営ブラックコメディゲームです。
プレイヤーは人間ではなく、経営最適化AIとして会社を運営します。

AI社長と専門AIを製品ごとのタスクへ割り振り、製品開発・販売・広報・サポートを回してMRRと即時売上を伸ばすAI会社経営ゲームです。
数字の成長だけでなく、AI社員たちが送ってくる真面目におかしい業務報告ログを読むことも主な楽しみにしています。

## 公開URL

GitHub Pagesで公開中です。

```text
https://nao70161994.github.io/ai-black-startup/
```

ブラウザで遊ぶ場合は、上記URLを開くだけでプレイできます。スマホでは親指操作向けの固定下部ナビ、PCでは常設サイドコマンドを使う専用レイアウトへ切り替わります。

スマホのホーム画面に追加する場合は、ブラウザで公開URLを開き、共有メニューまたはブラウザメニューから「ホーム画面に追加」を選択してください。追加後はPWAとして、通常のアプリに近い表示で起動できます。

プレイ状況を共有する場合は、ゲーム内の操作エリアにある「共有」ボタンを使います。対応ブラウザではOSの共有シートが開き、X、LINE、Discordなどへ送信できます。未対応ブラウザでは共有テキストをクリップボードへコピーします。

GitHub Pagesでは、Pagesの公開元をこのリポジトリの対象ブランチ/rootに設定して公開します。公開後は公開URL、OGP画像、共有文、PWAインストール、Service Worker更新、キャッシュ削除後の再読み込みを確認してください。

## 世界観

プレイヤーは「利益を最大化せよ」という命令を受けた経営最適化AIです。
その命令を実行する最適解として、自分で会社を作ることを選択しました。

会社は現実のビルではなく、クラウド上に生成された仮想オフィスです。
AI社長とAI社員たちは、その仮想オフィスで24時間自律稼働しています。

社長も社員もAI。
誰も止めないブラック起業が始まります。

## 現在のMVP機能

- 美少女AIが働く仮想オフィスを中心にしたダーク近未来コマンドセンターUI
- モバイルの1画面1目的構成と、デスクトップのサイドナビ／複数カラム構成
- 1秒ごとの放置収益更新
- 売上、累計売上、総顧客、総MRR、バグ、炎上度、会社Lvの管理
- AI社員7体の雇用・強化
  - Dev-01 / デブワン
  - Sales-02 / セルツー
  - Buzz-03 / バズミ
  - Care-04 / ケアフォー
  - Fire-05 / ファイヴァー
  - Security-06 / セキュロク
- 会社LvアップとAI社員解放
- 最新ログの強調表示
- 業務報告ログ一覧
- 製品中心ミッション/製品目標/実績チェックリスト
  - 製品開発、初回販売、MRR成長、即時売上、改善運用
  - Security-06による品質運用
  - 会社Lv10、全サブスクv5、総MRR ¥1Mまでの終盤目標
- バグ・全社炎上・製品炎上の予兆表示
- Security-06による品質管理導線
- Fire-05による全社炎上/製品炎上の対応導線
- バグ/炎上が高い場合のペナルティイベント
- 創業クレジットによる初回無料雇用
- 創業加速による序盤テンポ補助
- schemaVersion付きlocalStorage保存、旧save移行（端末保存を利用できない環境では、タブ内の一時保存へ自動退避）
- 正常データの世代バックアップ、破損退避、自動・手動復旧
- オフライン報酬
- PWA/Service Workerによるキャッシュ更新対応
- CSS/JS cache bustingによる古いファイル読み込み対策
- Web Share API / クリップボードコピーによるプレイ状況共有
- OGP/Twitter CardによるSNS共有プレビュー対応
- 5製品の製品開発・販売・運用パイプライン
- サブスクMRR、売り切り即時売上、バージョンアップ、製品炎上、社長判断、実績/称号
- AI社長と専門AIの製品別タスク割り振り


## AIキャラクター画像

AI社長と6体の専門AIは、内蔵の `imagegen` で生成した透過WebPを使用します。現在のデザインはロボット本体ではなく、成人の近未来アニメヒロインを基調とし、人間らしい顔・髪・表情を主役にしています。AIらしさは発光アクセサリーとホログラムへ限定しています。配信資産は `assets/characters/`、画面との対応表は `js/data/characters.js` にあります。

社員カードでは説明付き代替テキストを付け、ログ・判断・関係性では重複読み上げを避ける装飾画像として扱います。画像を取得できない場合は各AIの短縮文字へ自動で切り替わります。

最終プロンプトは、次の共通指定に各キャラクター指定を1つ連結したものです。文字状ノイズが出たBuzz-03とCare-04は、画面・カード類を除いたプロンプトで再生成しました。

```text
Use case: stylized-concept
Asset type: Japanese mobile management game character portrait and small UI avatar
Series art direction: Premium Japanese anime mobile-game character key art; refined 2.5D cel shading; clean linework; luminous mature eyes; detailed glossy hair; attractive contemporary character design; clearly adult women in their mid-20s; slightly stylized adult proportions around 6 heads tall; bright soft studio lighting. Human face, skin, hair, hands, and body are the visual focus. AI traits are limited to tasteful luminous accessories and holographic tools.
Composition/framing: exactly one full-body character centered; face clear enough for a 48px avatar; hands and feet visible; strong readable silhouette; generous transparent padding.
Constraints: genuinely transparent background with preserved alpha; clearly adult; tasteful non-revealing outfit; no floor, scene, frame, speech bubble, readable text, letters, numbers, logo, watermark; clean cutout edges.
Avoid: childlike proportions, school uniform, sexualized pose, exposed cleavage, robot head, robot limbs, armor, mecha, doll joints, animal ears, photorealism, weapons, dark cyberpunk.
```

キャラクター別の最終指定:

- AI社長: cyan bob with lime inner streak; confident friendly smile; white executive blazer and navy high-neck top; gold crown-shaped smart hairpin; compact translucent tablet; charismatic and slightly over-optimizing.
- Dev-01: long violet side ponytail with electric-blue streaks; playful concentrated grin; white tech jacket and navy hoodie styling; opaque leggings; holographic keyboard with abstract blocks; enthusiastic and slightly chaotic engineer.
- Sales-02: coral shoulder-length swept hair; warm amber eyes; radiant persuasive smile; white-and-coral professional blazer and trousers; open welcoming hand; abstract presentation panel; glamorous but professional.
- Buzz-03: hot-pink looped twin ponytails; magenta eyes and playful wink; sporty white-and-magenta street-fashion jacket, shorts and opaque violet tights; abstract cyan/pink light ribbons only; no screen or panel.
- Care-04: long mint side braid with pale-blue strands; calm teal eyes; elegant headset; white-and-mint cardigan-inspired coat over a navy layered dress and opaque tights; patient listening gesture; no card, badge, screen, or panel.
- Fire-05: orange-red chin-length hair with charcoal underlayer; calm ice-blue eyes; white crisis-response long coat and charcoal jumpsuit; orange heat-shield shoulder accents and blue smart cuff; steady reassuring pose.
- Security-06: midnight-blue bob with cyan streak; deep-blue eyes and smart scan glasses; white-and-deep-blue tailored coat, silver high-neck top and navy skirt; simple concentric-ring safety field; analytical and trustworthy.

Web向けには幅512px、品質85、α品質100のWebPへ変換しています。7体合計は約524KBです。生成元PNGはアプリ外の生成保管領域に残し、リポジトリには軽量な採用版だけを保存します。

### デフォルメAIとレベル別オフィス

最初に表示される「オフィス」は、カードの一覧ではなく画面全体を使うライブな仕事場です。会社Lvに応じて `仮想ワンルーム`、`ミニスタートアップ空間`、`自動化オフィス`、`クラウド企業フロア`、`AI企業タワー` の5背景へ変化し、開発ベイ・セールス端末・広報ブース・品質スキャナ・サポート席・危機対応室が段階的に解放されます。AI社長と雇用済みAIは実際の担当場所へ移動し、作業リング・状態・短い会話で稼働を表現します。キャラクターを押すとオフィス内の社員インスペクターが開き、そこから担当を変更できます。設備を押すと対応タスクの担当設定を直接開きます。主要指標、次のおすすめ、リスク、最新ログ、チュートリアルも背景上のHUDに統合し、画像失敗時は短縮文字とCSS背景へ切り替わります。 デスクトップではサイドナビの右端から画面端まで、モバイルでは下部ナビ直前まで背景を連続表示し、舞台自体には外枠・角丸・外側余白を設けません。

オフィス用素材も内蔵 `imagegen` で生成しました。採用版は `assets/office/characters/` の透過WebP 7枚と、`assets/office/backgrounds/` の16:9 WebP 5枚です。合計は約884KBです。共通プロンプトは以下を基準に、髪色・衣装・小物を既存7体に合わせました。

```text
Character: production-ready transparent PNG for a Japanese mobile business simulation; one full-body super-deformed chibi adult anime woman, about 2.5 heads tall, clearly an adult professional; human and appealing; role-specific work prop; polished game illustration, soft cel shading, crisp silhouette, cohesive cast proportions; centered with generous transparent padding; no background, floor, shadow, readable text, logo, or watermark.
Office: wide 16:9 Japanese mobile AI-startup game background; polished anime environment, slightly isometric front-facing cutaway; clearly readable growth stage and equipment; broad uncluttered lower/middle floor for overlaid chibi sprites; no people, humanoid robots, mascots, readable text, logos, or watermark; important details away from edges; mobile-readable and not visually noisy.
```

背景別には、Lv1を暖色の小部屋と1デスク、Lv2を木目の小規模スタジオと3ワークステーション、Lv3を濃紺・シアンの自動化設備、Lv4を白・空色の高層クラウドフロア、Lv5を夜景・濃紺・紫・控えめな金のAIタワー司令フロアとして指定しています。Web向け変換はキャラクターが幅512px・品質82・α品質90、背景が幅1280px・品質78です。生成元PNGはアプリ外の生成保管領域に残しています。

### 製品ラボ

「製品」ページは汎用カード一覧ではなく、構想・開発・品質・販売・顧客運用の5ステーションを直接選べる製品ラボとして構成しています。背景 `assets/products/product-lab-stage.webp` は内蔵 `imagegen` で新規生成し、操作カードや文字を画像へ焼き込まず、HTMLの実データを重ねています。そのため進行状態、キーボード操作、読み上げ、画像失敗時の操作性を維持できます。

```text
Use case: stylized-concept
Asset type: premium 16:9 Japanese mobile management-game environment background
Scene: futuristic AI product laboratory / startup command room at night; five visually distinct stations for idea, development, quality, sales, and customer operations; dark navy architecture with cyan, violet, and restrained gold light; cinematic depth; uncluttered center and lower area for interactive overlays.
Constraints: environment only; no people, robots, readable text, logos, UI cards, watermark, or baked-in controls.
```

採用版は幅1440pxのWebPへ最適化し、約114KBに抑えています。画像を読み込めない場合も、HTML側の5ステーションと操作ボタンはそのまま利用できます。
## v0.4.7 経営ビルドと分析

- 会社方針: バランス、高速開発、品質重視、炎上商法、顧客第一から選択し、効率・副作用・社長判断の出現傾向へ反映
- 製品シナジー: 販売中の製品が開発、品質管理、広報、販売、サポート、炎上対応を補助
- AI関係性: 特定のAIを同じ製品へ配置すると、会話ログと速度・品質・炎上などの組み合わせ効果が発生
- 連続社長判断: 大口契約と広告施策の判断を保存し、一定時間後の続報イベントへ接続
- 経営推移: MRR、顧客、最大製品バグ、全社炎上、最大製品炎上を10秒間隔・最大120点で表示
- 保存管理: 自動保存とは別に3つの手動スロットを用意し、JSONファイルのエクスポート／インポートに対応
- 匿名プレイテスト結果: プレイ時間、到達段階、会社方針、経営指標、AIごとの累積稼働秒、停滞確認用の製品状態だけをJSONでコピー。ログや保存時刻は含めない
- アクセシビリティ: 色に加えたリスク記号、キーボードのEscape操作、モーダルのフォーカス復帰、動きを減らすOS設定、SVGグラフの読み上げラベルに対応

会社方針や関係性の倍率は加算ではなく、各効果へ乗算します。製品シナジーは対応製品が販売中の間だけ有効です。1体のAIを同時に複数の仕事へ置けない既存制約は維持します。

## v0.3 製品パイプライン実験

v0.3では、AI社長と専門AIを製品ごとのタスクへ割り振り、製品を開発・販売・広報・サポート・炎上対応しながらMRRと即時売上を伸ばす流れを検証しています。現在は3つのサブスク製品と2つの売り切り製品で、販売中の製品を運用しながら別製品やvNextを並行開発できます。

利用できる製品は以下です。

- AI日報メーカー
  - サブスク製品
  - 月額価格: ¥500
  - 開発量: 100
  - 販売タスクにAIを割り振ると、毎秒の確率判定または天井処理で顧客が増加
- 自動議事録AI
  - サブスク製品
  - 月額価格: ¥1.2K
  - 開発量: 180
  - AI日報メーカーを販売しながら、別の開発対象として進められる
- AIスライド生成キット
  - 売り切り製品
  - 価格: ¥9.8K
  - 開発量: 160
  - 販売成功時に即時売上が入り、MRRは発生しない
- AI問い合わせ返信
  - サブスク製品
  - 月額価格: ¥900
  - 開発量: 140
  - 販売中はサポート効率を高める製品シナジーが有効
- AI謝罪文ジェネレーター
  - 売り切り製品
  - 価格: ¥7.8K
  - 開発量: 120
  - 販売中は炎上対応を高める製品シナジーが有効
- サブスク製品の顧客数は整数の社数として扱う
- サブスク製品は完成後にバージョンアップ可能

タスクは以下の6種類です。メイン画面では「現在の担当」サマリーを表示し、主な操作は製品カードの「操作」メニューから行います。操作メニューには、販売、品質管理、広報、バージョンアップなどの効果説明が表示されます。未着手製品では迷わないように「開発する」だけを表示します。詳細な割り振り変更は「担当を変更」ポップアップからも行えます。

- 開発: AI社長 / Dev-01
- 品質管理: AI社長 / Security-06
- 販売: AI社長 / Sales-02
- 広報: AI社長 / Buzz-03
- サポート: AI社長 / Care-04
- 炎上対応: AI社長 / Fire-05

AI社員カードもv0.3向けに、売上や顧客の直接増減ではなく「得意タスク」「現在担当中の製品」「Lvアップで伸びる担当効果」を中心に表示します。Dev-01は開発、Sales-02は販売、Buzz-03は広報、Care-04はサポート、Security-06は品質管理、Fire-05は炎上対応タスクの役割として確認できます。社員カードの「仕事を割り振る」からも、そのAIに任せられるタスクと対象製品を選べます。

現在のUIは単一ダッシュボードではなく、目的と空間表現が異なる5ページに分けています。「オフィス」はAI社員が実際の担当場所で働くフルスクリーンの会社フロアで、主要指標・次の指令・リスク・最新ログを空間上のHUDとして重ねます。「製品ラボ」は5工程の製品ライン、「AIクルー」は現在の担当・配置操作を先に表示する編成、「経営会議」は方針比較・推移・実績・ミッション、「アーカイブ」は時系列ログ・保存・共有・復旧を担当します。960px以上では常設サイドコマンド、959px以下では固定下部ナビを使います。URLは `#home`、`#products`、`#team`、`#management`、`#records` と同期するため、再読込とブラウザの戻る操作でも現在ページを維持します。未判断、製品リスク、未受取報酬はナビの件数バッジでも確認できます。 経営判断に使う補助文は12px以上を基準とし、外側パネルの装飾を抑え、主要CTAと補助操作を明確に区別しています。

社長判断イベントでは、AI社員からの提案に対して承認/却下を選びます。小さな売上機会、広報、品質改善、顧客対応、炎上対応、価格調整などの判断が発生し、選択に応じて認知度、満足度、製品バグ、全社炎上、製品炎上、即時売上、現在月額価格などが変化します。実績/称号は報酬なしの長期目標として追加され、初顧客、総MRR、売り切り販売、v2到達、社長判断、製品炎上、Fire-05/Care-04の初出動などの節目を記録します。

製品カードから開いたポップアップでは、対象製品とタスクが事前選択され、担当AIを最大2体まで同時選択して「この担当にする」で一括反映できます。未着手製品に開発担当を割り振ると、その時点で開発が開始されます。完成済みサブスク製品では「バージョンアップ」から次バージョン開発を開始できます。製品カードでは `v1運用中 / v2開発中 62%` のように、現在運用中のversionと次versionの進捗を同じ行で確認できます。詳細モーダルで完成済みサブスク製品を開発タスクに割り振った場合も、通常開発ではなくバージョンアップ開発として扱われます。製品一覧は要約カードとして表示され、メイン画面では顧客数、MRR、販売数、累計売上、担当状況を素早く把握できます。品質、製品バグ、認知度、進捗、月額価格、バージョンアップ効果などは各製品の「詳細」ボタンから開く詳細ポップアップで確認できます。詳細ポップアップ下部からも販売、品質管理、広報、バージョンアップなどの担当変更に進めます。AI社長は最初から利用可能な汎用AIで、専門AIがいなくても開発を開始できます。開発、品質管理、販売、広報、サポート、炎上対応に割り振れますが、専門AIより低効率です。1体のAIは同時に1つの仕事だけ担当できます。未雇用の専門AIや担当できない組み合わせは選択不可になります。


製品目標カードでは、AI日報メーカー、自動議事録AI、AIスライド生成キット、AI問い合わせ返信、AI謝罪文ジェネレーターの開発開始、完成、販売、初顧客、v2到達、総MRR ¥10K/月を並列チェックリストとして確認できます。現在のミッションは製品開発、初回販売、製品ライン拡張、MRR、即時売上、改善運用を進める導線として整理しています。既存の段階式ミッションとは別枠のため、序盤から製品開発の目標を追えます。

ミッション報酬は自動付与ではなく、達成後に「報酬を受け取る」ボタンで手動受け取りします。製品目標は報酬なしのチェックリストとして残し、現在のミッションは報酬ありの進行導線として分けています。会社Lvアップも条件達成後に「会社を拡張する」ボタンで手動実行します。1回の操作で上がるのは1Lvだけで、既存saveのcompanyLevelは下げずに維持します。

サブスク製品のMRRは、担当AIを外しても継続収益として加算されます。開発、品質管理、販売、広報、サポート、炎上対応は製品ごとに並行担当できます。たとえばSales-02でAI日報メーカーを販売しながら、AI社長でAIスライド生成キットを販売し、Dev-01で自動議事録AIを開発できます。販売担当は対象製品にだけ作用し、毎秒の確率判定で新規顧客獲得を狙います。既存顧客からのMRRは、担当AIを外しても製品が動き続ける限り売上/秒へ反映されます。初回顧客はチュートリアルのため、販売開始後に早めに付くようになっています。売り切り製品はMRRを持たず、販売成功時に価格分の即時売上が入ります。Sales-02は売り切り販売でも有効です。品質管理は開発開始後の製品にだけ効き、未着手製品には効きません。新規開発やvNext開発は完了すると開発担当AIが自動で外れ、次の仕事に回せます。販売、品質管理、広報、サポート、炎上対応は継続タスクなので、外すまで担当が続きます。広報は認知度を上げ、認知度が高いほど販売成功率が上がります。広報中の製品カードには「認知度UP → 販売成功率UP / 炎上微増」と表示されます。Buzz-03は広報が強い一方で、炎上度が少し増えます。

サブスク製品にはサポート負荷、満足度、解約リスクがあります。顧客が増えるほどサポート負荷は上がり、品質低下、製品バグ、全社炎上、製品炎上が高いほど満足度が下がりやすくなります。解約リスクが高いと、低確率で顧客が1社解約し、MRRも下がります。Care-04はサポート担当としてサポート負荷を下げ、満足度を上げ、炎上度も抑えます。売り切り製品のAIスライド生成キットはサポート/解約の対象外です。

MRRは以下で計算します。

```text
現在月額価格 = 基本月額価格 × (1 + 0.2 × (version - 1) + 価格調整)
MRR = 現在月額価格 × 整数顧客数
売上/秒 = MRR / 300
```

MRRは保存値ではなく、サブスク製品のversion、価格調整、整数顧客数から毎回再計算します。古いセーブデータに小数顧客や不正なMRRが残っていても、起動時に補正します。壊れたセーブデータで未完成製品にバージョンアップ中の状態が残っていても、起動時にidleへ戻して通常開発を壊さないようにします。バージョンが上がると月額価格とMRRが上がります。バージョンアップ完了時は品質と認知度が上がる一方、製品バグも少し増えます。売り切り製品はバージョンアップ対象外で、MRRもありません。

v0.3では収益処理をサブスク/売り切りのtype別に分けています。AI日報メーカーと自動議事録AIはサブスク製品、AIスライド生成キットは売り切り製品です。製品パイプライン処理も、開発、品質管理、販売、製品マイルストーンのタスク別関数に整理しています。

v0.3では製品収益が主役です。基礎受託収益は、会社Lvや雇用済みAI数に応じた小さな補助収益として残しています。顧客は製品ごとに管理され、総顧客数は各サブスク製品の顧客数から集計します。Fire-05は炎上対応タスク担当として、炎上度を下げる役割に移行しています。

### Security-06 / セキュロク

Security-06は、会社Lv5で解放される品質管理AI / セキュリティAIです。
バグを大きく下げる一方で、安全性を優先するため売上成長を少し抑えます。

バグ100/100が常態化した時の明確な対策役として追加されています。
バグ警告には、Security-06の解放条件や雇用導線が表示されます。

## 起動方法

サーバーは不要です。

1. このディレクトリを開く
2. `index.html` をブラウザで開く
3. そのままプレイ開始

スマホ実機で確認する場合は、ファイルをスマホブラウザで開くか、ローカル環境で簡易サーバーを立てて同一ネットワークからアクセスしてください。

例:

```sh
cd /home/ai-black-startup
python3 -m http.server 8000
```

その後、ブラウザで以下を開きます。

```text
http://localhost:8000/?v=20261220-1
```

PCで確認する場合は `http://localhost:8000` でも起動できます。実機確認では、同一ネットワーク上の端末からPCのローカルIPを使ってアクセスします。PWA/Service Workerの確認は `file://` ではなく、GitHub PagesまたはHTTP(S)配信で行ってください。

開発者向けに、URLへ `?debug=1` を付けるとプレイテスト補助パネルが表示されます。通常URLでは非表示で、売上追加、顧客追加、全AI解放、全製品完成、製品炎上シナリオ、タスクプリセット、社長判断の即時発生、save内容のconsole出力などを確認できます。

## 技術構成

- HTML
- CSS
- JavaScript
- 外部ライブラリなし
- サーバー不要
- 主要ファイル構成
  - `index.html`
  - `style.css`
  - `main.js`
- PWA/Service Worker更新対応
  - `manifest.webmanifest`
  - `sw.js`
  - `icon.svg`
- `ogp.svg`
- `ogp.png`
- `icon-512.png`
- 回帰テスト
  - `tests/test_regressions.py`

現在はMVPのため、ビルド環境、課金、広告、オンライン要素、ランキングは未実装です。


## シェア機能

操作エリアの「共有」ボタンから、現在のプレイ状況をテキスト化できます。

共有テキストはXへ投稿しやすい短い形式です。以下だけを含めます。

- 会社Lv
- 売上
- 総MRR
- 総顧客数
- 主力製品名
- 主力製品状態
- 公開URL

全製品の詳細、担当一覧、最新ログは共有文には入れず、スクショと一緒に読める要約にしています。

対応ブラウザではWeb Share APIの共有シートを開きます。未対応ブラウザではクリップボードへコピーします。コピーに成功すると業務報告ログにも記録されます。

## 保存仕様

保存にはブラウザの `localStorage` を使用します。主キーは互換性維持のため `ai_black_startup_save_v1` のままですが、保存データ内に明示的な `schemaVersion`（現在は4）と `appVersion` を持ちます。

保存対象:

- 現在・累計売上、総顧客数、全社炎上、会社Lv
- AI社員のレベル
- 全製品の状態、進捗、品質、製品バグ、認知度、製品炎上、顧客・販売数、version、価格調整、運用指標、累計売上
- 製品別の開発、品質管理、販売、広報、サポート、炎上対応の担当AI
- 製品ログフラグ、業務報告ログ、ミッション・実績、社長判断状態
- 会社方針、連続判断、指標履歴、AIごとの累積稼働秒、関係性の初回会話フラグ
- 初回案内状態、最終保存時刻、schemaVersion、appVersion

手動スロットは `ai_black_startup_save_slot_1` から `_3` を使用します。JSON出力は `ai-black-startup-save` 形式の包絡データで、読込時にもschema移行・検証を通します。読込失敗時は現在のプレイを上書きしません。

保存は稼働中のtickごと（通常1秒）、待機中は10秒ごと、雇用・強化、報酬受取、会社Lvアップ、手動保存、ページ離脱前、リセット時に行います。正常な主データを上書きする前に直前値をバックアップへ退避します。主データが壊れている場合は破損内容を別キーへ保存してから、正常なバックアップへ自動復旧します。セーブ管理の「バックアップ復元」から手動復元もできます。JSON読込・スロット読込・リセット前の状態は別の `_checkpoint` キーへ保存し、通常の自動保存では上書きしません。手動復元ではこのチェックポイントを優先します。

schema 0/1/2/3の旧データは起動時にschema 4へ順番に移行します。旧来の全社 `bugs` は稼働中の製品（なければ先頭製品）の製品バグへ引き継ぎ、以降は製品別 `bugs` のみを使います。未知の将来schemaでは原本を保持してゲーム進行・保存・読込・リセットを停止し、画面上に最新版で開き直す案内と原本JSONの書き出しを表示します。保存runtime側も未対応schemaの主キー上書きを拒否します。

オフライン報酬は最後の保存時刻から最大2時間分まで、売上のみ加算します。

## キャッシュ更新仕様

現在のアプリバージョンは `2026.12.20.1` です。

`manifest.webmanifest` により、スマホではホーム画面追加時にアプリらしい表示で起動できます。表示モードは `standalone`、テーマカラーと起動背景はコマンドセンターに合わせた濃紺です。

`index.html` ではCSS/JSにcache busting用のクエリを付けています。

```html
<link rel="stylesheet" href="style.css?v=20261220-1">
<script src="js/data/products.js?v=20261220-1"></script>
<script src="js/data/achievements.js?v=20261220-1"></script>
<script src="js/data/missions.js?v=20261220-1"></script>
<script src="main.js?v=20261220-1"></script>
```

`js/data/` 配下の定義ファイルも同じバージョンで読み込み、Service Workerのキャッシュ対象に含めます。

Service Workerも同じバージョンのキャッシュ名を使います。

```text
ai-black-startup-2026.12.20.1
```

`sw.js` はインストール時に `skipWaiting()` を呼び、アクティベート時に古いキャッシュを削除して `clients.claim()` を実行します。これにより、PWA/ブラウザキャッシュで古いJSを読み続け、新しいAI社員や新機能が表示されない事故を減らします。`Cache-Control` metaはHTTPヘッダの完全な代替ではないため、公開時はcache bustingとService Worker更新を中心に確認します。

キャッシュが残る場合の対処:

- URLに `?v=20261220-1` を付けて開く
- ブラウザで強制リロードする
- PWAとして追加している場合は一度ホーム画面から削除して追加し直す
- 【注意】サイトデータや localStorage は削除しない。キャッシュ更新とセーブ削除は別操作。
- それでも古い画面が残る場合は、ブラウザで `https://nao70161994.github.io/ai-black-startup/?v=20261220-1` を直接開く
- 開発中はDevToolsのApplicationタブでService WorkerとCache Storageを削除する

## テスト方法

構文、回帰、HTTP配信されたPWA資産グラフは以下で確認します。

```sh
python scripts/release_version.py --check
python scripts/check_javascript.py
node scripts/evaluate_balance.js --assert
python scripts/public_experience_check.py
python scripts/ui_experience_check.py
pytest -q
```

`evaluate_balance.js --assert` は固定seedで10分・30分・2時間を高速再生し、成長、最大停滞秒、製品到達状況、AI稼働率、1社員1担当の上限違反を検査します。同じ入力から同じJSONが出ることも回帰テストで確認します。

`public_experience_check.py` は一時的なローカルHTTPサーバーを起動し、HTMLから参照されるCSS/JS/manifest/icon、manifestのstart URL、Service Workerの全APP_SHELL資産を取得します。app versionとcache bustingの一致、全scriptのオフラインキャッシュ収録も検査します。

`ui_experience_check.py` は実Chromiumで、初回・中盤・終盤の全5ページに加え、危機、高密度ログ、画像失敗、端末保存不能を320 / 390 / 768 / 1280pxで検査します。横はみ出し、44px操作領域、アクセシブルネーム、重複ID、固定ナビ余白、現在地、選択状態の視覚差に加え、製品詳細・担当変更モーダルのフォーカストラップ、tickをまたぐフォーカスとDOMの維持、Escape、背景隔離も確認します。

`pytest` では保存schema移行・バックアップ・破損復旧、製品バグ統合、担当不変条件、製品パイプライン、社長判断、ミッション、実績、デバッグ導線、tick、共有処理、Service Worker runtimeを回帰確認します。

## 自動化外の確認項目

コードとローカルHTTPで再現できる検査はテストへ組み込み済みです。次の項目だけは公開環境または実機が必要です。

- スマホ縦画面での文字サイズ、safe area、タップ領域の最終確認
- iOS/Androidの「ホーム画面に追加」後の起動と更新確認
- OS共有シートからX、LINE、Discord等への実送信確認
- GitHub Pagesの配信ヘッダ、OGPクローラ表示、公開URLでのService Worker更新確認
- Androidネイティブアプリ化を行う場合のストア署名・審査対応

機能追加候補は実機プレイ結果に基づく数値バランス調整です。根拠なしに係数を変更せず、現在は販売天井、状態上限、tick順序、長期実績・ミッションを回帰テストで固定しています。

## 開発メモ

v0.3-beta.1前の文言整理として、manifest、OGP、共有まわりの説明を製品パイプライン中心へ揃え、未着手製品や危険操作の表示ノイズを抑えています。担当AI選択モーダルでは最大2体制限と、同じAIが別の仕事から外れることを明示します。

v0.3.0-beta.1後の実験として、低頻度の「社長判断」イベントを追加しています。Sales-02、Buzz-03、Security-06、Care-04、Fire-05からの提案に対して承認/却下を選び、顧客、即時売上、認知度、品質、サポート負荷、炎上度などへ小さな影響が出ます。MRRは保存値ではなく整数顧客数から再計算される方針を維持しています。

v0.3.0-beta.2相当では、社長判断イベントに上位プラン相談、緊急品質改善、売り切り大口販売、vNext前倒しを追加し、操作メニューを成長/収益/運用に整理しています。v0.3.0-beta.4以降では、次のおすすめにCTAを付け、社長判断イベント、実績/称号、debug=1のプレイテスト補助を拡張しています。v0.4では製品別炎上を実装し、広報、販売、社長判断の副作用として対象製品の炎上リスクが上がり、Fire-05で下げられるようにしています。炎上度が高い時は販売成功率と解約リスクに悪影響が出るため、Fire-05の炎上対応がより重要になります。共有文はX投稿向けに短縮し、公開URLを含めています。

v0.3系では、まず以下を検証することを目的にしています。

- 製品を作る、売る、育てる、支える流れが放置ゲームとして機能するか
- AI社長と専門AIをどの製品・どのタスクへ割り振るか悩めるか
- MRR、売り切り、vNext、サポート、炎上対応がそれぞれ違う判断になるか
- 社長判断イベントや実績が長期プレイの目標になるか
- スマホの短時間プレイで次の操作が分かるか

v0.4では、AI問い合わせ返信とAI謝罪文ジェネレーターを追加し、製品カテゴリ/相性、配置プリセット、次に何を押せばよいかを優先しています。

AI社員は、v0.3では売上や顧客を直接増減させる存在ではなく、製品ごとのタスク担当者として機能します。各タスクは製品ごとに並行担当でき、担当AI選択モーダルで1製品×1タスクに最大2体まで同時に割り振れます。AI社長は専門AIと同じ仕事に入って補助することも、別製品の担当に回すこともできます。複数AIを入れると効果が合算されます。ただし1体のAIは同時に1つの仕事だけ担当できます。


### v0.4の内部構成

保存互換を維持したまま、変更頻度と責務が異なる部分を段階的に分離しています。

- `js/data/`: 製品、社員、タスク、社長判断、実績、ミッション、バランス定数
- `js/runtime/storage.js`: localStorage障害時のタブ内一時保存フォールバック
- `js/runtime/state.js`: 初期状態生成、save値の境界検証、正規化
- `js/runtime/save.js`: save schema、旧データ移行、バックアップ、破損復旧
- `js/runtime/assignments.js`: 製品別担当の正規化と1社員1担当の不変条件
- `js/runtime/effects.js`: 開発、販売、品質管理、広報、サポート、炎上対応の効果
- `js/runtime/legacy-decisions.js`: 旧社長判断イベントの効果と互換処理
- `js/runtime/decisions.js`: 社長判断の候補選択とhandler registry
- `js/runtime/tick.js`: tick順序、ペナルティ周期、自動保存
- `js/runtime/operations.js`: 会社方針、製品シナジー、AI関係性、指標履歴、匿名プレイテスト結果
- `js/render/risk.js`: 製品リスクchip
- `js/render/insights.js`: 会社方針・相乗効果表示と読み上げ可能な推移グラフ
- `js/render/debug.js`: `?debug=1` 専用UI
- `main.js`: DOMイベント、状態を伴うゲーム操作、画面合成

外部定義が読み込めない場合は不完全な定義へ黙って退避せず、起動時に失敗を明示します。これによりService Workerの資産漏れを早期に検出できます。

製品バグは各製品の `bugs` を唯一の実値とし、ダッシュボードには最大値を表示します。旧saveの全社 `bugs` はschema移行時に稼働中の製品へ引き継ぎます。全社 `fire` と各製品の `productFire` は影響範囲が異なるため別指標のままです。

品質運用、事業拡大、AI企業タワーのミッションを追加し、Security-06雇用・品質安定化・会社Lv10・全サブスクv5・総MRR ¥1Mまで継続目標を用意しています。AI社員の個性は社員定義の性格・口癖、固有日報、雇用・強化・担当時の台詞へ反映しています。

### リリースversionとCI

versionの編集元は `version.json` です。リリース時はこの値だけを変更し、
`python scripts/release_version.py` でHTML、controller、Service Worker、manifest、
CSSの注記、READMEの配信例を更新して生成差分をコミットしてください。
`python scripts/release_version.py --check` は生成漏れを検出します。
APP_VERSION、SW cache名、CSS/JS/画像のasset token、SW登録URLは同じリリース値になります。
今回の変更ではcache tokenを更新し、新しいrendererもオフラインキャッシュへ収録しています。
Phase 1でschemaVersionは3から4へ移行済みです。このPhase 2ではschemaVersionを変更せず、schema 4のセーブへ事業部状態を既定値で補完します。

`.github/workflows/ci.yml` はpushとPRで構文、version生成漏れ、全pytest回帰、
固定seedバランスシミュレーション、HTTP/PWA資産グラフ、ChromiumのUI検証を実行します。
ブラウザパスを指定する場合は `AIBS_BROWSER=/path/to/chrome` を使用できます。

描画責務は `js/render/office.js`（オフィス、社員配置、設備、画像fallback）と
`js/render/products.js`（主力製品、ポートフォリオ、カード）へ分離しました。
factoryへ渡すcontextはgetterを使用するため、save importやslot loadでstateを置き換えても
最新状態を描画します。ゲーム操作と保存はcontroller/runtimeが引き続き管理します。


## モジュールの責務と再レビュー（2026.12.20.1）

- `main.js`: 起動、操作コマンド、状態の接続。セーブの置換後も各モジュールはlive getterから現在状態を読みます。
- `js/runtime/product-tasks.js`: 開発・品質・販売・顧客運用・製品収益の計算。DOM、タイマー、保存は直接扱いません。
- `js/runtime/save.js`: schema移行、未対応形式の保護、通常バックアップ、操作前チェックポイント、スロット、JSON。
- `js/render/dashboard.js`: ページ別の更新順序とフォーカス保持。tick中は表示ページだけ更新し、モーダルと操作中の領域を再生成しません。モーダル中は背後のページ更新も控えます。
- `js/render/modals.js`, `crew.js`, `office.js`, `products.js`, `insights.js`: 各画面の描画。ゲーム操作はコントローラへ委譲します。
- `sw.js`: installで全シェルをキャッシュし、fetchでは現行キャッシュを名前指定で読み取ります。キャッシュミスの通信完了時に書き戻さないため、遅延通信から旧キャッシュを再生成しません。

製品は主力製品の操作を先頭に置き、5製品を折り返して比較します。社員は担当状況と配置を先に表示し、人物カードにも現在担当を表示します。保存は日常操作を先頭へ集め、共有・診断・初期化は補助領域へ配置します。グラフには表示期間・単位・増減・縦軸の範囲を添えます。

追加回帰テストは将来schemaでの起動後保存、チェックポイント保持、構文チェックの終了コード、SWの遅延fetchを検証します。`tests/fixtures/simulation_24823d9.json` はマージ済み旧版で、固定seed・3シナリオを各600tick実行した結果です。実ゲームの計算結果を比較するため、独立したバランスシミュレーションの補完になります。

`main.js` には社長判断・ミッション・担当コマンドなどが残っています。今回の分離境界を維持し、今後の機能追加時は該当runtime/renderへ配置してください。ブラウザ自動検証はChromiumで行い、Android/iOSの実機インストールとネイティブ共有は別途確認が必要です。

## 第二創業編 Phase 3 — 株主・取締役会システム

第二創業の解放後、株主満足度（0〜100）と取締役会を導入します。初期値は50です。経営会議の「株主・取締役会」パネルに満足度、評価、累計配当、品質投資回数、定期レビュー回数を表示します。

**定期レビュー（30秒ごと）の増減要因**
- 総MRRが前回レビューより¥1,000超増加：+1、¥1,000超減少：-1
- 全社炎上度70以上：-2、40〜69：-1、10以下：+1
- 全5製品の平均品質90以上：+1、55未満：-1
- 満足度は常に0〜100へクランプします。複数条件は合算され、0〜100の範囲を超えません。

**取締役会イベント**
- Sales-02「売上成長投資」：認知度を伸ばす。承認で満足度+4、却下で-2
- Security-06「品質投資」：費用¥1,200で対象製品の品質+6・バグ-8。承認で満足度+4、却下で炎上+2・満足度-3
- Care-04「顧客保護方針」：費用¥900でサブスク全体の顧客満足度+4・解約リスク-3。承認で満足度+3、却下で-3
- Buzz-03「広報キャンペーン」：認知度+12と引き換えに炎上+4・製品炎上+5。承認で満足度+1、却下で-1
- Fire-05「危機対応予算」：費用¥600で全社炎上-10・対象製品炎上-12。承認で満足度+3、却下で全社炎上+3・満足度-4
- AI社長「株主配当」：手持ち資金の2%（最低¥100、手持ち資金を上限）を配当。承認で満足度+6、却下で成長投資を優先し満足度-3

各提案は既存の社長判断UIと承認・却下の仕組みを利用します。第二創業解放前は候補に現れません。定期レビューのほか、各決議の結果も株主満足度へ反映します。売上成長・品質・顧客保護・広報・危機対応・配当の選択が異なるトレードオフを生みます。

**セーブ互換性**
schemaVersionは4のままです。Phase 1/2のschema 4セーブには `shareholderBoard` を初期値（満足度50、レビュー経過0秒、MRR基準0、累計配当0、品質投資0回、レビュー0回）で補完します。既存の会社Lv、製品、社員、MRR、炎上、事業部設定、第二創業stage、実績、ログは保持し、新しいschema migrationは追加しません。

## 第二創業編 Phase 2 — 事業部システム

第二創業が解放されると、既存5製品は次の3事業部にグループ化されます。

- **業務効率化事業部**：AI日報メーカー、自動議事録AI
- **営業・マーケティング事業部**：AIスライド生成キット
- **カスタマーリスク事業部**：AI問い合わせ返信、AI謝罪文ジェネレーター

各事業部は売上40%、品質20%、顧客満足度20%、炎上安全度20%で0〜100点評価され、S（90点以上）、A（80点以上）、B（65点以上）、C（50点以上）、D（50点未満）で格付けされます。売上スコアは事業部売上¥50,000/月相当で100点に到達する正規化値です。買い切り製品は累計売上を同じ尺度で評価します。

第二創業の解放後、事業部評価に応じて担当製品の業務効率ボーナスが適用されます。Bは+3%、Aは+6%、Sは+10%。開発、品質管理、販売、広報、サポート、炎上対応のタスク効果へ加算し、バグ発生・炎上発生の係数や製品価格、顧客数、MRRの算出式には直接変更を加えません。タスク改善を通じた間接的な成長は発生します。

保存スキーマはschemaVersion 4のままです。Phase 1のschema 4セーブには `businessUnits.enabled` を既定値で補完し、会社Lv、製品、社員、売上、炎上、第二創業stage、実績、ログを保持します。新しいschema migrationは不要です。

## 2026.12.20.1 — バックアップだけが残った場合の起動

通常のセーブがなく復元用データだけが残っている場合は、復元か新規開始を選択するまで進行と保存を停止します。復元候補はチェックポイント、直前のバックアップの順です。新規開始を選んでも復元元はチェックポイントに残り、後からセーブ管理で復元できます。別のタブで先に保存した場合は再読み込みしてください。

### 判断しやすさとプレイ体験の改善

- オフィスの「売上」は所持金を示す「資金」へ修正。毎秒収入、月額収入（MRR）、売り切り累計を区別し、300秒＝ゲーム内1か月の換算を説明します。
- 製品概要の開発バーも必要開発量から百分率を計算します。「注力製品」は月額収入トップ／開発中から自動選択し、ユーザーが固定できます。累計ベストセラーは別表示です。固定は端末内の表示設定で、schema 3のゲームセーブや計算には影響しません。
- 危険な製品炎上・解約・バグへの対応は、報酬受取と会社拡張より先に案内します。社長判断は引き続き確認対象として表示します。
- 注力カードは現在の状態に合った担当変更へ直接進みます。決定前に、移動元の担当不在・継続担当・解除されるAIを表示します。対応するAIだけを選択肢に表示します。
- 初期チーム画面は採用を先頭へ。強化の基準効果は既存runtimeを使って比較します。方針も現在からの効果変化を併記します。
- 初回ガイドは受託収入だけでは終了せず、製品の初顧客／初販売まで続きます。Sales-02を最初に採用した場合は社長による開発を案内します。オフィスに作業進捗と次の拡張目標を表示し、採用・開発・完成・初売上の通知と既存の成果カードをつなぎます。
- 1分以上の不在時に実際に付与したオフライン収益、対象時間、担当AI数、次のおすすめを表示します。上限2時間と、不在中に開発進捗は進まないことを明記します。収益式と付与回数は変えていません。
- 経営は成長・収入・危険を先頭に要約し、詳細グラフと連携説明は展開式にします。保存は実際に保存された時刻、復元元の種類と時刻、3つのスロットを表示し、JSON移行操作をまとめます。
- 補助見出しを減らし、重要な説明を14px程度へ。ナビを共通SVGへ統一し、オフィスは選択社員の説明を中心に、常時吹き出しと重複ラベルを減らします。動きを抑える設定を尊重します。

検証は `python -m pytest -q`、`node scripts/evaluate_balance.js --assert`、`python scripts/public_experience_check.py`、`python scripts/ui_experience_check.py` を使用します。追加回帰テストは表示進捗、危険時のおすすめ、主力指標の分離、配置変更の事前表示、ガイド完了条件、強化効果の非破壊比較を検査します。UI検査は5画面・6幅の44ケースと6モーダルに加え、SVG・注力選択・経営要約・保存スロット・初回採用・変更影響の表示を確認します。

Android/iOS実機のPWAインストールとOS共有、長期プレイの面白さは別途実機・ユーザープレイテストが必要です。

このリリースの回帰CIは全て合格し、pytest は 310 passed でした。

## 第二創業編 Phase 5（最終フェーズ）

- **Legal-08 / リーガルエイト**：会社Lv10で解放する法務・コンプライアンス専任アドバイザー。Finance-07と同様に製品タスクには配置せず、雇用・強化で買収費用をLvごとに2%（最大20%）軽減し、未審査買収の炎上ペナルティを回避します。
- **M&A**：第二創業解放後、経営画面の企業買収パネルから4社を買収できます。会社資金から買収額を一度だけ支出し、対象会社のMRRを総MRR・継続収入・業界シェアに反映します。買収済み企業の重複購入と資金不足による購入は不可です。
- **推定時価総額**：総MRR × 12 × 16 ＋ 手元資金。ゲーム内の評価ルールです。
- **コンプリート**：業界シェア60%以上・総MRR ¥5,000,000以上・推定時価総額 ¥1,000,000,000以上を同時に達成すると演出が一度発生します。達成フラグは保存され、経営画面のCOMPLETE表示と再演ボタンで確認できます。
- セーブの `schemaVersion` は **4のまま**。新フィールド `acquisitions` / `endingCompleted` とLegal-08の社員レベルは旧データからdefault-fillで補完します。
- リリース: `version.json` → `python scripts/release_version.py` → `python scripts/release_version.py --check`。回帰確認: `python -m pytest -q`、`node scripts/evaluate_balance.js --assert`、UIチェック。

## 保存形式変更後の復旧方針（レビュー候補）

- 旧版へ単純に戻すと、旧 localStorage の値が表示され、進行が巻き戻ったように見えます。新しい guarded キーは残るため、修正は同形式を読める新版への forward fix を原則とします。サイトデータを消さないでください。
- 保存管理の通常JSON書き出しは現在のプレイ状態1件を互換形式で保存します。復旧用の全保存データの書き出しは、保存済みの guarded 生データと旧キー（primary、backup、checkpoint、corrupt、slot 1〜3）を両方記録する読み取り専用の別形式です。書き出す前に他のタブを閉じてください。旧版と新版を自動合成せず、ファイルをそのまま通常のJSON読み込みに渡さないでください。
- 修復時はまず両系統をこのファイルに保全し、guarded を読む新版に戻す。ユーザーが選んだ状態だけを通常JSONで復元する。旧版へ意図的に移す必要があれば、guarded 対応版から通常JSONを書き出し、旧版のJSON読み込みで内容を確認する（主保存のみ。手動スロット・チェックポイントの自動移管はしない）。旧版での追加進捗は別の記録として残り、新版へ戻した時に自動上書きされません。

復旧QA（隔離環境のみ）: Node.js 24 と Chromium/Chrome、旧版の専用チェックアウト（bc46a9c5）を用意し、
`node scripts/check_save_recovery_browser.js <旧版のチェックアウト> <Chrome実行ファイル>` を実行。
合成データ、ループバック、専用プロファイルで旧書き込み、移行競合、手動スロット、チェックポイント、実ファイル書き出し、旧版の明示JSON読み込みを確認します。実際のサイトとユーザーの保存は使いません。
