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

#### Screen Protocol（構造的部分型）
すべての画面クラスは `screen_protocol.py` で定義された Screen Protocol に準拠する：

```python
# src/screen_protocol.py
from typing import Protocol
import tkinter as tk

class Screen(Protocol):
    root: tk.Tk
    def __init__(self, root: tk.Tk) -> None: ...
    def cleanup(self) -> None: ...
```

**重要**:
- **継承は不要** - Protocolは構造的部分型（Duck typing + 型安全性）
- 必要なメソッドを実装するだけで、型チェッカーが検証
- Python 3.8+ の現代的な設計パターン

#### 必須実装
各画面クラスは以下を実装する：
- `__init__(self, root: tk.Tk) -> None`: 画面の初期化
- `cleanup(self) -> None`: 画面のクリーンアップ処理（タイマーキャンセル、ウィジェット破棄など）

#### プライベートメソッドの命名規則
- **外部から呼ばれないメソッド**: 先頭にアンダースコア `_` を付ける（PEP 8準拠）
  - 例: `_update_time()`, `_refresh_data()`
- **公開API**: `cleanup()` など、main.pyや他のクラスから呼ばれるメソッド
- **内部実装**: クラス内部でのみ使用されるメソッドは必ずプライベート化する

#### 型ヒント
- すべてのメソッドに型ヒントを付ける
- 属性にも型ヒントを付ける
- `from typing import Optional` などを適切に使用

## 開発・実行コマンド

- **アプリケーション実行**: `python3.11 src/main.py`
- **依存関係インストール**:
  ```bash
  # Python 3.11 と Tkinter
  sudo add-apt-repository ppa:deadsnakes/ppa
  sudo apt update
  sudo apt install python3.11 python3.11-tk

  # Python パッケージ（apt推奨）
  sudo apt install python3-psutil
  ```

  **注意**: pipではなくaptを使用する
  - 理由: venv/uvは使用しない方針（tkinterの日本語フォント問題）
  - `requirements.txt`は依存関係の記録用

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

## テスト方針

### テスト戦略

すべてのコードは品質保証のため、以下のテスト・チェックを実施する：
- **ユニットテスト**: 各画面クラスの機能と表示内容をテスト
- **型チェック**: mypyによる静的型チェック
- **コード品質**: flake8によるPEP8準拠チェック
- **CI/CD**: GitHub Actionsで自動実行

### テストツール

- **pytest**: ユニットテストフレームワーク
- **mypy**: 静的型チェッカー
- **flake8**: PEP8コードスタイルチェッカー
- **xvfb**: CI環境でのTkinter仮想ディスプレイ

### テスト実行コマンド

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

### テストディレクトリ構造

```
tests/
├── test_main.py               # PiDashboardメインアプリケーションのテスト
├── test_clock_screen.py       # ClockScreenのテスト
├── test_host_status_screen.py # HostStatusScreenのテスト
└── test_*.py                  # 今後追加される画面のテスト
```

### 画面クラスのテスト方針

各画面クラス（`***Screen`）のテストでは以下をカバーする：

#### 1. 基本機能テスト
- **インスタンス化**: 画面クラスが正常にインスタンス化できる
- **cleanup()**: cleanup()メソッドが正常に動作する
- **Protocol準拠**: Screen Protocolに準拠している

#### 2. 表示内容テスト
Tkinterウィジェットのテキストを直接取得してテストする：
```python
# ラベルのテキストを取得
text = label.cget('text')  # または label['text']

# フォーマットや内容を検証
assert re.match(r'\d{2}:\d{2}:\d{2}', text)  # 時刻形式
assert text != ""  # 空でないことを確認
```

**重要**: ログ出力は不要 - ウィジェットプロパティを直接読み取る

#### 3. テスト例

```python
# tests/test_clock_screen.py
import tkinter as tk
import re
from clock_screen import ClockScreen

def test_clock_screen_displays_time():
    """時計画面が時刻をHH:MM:SS形式で表示する"""
    root = tk.Tk()
    screen = ClockScreen(root)

    # time_labelのテキストを取得
    time_text = screen.time_label.cget('text')

    # HH:MM:SS形式かチェック
    assert re.match(r'\d{2}:\d{2}:\d{2}', time_text)

    screen.cleanup()
    root.destroy()
```

### テスト対象

#### ClockScreen
- 時刻が `HH:MM:SS` 形式で表示される
- 日付が `YYYY年MM月DD日` 形式で表示される
- 曜日が表示される（月, 火, 水, 木, 金, 土, 日）

#### HostStatusScreen
- ホスト名が表示される
- IPアドレスが表示される（形式チェックまたは「取得不可」）
- インターネット接続状態が表示される（「接続」「切断」「不明」）
- CPU使用率が `XX.X%` 形式で表示される
- メモリ使用率が表示される（パーセンテージとバイト数）
- ディスク使用率が表示される（パーセンテージとバイト数）
- 稼働時間が表示される

### CI/CD

GitHub Actionsで以下のワークフローを自動実行：

#### テストワークフロー (`.github/workflows/test.yml`)
- PRとpush時に自動実行
- xvfbで仮想ディスプレイを起動してTkinterテストを実行
- すべてのテストがパスすることを確認

#### Lintワークフロー (`.github/workflows/lint.yml`)
- PRとpush時に自動実行
- **mypy**: 型チェック（`src/` ディレクトリ）
- **flake8**: PEP8準拠チェック（`src/`, `tests/` ディレクトリ）

### コーディング規約

#### PEP8準拠
- 最大行長: 100文字
- flake8設定: `.flake8` ファイルで管理
- W503（バイナリ演算子前の改行）は許容

#### 型ヒント
- すべての関数・メソッドに型ヒントを付ける
- 属性にも型ヒントを付ける
- mypyで型チェックを実施（`--ignore-missing-imports`）

### 開発用依存関係

開発用パッケージは `requirements.txt` に記載：
```
# テスト・Lint用
pytest>=7.0.0
mypy>=1.0.0
flake8>=6.0.0
```

**注意**: 実行用パッケージ（psutilなど）はaptでインストールし、開発用パッケージ（pytest, mypy, flake8）はpipでインストールする。


