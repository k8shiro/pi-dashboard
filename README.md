# Pi Dashboard

デジタルサイネージ型情報ディスプレイ

## 概要

ニュース・時刻・天気・メモなど、日常で目に入れておきたい情報を表示するデジタルサイネージアプリケーションです。Raspberry Piで常時表示し、日々の生活に必要な情報を一目で確認できます。

## 技術スタック

- **言語**: Python 3.11
- **GUI フレームワーク**: Tkinter
- **対象環境**: Raspberry Pi / Linux

## 環境要件

### 必須要件

- Python 3.11
- python3-tk（Tkinter）
- **日本語フォント**（日本語表示のため必須）

### インストール

```bash
# Python 3.11 と Tkinter のインストール
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.11 python3.11-tk

# Python パッケージのインストール
sudo apt install python3-psutil

# 日本語フォントのインストール（未インストールの場合）
sudo apt install -y fonts-noto-cjk fonts-noto-cjk-extra
```

## 使い方

### アプリケーションの起動

```bash
python3.11 src/main.py
```

アプリケーションはフルスクリーンで起動します。

### 操作方法

- **終了**: `Esc` キーを押す
- **画面切り替え**: 自動で切り替わります（複数画面実装時）

### 現在実装されている画面

#### 1. 時計画面
現在時刻と日付を表示します。

- **時刻表示**: HH:MM:SS 形式（24時間表記）
- **日付表示**: YYYY年MM月DD日（曜日）形式
- **自動更新**: 1秒ごとに更新

## トラブルシューティング

### フルスクリーンから抜けられない
`Esc` キーを押してアプリケーションを終了してください。

### 日本語が表示されない
日本語フォントがインストールされているか確認してください。

```bash
sudo apt install -y fonts-noto-cjk fonts-noto-cjk-extra
```

### Tkinterが見つからない
python3-tk がインストールされているか確認してください。

```bash
sudo apt install python3.11-tk
```

## テスト

### テスト実行

```bash
# ユニットテスト実行
pytest tests/ -v

# 型チェック
mypy src/ --ignore-missing-imports

# PEP8チェック
flake8 src/ tests/ --max-line-length=100

# すべて実行
pytest tests/ -v && mypy src/ --ignore-missing-imports && flake8 src/ tests/ --max-line-length=100
```

### 開発用パッケージのインストール

```bash
# pipでインストール
pip install pytest mypy flake8

# または、requirements.txtから一括インストール（開発用依存関係も含む）
pip install -r requirements.txt
```

### CI/CD

GitHub Actionsで以下のワークフローを自動実行：
- **Tests**: PR/push時にユニットテストを自動実行
- **Lint**: PR/push時にmypy（型チェック）とflake8（PEP8チェック）を自動実行

ワークフローの詳細は `.github/workflows/` を参照してください。

## 機能

検討中
