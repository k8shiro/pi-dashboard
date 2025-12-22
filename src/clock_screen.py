#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
時計表示画面
現在時刻と日付を表示する
"""

import tkinter as tk
from datetime import datetime
from typing import Optional


class ClockScreen:
    """時計表示画面クラス（Screen Protocolに準拠）"""

    def __init__(self, root: tk.Tk) -> None:
        """
        初期化メソッド

        Args:
            root: Tkinterのルートウィンドウ
        """
        self.root: tk.Tk = root
        self.update_timer_id: Optional[str] = None

        # 背景色を設定
        self.root.configure(bg='black')

        # メインフレームを作成（中央配置用）
        self.main_frame = tk.Frame(root, bg='black')
        self.main_frame.place(relx=0.5, rely=0.5, anchor='center')

        # 時刻表示ラベル
        self.time_label = tk.Label(
            self.main_frame,
            font=('Arial', 120, 'bold'),
            fg='white',
            bg='black'
        )
        self.time_label.pack(pady=20)

        # 日付表示ラベル
        self.date_label = tk.Label(
            self.main_frame,
            font=('Arial', 48),
            fg='white',
            bg='black'
        )
        self.date_label.pack()

        # 時刻の更新を開始
        self._update_time()

    def _update_time(self) -> None:
        """
        時刻を更新するメソッド（内部用）
        1秒ごとに呼び出される
        """
        now = datetime.now()

        # 時刻を HH:MM:SS 形式でフォーマット
        time_string = now.strftime('%H:%M:%S')
        self.time_label.config(text=time_string)

        # 日付を日本語形式でフォーマット
        # 曜日を日本語に変換
        weekdays = ['月', '火', '水', '木', '金', '土', '日']
        weekday = weekdays[now.weekday()]
        date_string = now.strftime(f'%Y年%m月%d日（{weekday}）')
        self.date_label.config(text=date_string)

        # 1000ミリ秒（1秒）後に再度このメソッドを呼び出す
        self.update_timer_id = self.root.after(1000, self._update_time)

    def cleanup(self) -> None:
        """
        画面のクリーンアップ処理
        画面切り替え時に呼び出される
        """
        # タイマーをキャンセル
        if self.update_timer_id is not None:
            self.root.after_cancel(self.update_timer_id)
            self.update_timer_id = None

        # ウィジェットを破棄
        if self.main_frame:
            self.main_frame.destroy()
