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

# 日本語フォントのインストール（未インストールの場合）
sudo apt install -y fonts-noto-cjk fonts-noto-cjk-extra
```

### 実行方法

```bash
python3.11 src/main.py
```

## 機能

検討中
