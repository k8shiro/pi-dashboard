#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
ホストステータス表示画面
システムの状態を表示する
"""

import tkinter as tk
import psutil
import socket
import subprocess
import platform
from datetime import datetime
from typing import Optional


class HostStatusScreen:
    """ホストステータス表示画面クラス（Screen Protocolに準拠）"""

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
        self.main_frame.pack(expand=True, fill='both', padx=40, pady=40)

        # タイトル
        self.title_label = tk.Label(
            self.main_frame,
            text="システムステータス",
            font=('Arial', 36, 'bold'),
            fg='white',
            bg='black'
        )
        self.title_label.pack(pady=(0, 20))

        # ステータス情報用のフレーム
        self.status_frame = tk.Frame(self.main_frame, bg='black')
        self.status_frame.pack()

        # ステータス項目のラベルを作成
        self._create_status_labels()

        # ステータスの更新を開始
        self._update_status()

    def _create_status_labels(self) -> None:
        """ステータス表示用のラベルを作成（内部用）"""
        # ホスト名
        self.hostname_label = self._create_label_pair("ホスト名:", "")

        # IPアドレス
        self.ip_label = self._create_label_pair("IPアドレス:", "")

        # インターネット接続
        self.internet_label = self._create_label_pair("インターネット:", "")

        # CPU使用率
        self.cpu_label = self._create_label_pair("CPU使用率:", "")

        # メモリ使用率
        self.memory_label = self._create_label_pair("メモリ使用率:", "")

        # ディスク使用率
        self.disk_label = self._create_label_pair("ディスク使用率:", "")

        # CPU温度
        self.temp_label = self._create_label_pair("CPU温度:", "")

        # 稼働時間
        self.uptime_label = self._create_label_pair("稼働時間:", "")

    def _create_label_pair(self, title: str, value: str) -> tk.Label:
        """
        ラベルのペア（タイトルと値）を作成（内部用）

        Args:
            title: タイトル文字列
            value: 初期値

        Returns:
            値を表示するラベル
        """
        row_frame = tk.Frame(self.status_frame, bg='black')
        row_frame.pack(anchor='w', pady=5)

        title_label = tk.Label(
            row_frame,
            text=title,
            font=('Arial', 20),
            fg='gray',
            bg='black',
            width=15,
            anchor='w'
        )
        title_label.pack(side='left')

        value_label = tk.Label(
            row_frame,
            text=value,
            font=('Arial', 20),
            fg='white',
            bg='black',
            anchor='w'
        )
        value_label.pack(side='left')

        return value_label

    def _update_status(self) -> None:
        """
        ステータスを更新するメソッド（内部用）
        5秒ごとに呼び出される
        """
        # ホスト名
        hostname = platform.node()
        self.hostname_label.config(text=hostname)

        # IPアドレス
        ip_address = self._get_local_ip()
        self.ip_label.config(text=ip_address)

        # インターネット接続
        internet_status = self._check_internet()
        color = 'green' if internet_status == "接続" else 'red'
        self.internet_label.config(text=internet_status, fg=color)

        # CPU使用率
        cpu_percent = psutil.cpu_percent(interval=1)
        self.cpu_label.config(text=f"{cpu_percent:.1f}%")

        # メモリ使用率
        memory = psutil.virtual_memory()
        memory_text = (
            f"{memory.percent:.1f}% "
            f"({self._format_bytes(memory.used)} / "
            f"{self._format_bytes(memory.total)})"
        )
        self.memory_label.config(text=memory_text)

        # ディスク使用率
        disk = psutil.disk_usage('/')
        disk_text = (
            f"{disk.percent:.1f}% "
            f"({self._format_bytes(disk.used)} / "
            f"{self._format_bytes(disk.total)})"
        )
        self.disk_label.config(text=disk_text)

        # CPU温度
        temp = self._get_cpu_temperature()
        self.temp_label.config(text=temp)

        # 稼働時間
        uptime = self._get_uptime()
        self.uptime_label.config(text=uptime)

        # 5000ミリ秒（5秒）後に再度このメソッドを呼び出す
        self.update_timer_id = self.root.after(5000, self._update_status)

    def _get_local_ip(self) -> str:
        """
        ローカルIPアドレスを取得（内部用）

        Returns:
            IPアドレス文字列
        """
        try:
            # ダミー接続を作ってローカルIPを取得
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except Exception:
            return "取得不可"

    def _check_internet(self) -> str:
        """
        インターネット接続を確認（内部用）
        ping 8.8.8.8 を実行

        Returns:
            接続状態文字列
        """
        try:
            result = subprocess.run(
                ['ping', '-c', '1', '-W', '1', '8.8.8.8'],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=2
            )
            return "接続" if result.returncode == 0 else "切断"
        except Exception:
            return "不明"

    def _get_cpu_temperature(self) -> str:
        """
        CPU温度を取得（内部用）
        psutilで取得可能な場合のみ

        Returns:
            温度文字列
        """
        try:
            temps = psutil.sensors_temperatures()
            if temps:
                # 最初に見つかった温度センサーを使用
                for name, entries in temps.items():
                    if entries:
                        return f"{entries[0].current:.1f}°C"
            return "N/A"
        except Exception:
            return "N/A"

    def _get_uptime(self) -> str:
        """
        システム稼働時間を取得（内部用）

        Returns:
            稼働時間文字列
        """
        try:
            boot_time = datetime.fromtimestamp(psutil.boot_time())
            uptime = datetime.now() - boot_time
            days = uptime.days
            hours, remainder = divmod(uptime.seconds, 3600)
            minutes, seconds = divmod(remainder, 60)

            if days > 0:
                return f"{days}日 {hours}時間{minutes}分"
            elif hours > 0:
                return f"{hours}時間{minutes}分"
            else:
                return f"{minutes}分{seconds}秒"
        except Exception:
            return "取得不可"

    def _format_bytes(self, bytes: int) -> str:
        """
        バイト数を人間が読みやすい形式に変換（内部用）

        Args:
            bytes: バイト数

        Returns:
            フォーマットされた文字列
        """
        value = float(bytes)
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if value < 1024.0:
                return f"{value:.1f}{unit}"
            value /= 1024.0
        return f"{value:.1f}PB"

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
