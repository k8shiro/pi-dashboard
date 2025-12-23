#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
Pi Dashboard - メインアプリケーション
ページのループ管理を行う
"""

import tkinter as tk
import logging
from typing import Optional
from screen_protocol import Screen
from clock_screen import ClockScreen
from host_status_screen import HostStatusScreen

# ロガーの設定
logger = logging.getLogger(__name__)


class PiDashboard:
    """Pi Dashboard メインアプリケーションクラス"""

    def __init__(self, screen_switch_interval: int = 10000) -> None:
        """
        アプリケーションの初期化

        Args:
            screen_switch_interval: 画面切り替え間隔（ミリ秒）、デフォルト10秒
        """
        # Tkinterルートウィンドウの作成
        self.root: tk.Tk = tk.Tk()
        self.root.title("Pi Dashboard")

        # フルスクリーン設定（Escキーで終了可能）
        self.root.attributes('-fullscreen', True)
        self.root.bind('<Escape>', lambda e: self.quit_app())

        # 現在の画面
        self.current_screen: Optional[Screen] = None

        # 画面リスト
        # Screen Protocolに準拠した画面クラスのリスト
        self.screens: list[type[Screen]] = [
            ClockScreen,          # 時計画面
            HostStatusScreen      # ホストステータス画面
            # 今後追加: NewsScreen, WeatherScreen, MemoScreen
        ]

        # 現在の画面インデックス
        self.current_screen_index: int = 0

        # 画面切り替え間隔（ミリ秒）
        self.screen_switch_interval: int = screen_switch_interval

        # 最初の画面を表示
        self.show_next_screen()

    def show_next_screen(self) -> None:
        """次の画面を表示"""
        # 現在の画面をクリーンアップ
        if self.current_screen is not None:
            self.current_screen.cleanup()

        # 次の画面を表示
        ScreenClass = self.screens[self.current_screen_index]
        self.current_screen = ScreenClass(self.root)

        # 画面切り替えをログ出力
        logger.info(f"Screen displayed: index={self.current_screen_index}, "
                    f"class={ScreenClass.__name__}")

        # 画面インデックスを更新（循環）
        self.current_screen_index = (self.current_screen_index + 1) % len(self.screens)

        # 複数画面がある場合は、一定時間後に次の画面に切り替え
        if len(self.screens) > 1:
            self.root.after(self.screen_switch_interval, self.show_next_screen)

    def quit_app(self) -> None:
        """アプリケーションを終了"""
        # 現在の画面をクリーンアップ
        if self.current_screen is not None:
            self.current_screen.cleanup()

        self.root.quit()
        self.root.destroy()

    def run(self) -> None:
        """アプリケーションを実行"""
        self.root.mainloop()


def main() -> None:
    """メイン関数"""
    app = PiDashboard()
    app.run()


if __name__ == '__main__':
    main()
