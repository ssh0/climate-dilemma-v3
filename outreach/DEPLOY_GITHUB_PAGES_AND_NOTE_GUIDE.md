# GitHub Pages 公開・note 開設・Qiita 連携ガイド（`ssh0` 名義）

> **注意**: 以下のコマンド・アカウント登録はすべて **あなた自身の確認・決裁後** に実行してください（エージェントは外部プッシュ・アカウント作成・投稿を行っていません）。

## 1. GitHub Pages へ公開する手順（3分）

```bash
# 1) GitHub上で空の公開リポジトリ `climate-dilemma-v3` を作成（アカウント: ssh0）
#    （gh CLI を使う場合の例）
cd climate-dilemma-v3-oss
git log -1 --format='%an <%ae>'   # -> ssh0 <ssh0@users.noreply.github.com> を確認
gh repo create ssh0/climate-dilemma-v3 --public --source=. --remote=origin --push
# ※ gh を使わない場合:
# git remote add origin https://github.com/ssh0/climate-dilemma-v3.git
# git push -u origin main
```

2. GitHub のリポジトリ設定 **Settings → Pages → Build and deployment**:
   - Source: `Deploy from a branch`
   - Branch: `main` / Folder: `/ (root)` → **Save**
3. 数分後に公開されるURL:
   - 日本語トップ（ゲーム）: `https://ssh0.github.io/climate-dilemma-v3/`
   - 英語トップ: `https://ssh0.github.io/climate-dilemma-v3/?lang=en`
   - 専門・検証ダッシュボード: `https://ssh0.github.io/climate-dilemma-v3/technical/`
   - 30分WS進行表: `https://ssh0.github.io/climate-dilemma-v3/facilitator.md`

## 2. `note` アカウント新規開設の最短手順（5分）

1. https://note.com/ へアクセスし **「会員登録」** を開く。
2. メールアドレスを登録し、確認コードを入力（公開情報に本名や勤務先は含めない）。
3. **クリエイター名**: `ssh0` ／ **note ID（URL末尾）**: `ssh0`（既に使用中の場合は `ssh0_sd` など短い派生）。
4. **プロフィール文の例**（コピペ可）:
   > 行動ゲーム理論 × システムダイナミクスで、社会や政策のトレードオフを「ブラウザで触れる思考道具」として作っています。データ・数理・限界まで公開。GitHub: `https://github.com/ssh0`
5. **見出し画像**: 公開したゲームの `case-022` または `cbamLow` で **「🖼 診断カードPNG保存」** を押して得た `1200×630` PNGをそのままヘッダーに設定すると、note の推奨サイズ（1280×670）に近く視認性が高まります。

## 3. Qiita と note の棲み分け＆相互リンク（内容重複・共食い防止）

| 媒体 | 読者 | 切り口 | 原稿ファイル |
| --- | --- | --- | --- |
| **GitHub Pages** | 全員（引用元URL） | 3分体験ゲーム＋4役交渉＋再現コード一式 | `../index.html` |
| **Qiita** | エンジニア・データ科学者 | `OOS 4/9 → 9/9` 改修記・XMILE⇔JS `5.00e-12` 一致検証 | [`./qiita_article_ssh0.md`](./qiita_article_ssh0.md) |
| **note** | 一般層・教員・政策関心層 | 数式ゼロ・5つの通説ファクトチェック＋30分WS活用法 | [`./note_article_ssh0.md`](./note_article_ssh0.md) |
| **SNS / Show HN** | 拡散・海外技術層 | 1スクリーンで驚く数値フック＋`?lang=en` 直リンク | [`./show_hn_and_sns_en_ja.md`](./show_hn_and_sns_en_ja.md) |

- **公開の推奨順**: ① GitHub Pages → ② Qiita（技術的信頼の土台）＋ note（一般層入口）→ ③ SNS / Show HN。
- Qiita 末尾に note 記事リンク、note 末尾に Qiita 記事リンクと GitHub Pages URL を相互設置する。
- **事前チェック**: 本リポジトリの `index.html` や `README.md` に個人名・ローカルパスが含まれていないことを最終確認済み。
