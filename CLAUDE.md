# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## プロジェクト概要

Pi Dashboardは、ニュース・時刻・天気・メモなど、日常で目に入れておきたい情報を表示するデジタルサイネージアプリケーションです。Raspberry Piで常時表示し、日々の生活に必要な情報を一目で確認できます。
機能ごとに画面を作成し、一定時間ごとに画面を切り替えることで、情報を巡回します。

## 技術スタック

- **言語**: Python 3.11.14
- **GUI フレームワーク**: Tkinter（Python標準ライブラリ）
- **対象環境**: Raspberry Pi

## 開発環境

- **開発OS**: WSL2 上の Ubuntu
- **Python環境管理**: venv/uv は使用しない
  - 理由: tkinter がホストの日本語フォントを正しく認識できないため
  - システムのPythonを直接使用する
- **環境の目的**: この開発専用の環境とする

## 言語方針

- **コミュニケーション**: 日本語で行う
- **コードコメント**: 日本語で記述する
- **ドキュメント**: 日本語で記述する
- **変数名・関数名**: 英語を使用（プログラミングの標準慣行に従う）

## 開発状況

プロジェクト初期段階。技術スタックと開発環境の方針が確立されました。

## プロジェクト構造

```
pi-dashboard/
├── src/                    # アプリケーションのソースコード
│   ├── main.py            # メインファイル（ページループ管理）
│   ├── clock_screen.py    # 時計表示画面
│   ├── news_screen.py     # ニュース表示画面（予定）
│   ├── weather_screen.py  # 天気表示画面（予定）
│   └── memo_screen.py     # メモ表示画面（予定）
├── assets/                 # 画像やリソースファイル
├── tests/                  # テストコード
├── .github/                # GitHub関連ファイル
│   └── ISSUE_TEMPLATE.md  # Issueテンプレート
├── README.md               # プロジェクト説明
└── CLAUDE.md               # Claude Code用の指示
```

## アーキテクチャ

### 画面管理の構造
- **画面ごとにファイルを分割**: 各機能画面（時計、ニュース、天気、メモ）は独立したファイルとして実装
  - 例: `clock_screen.py`, `news_screen.py`, `weather_screen.py`, `memo_screen.py`
- **main.pyの役割**: ページのループ管理を担当
  - 各画面を一定時間ごとに切り替える
  - 画面の初期化と破棄を管理
  - アプリケーション全体のライフサイクルを制御

### 画面クラスの実装ルール
各画面ファイルは以下の構造を持つ：
- 画面を表す独立したクラスを定義
- `__init__`メソッドでTkinterのルートウィンドウを受け取る
- 画面の描画と更新ロジックを実装
- 必要に応じてクリーンアップメソッドを提供

## 開発・実行コマンド

- **アプリケーション実行**: `python3.11 src/main.py`
- **依存関係インストール**:
  ```bash
  sudo add-apt-repository ppa:deadsnakes/ppa
  sudo apt update
  sudo apt install python3.11 python3.11-tk
  ```

## GitHub連携

### Issue操作
- GitHubのissue操作（一覧取得、作成、更新など）は、MCPサーバー経由で行う
  - Claude CodeのGitHub MCPツールを使用する
  - `gh` コマンドではなくMCPツールを優先する

### Issueフォーマット
- issue作成時は `.github/ISSUE_TEMPLATE.md` で定義されたフォーマットに従う
  - 概要、目的、実装詳細、受け入れ基準を明確に記載する
  - 詳細は [.github/ISSUE_TEMPLATE.md](.github/ISSUE_TEMPLATE.md) を参照

### 開発ワークフロー

すべての機能追加・変更は以下のワークフローに従う：

#### 1. Issue作成
- 機能追加や変更の前に、必ずissueを作成する
- `.github/ISSUE_TEMPLATE.md` のフォーマットに従う
- MCPツールを使用してissueを作成

#### 2. ブランチ作成
- ブランチ命名規則: `feature/issue-{番号}-{説明}`
  - 例: `feature/issue-1-clock-screen`
  - issue番号を必ず含める
  - 説明は簡潔に（ケバブケース）

#### 3. 実装
- issueの受け入れ基準を満たすように実装
- アーキテクチャとコーディング規約に従う

#### 4. コミット
- コミットメッセージにissue番号を含める
  - 例: `現在時刻表示画面の実装 (#1)`
- Claude Code の署名を含める

#### 5. Push & PR作成
- ブランチをリモートにpush: `git push -u origin feature/issue-{番号}-{説明}`
- MCPツールを使用してPRを作成
- PRのタイトルにissue番号を含める
- PR本文に `Closes #{番号}` を記載（自動クローズ用）

#### 6. マージ
- **PRのマージはGitHub上で人間が行う**
- Claude Codeは自動マージを行わない
- **マージ方法: Squash merge を使用**
  - コミット履歴を1つにまとめてマージ
  - mainブランチの履歴を綺麗に保つ
- レビュー後、問題なければGitHub UIからマージ

#### Claude Codeへの指示例
```
「〇〇機能のissueを作成して」
「issue #X を実装して」
「ブランチを切ってPRを出して（マージは人間が行う）」
```


