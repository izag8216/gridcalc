<p align="center">
  <a href="https://github.com/izag8216/gridcalc">
    <img src="assets/header.svg" alt="gridcalc header" width="100%">
  </a>
</p>

<h1 align="center">gridcalc</h1>

<p align="center">
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License: MIT">
  </a>
  <a href="https://github.com/izag8216/gridcalc/actions">
    <img src="https://img.shields.io/badge/Tests-passing-brightgreen?style=for-the-badge&logo=pytest&logoColor=white" alt="Tests passing">
  </a>
  <a href="https://pypi.org/project/gridcalc/">
    <img src="https://img.shields.io/badge/PyPI-v0.1.0-blue?style=for-the-badge&logo=pypi&logoColor=white" alt="PyPI">
  </a>
</p>

<p align="center">
  <strong>CSS Grid / Flexbox 計算機 CLI</strong><br>
  シンプルなパラメータからレスポンシブレイアウト CSS を生成。ランタイム依存ゼロ。
</p>

<p align="center">
  <a href="README.md">English</a>
</p>

---

## 機能

- **Grid 計算** — カラム数とガター幅から `grid-template-columns`、gap、max-width、padding を算出
- **Flexbox 計算** — `flex-basis`、gap、wrap モードを計算。ブレークポイント別バリエーションも対応
- **レスポンシブ生成** — 最小/最大幅を設定し、流体グリッドのブレークポイント別 CSS を自動生成
- **CSS 検証** — サブピクセル gap、grid-template-columns 抜け、flex アンチパターンを検出
- **複数出力フォーマット** — CSS カスタムプロパティ、SCSS 変数、Tailwind 設定スニペット
- **パイプライン対応** — stdout またはファイル出力でビルドシステムに組み込み可能

## インストール

```bash
pip install gridcalc
```

またはソースから:

```bash
git clone https://github.com/izag8216/gridcalc.git
cd gridcalc
pip install -e ".[dev]"
```

## クイックスタート

### 12カラムグリッドを生成

```bash
gridcalc grid --columns 12 --gutter 24px --max-width 1200px --output grid.css
```

### Flexbox レイアウトを生成

```bash
gridcalc flexbox --items 4 --gap 16px --wrap --output flex.css
```

### レスポンシブブレークポイントを生成

```bash
gridcalc responsive --base 4 --fluid --min 320 --max 1440 --output tokens.css
```

### 既存 CSS の検証

```bash
gridcalc validate styles.css --report issues.md
```

## 使い方

詳細なコマンドリファレンスは [docs/usage.md](docs/usage.md)、Python API は [docs/api.md](docs/api.md) を参照してください。

## 例

一般的なユースケースは [examples/basic/](examples/basic/) をご覧ください。

## コントリビューション

開発セットアップとガイドラインは [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。

## ライセンス

MIT License。詳細は [LICENSE](LICENSE) をご覧ください。
