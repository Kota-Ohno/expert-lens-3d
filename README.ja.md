# expert-lens-3d

[English README](./README.md)

**3Dモデルの造形・参照画からの立体化・多部位ズームによる品質収束**を一気通貫で進めるための、3スキル同梱バンドル（Agent Skills）です。

汎用的な指示文づくり単体（軽量版）だけを使いたい場合は、単体リポジトリ [Kota-Ohno/expert-lens](https://github.com/Kota-Ohno/expert-lens) をご覧ください。

## 3つのスキルの連携イメージ

AI による 3D 制作や見た目磨きが止まりやすい原因は、①狙いがふわっとしている（安っぽい・平坦）、②正面1方向だけでOKにして横や裏が破綻する、③自己採点が甘く直し続けても頭打ちになる、の3つです。このバンドルは役割を3段階に分けて解決します。

```text
[1. expert-lens]        「なんか安っぽい・平坦」を専門語（アンカーワード）と
                        必須条件2〜3個・禁止事項へ言語化して狙いを定める
        │
        ▼
[2. artist-eye-3d]      構造デッサン・写り方（レンズ歪みや影）の分離を行い、
                        5方向以上×2通りの光で造形検証＋参照画の多部位ズーム照合
        │
        ▼
[3. quality-loop]       compare.py で原寸2〜4倍ズームの REF|OLD|NEW 並び画像と
  + scripts/compare.py  ズレ上位3区画（--box座標）・輪郭一致率を自動算出し、
                        1か所ずつ修正→悪化したらロールバック→新旧伏せ3回比較で収束
```

### 同梱スキル一覧

1. **`skills/expert-lens/SKILL.md`**
   - 造形や磨きの入口で、数問の感覚的な選択肢から `Bevel / Weighted Normals`・`Subsurface Scattering`・`Micro-roughness`・`Rim light` などの専門語と禁止事項をその場で引き出します。
   - 必須2〜3個と任意拡張の切り分け＋事前整合性チェックで、条件の盛りすぎを防ぎます。
2. **`skills/artist-eye-3d/SKILL.md`**（＋ `references/reference-character.md`）
   - 構造デッサン、影とハイライトからの逆向き推論、「物そのもの」と「写り方」の分離、5方向以上×2光源での実物確認を徹底します。
   - 参照画に寄せる人物3D向けに、目と輪郭優先・グレー単色での継ぎ目確認・**顔／襟／手／靴／縁の2〜4倍ズーム比較**の手順を収録しています。
3. **`skills/quality-loop/SKILL.md`**（＋ `scripts/compare.py`, `references/prompts.md`, `tools.md`, `evidence.md`）
   - 「1周につき一番悪い1か所だけ直す」「1角度でも悪化したら戻す」「頭打ち時は `expert-lens` で切り口を組み直す」という収束ループを回します。
   - 付属の `compare.py` が `REF | OLD | NEW` をぼかさず（`NEAREST`）2〜4倍にズームした比較画像と、色差・輪郭重なり率・最大ずれ(px)・**そのまま次のズーム指定に使えるズレ上位3区画の座標**を自動出力します。
   - 経緯を伏せた独立点検役・順番入れ替え3回の新旧伏せ比較・物差し事前検証つきの採点役テンプレートと、根拠と未検証事項を正直にまとめた [evidence.md](./skills/quality-loop/references/evidence.md) を同梱しています。

## 導入方法

リポジトリを取得し、`skills/` 配下の3フォルダをお使いの AI エージェントのスキル置き場へコピーしてください。

```bash
git clone https://github.com/Kota-Ohno/expert-lens-3d.git
```

- **Antigravity（共通設定）**：`skills/*` を `~/.gemini/config/skills/` へコピー
- **Antigravity（プロジェクト別）**：`skills/*` を `.agents/skills/` へコピー
- **Claude Code / Codex などの対応環境**：各ツールの `skills/` 配下へコピー

※すでに単体版の `expert-lens` を導入済みの場合は、`skills/artist-eye-3d` と `skills/quality-loop` だけ追加すれば使えます。

### `compare.py` を使う場合の準備（任意）

```bash
pip install pillow numpy
```

実行例（特定部位を4倍ズームして原画・前・後を比較）：

```bash
python skills/quality-loop/scripts/compare.py \
  --ref ref_side.png --old v1_side.png --new v2_side.png \
  --box 400,300,200,160 --scale 4 --bg 255,255,255 --out cmp_face.png
```

## ライセンス

[MIT](./LICENSE)
