#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
HostStatusScreenのテスト
"""

import re
import sys
from pathlib import Path

# srcディレクトリをパスに追加
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

import tkinter as tk  # noqa: E402
from host_status_screen import HostStatusScreen  # noqa: E402


def test_host_status_screen_instantiation():
    """HostStatusScreenが正常にインスタンス化できる"""
    root = tk.Tk()
    screen = HostStatusScreen(root)

    assert screen is not None
    assert isinstance(screen, HostStatusScreen)

    screen.cleanup()
    root.destroy()


def test_host_status_screen_has_cleanup():
    """HostStatusScreenがcleanup()メソッドを持つ"""
    root = tk.Tk()
    screen = HostStatusScreen(root)

    assert hasattr(screen, 'cleanup')
    assert callable(screen.cleanup)

    screen.cleanup()
    root.destroy()


def test_host_status_screen_protocol_compliance():
    """HostStatusScreenがScreen Protocolに準拠している"""
    root = tk.Tk()
    screen = HostStatusScreen(root)

    # 必須属性・メソッドの確認
    assert hasattr(screen, 'root')
    assert hasattr(screen, '__init__')
    assert hasattr(screen, 'cleanup')
    assert screen.root == root

    screen.cleanup()
    root.destroy()


def test_host_status_screen_displays_hostname():
    """ホスト名が表示される"""
    root = tk.Tk()
    screen = HostStatusScreen(root)

    # hostname_labelのテキストを取得
    hostname_text = screen.hostname_label.cget('text')

    # 空でないことを確認
    assert hostname_text != "", "ホスト名が空です"
    assert len(hostname_text) > 0, "ホスト名の長さが0です"

    screen.cleanup()
    root.destroy()


def test_host_status_screen_displays_ip():
    """IPアドレスが表示される"""
    root = tk.Tk()
    screen = HostStatusScreen(root)

    # ip_labelのテキストを取得
    ip_text = screen.ip_label.cget('text')

    # IPアドレス形式または「取得不可」であることを確認
    is_valid_ip = re.match(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', ip_text)
    is_unavailable = ip_text == "取得不可"

    assert is_valid_ip or is_unavailable, \
        f"IPアドレスが正しい形式ではありません: {ip_text}"

    screen.cleanup()
    root.destroy()


def test_host_status_screen_displays_internet_status():
    """インターネット接続状態が表示される"""
    root = tk.Tk()
    screen = HostStatusScreen(root)

    # internet_labelのテキストを取得
    internet_text = screen.internet_label.cget('text')

    # 「接続」「切断」「不明」のいずれかであることを確認
    valid_statuses = ['接続', '切断', '不明']
    assert internet_text in valid_statuses, \
        f"インターネット接続状態が不正です: {internet_text}"

    screen.cleanup()
    root.destroy()


def test_host_status_screen_displays_cpu():
    """CPU使用率が表示される"""
    root = tk.Tk()
    screen = HostStatusScreen(root)

    # cpu_labelのテキストを取得
    cpu_text = screen.cpu_label.cget('text')

    # XX.X% 形式であることを確認
    assert re.match(r'\d+\.\d+%', cpu_text), \
        f"CPU使用率が正しい形式ではありません: {cpu_text}"

    screen.cleanup()
    root.destroy()


def test_host_status_screen_displays_memory():
    """メモリ使用率が表示される"""
    root = tk.Tk()
    screen = HostStatusScreen(root)

    # memory_labelのテキストを取得
    memory_text = screen.memory_label.cget('text')

    # パーセンテージとバイト数を含むことを確認
    assert '%' in memory_text, \
        f"メモリ使用率にパーセンテージが含まれていません: {memory_text}"
    assert re.search(r'\d+\.\d+[KMGT]?B', memory_text), \
        f"メモリ使用率にバイト数が含まれていません: {memory_text}"

    screen.cleanup()
    root.destroy()


def test_host_status_screen_displays_disk():
    """ディスク使用率が表示される"""
    root = tk.Tk()
    screen = HostStatusScreen(root)

    # disk_labelのテキストを取得
    disk_text = screen.disk_label.cget('text')

    # パーセンテージとバイト数を含むことを確認
    assert '%' in disk_text, \
        f"ディスク使用率にパーセンテージが含まれていません: {disk_text}"
    assert re.search(r'\d+\.\d+[KMGT]?B', disk_text), \
        f"ディスク使用率にバイト数が含まれていません: {disk_text}"

    screen.cleanup()
    root.destroy()


def test_host_status_screen_displays_uptime():
    """稼働時間が表示される"""
    root = tk.Tk()
    screen = HostStatusScreen(root)

    # uptime_labelのテキストを取得
    uptime_text = screen.uptime_label.cget('text')

    # 空でないことを確認（形式は様々なので内容のみチェック）
    assert uptime_text != "", "稼働時間が空です"
    assert len(uptime_text) > 0, "稼働時間の長さが0です"
    # 「取得不可」でないことを確認（正常に取得できている）
    # または「取得不可」でもOK（エラーハンドリングが動作）
    assert (uptime_text == "取得不可" or
            re.search(r'[日時間分秒]', uptime_text)), \
        f"稼働時間が正しい形式ではありません: {uptime_text}"

    screen.cleanup()
    root.destroy()


def test_host_status_screen_displays_temperature():
    """CPU温度が表示される（取得可能な場合）"""
    root = tk.Tk()
    screen = HostStatusScreen(root)

    # temp_labelのテキストを取得
    temp_text = screen.temp_label.cget('text')

    # 「N/A」または温度形式（XX.X°C）であることを確認
    is_na = temp_text == "N/A"
    is_temp = re.match(r'\d+\.\d+°C', temp_text)

    assert is_na or is_temp, \
        f"CPU温度が正しい形式ではありません: {temp_text}"

    screen.cleanup()
    root.destroy()


def test_host_status_screen_has_required_widgets():
    """必要なウィジェットが存在する"""
    root = tk.Tk()
    screen = HostStatusScreen(root)

    # 必須ウィジェットの確認
    required_labels = [
        'hostname_label',
        'ip_label',
        'internet_label',
        'cpu_label',
        'memory_label',
        'disk_label',
        'temp_label',
        'uptime_label'
    ]

    for label_name in required_labels:
        assert hasattr(screen, label_name), \
            f"必須ウィジェット {label_name} が存在しません"
        label = getattr(screen, label_name)
        assert isinstance(label, tk.Label), \
            f"{label_name} がLabelインスタンスではありません"

    screen.cleanup()
    root.destroy()


def test_host_status_screen_cleanup_cancels_timer():
    """cleanup()がタイマーをキャンセルする"""
    root = tk.Tk()
    screen = HostStatusScreen(root)

    # タイマーIDが設定されていることを確認
    assert screen.update_timer_id is not None

    # cleanupを呼び出す
    screen.cleanup()

    # タイマーIDがNoneになることを確認
    assert screen.update_timer_id is None

    root.destroy()
