#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
ClockScreenのテスト
"""

import re
import sys
from pathlib import Path

# srcディレクトリをパスに追加
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

import tkinter as tk  # noqa: E402
from clock_screen import ClockScreen  # noqa: E402


def test_clock_screen_instantiation():
    """ClockScreenが正常にインスタンス化できる"""
    root = tk.Tk()
    screen = ClockScreen(root)

    assert screen is not None
    assert isinstance(screen, ClockScreen)

    screen.cleanup()
    root.destroy()


def test_clock_screen_has_cleanup():
    """ClockScreenがcleanup()メソッドを持つ"""
    root = tk.Tk()
    screen = ClockScreen(root)

    assert hasattr(screen, 'cleanup')
    assert callable(screen.cleanup)

    screen.cleanup()
    root.destroy()


def test_clock_screen_protocol_compliance():
    """ClockScreenがScreen Protocolに準拠している"""
    root = tk.Tk()
    screen = ClockScreen(root)

    # 必須属性・メソッドの確認
    assert hasattr(screen, 'root')
    assert hasattr(screen, '__init__')
    assert hasattr(screen, 'cleanup')
    assert screen.root == root

    screen.cleanup()
    root.destroy()


def test_clock_screen_displays_time():
    """時刻がHH:MM:SS形式で表示される"""
    root = tk.Tk()
    screen = ClockScreen(root)

    # time_labelのテキストを取得
    time_text = screen.time_label.cget('text')

    # HH:MM:SS形式かチェック
    assert re.match(r'\d{2}:\d{2}:\d{2}', time_text), \
        f"時刻が正しい形式ではありません: {time_text}"

    screen.cleanup()
    root.destroy()


def test_clock_screen_displays_date():
    """日付がYYYY年MM月DD日形式で表示される"""
    root = tk.Tk()
    screen = ClockScreen(root)

    # date_labelのテキストを取得
    date_text = screen.date_label.cget('text')

    # YYYY年MM月DD日を含むかチェック
    assert re.search(r'\d{4}年\d{2}月\d{2}日', date_text), \
        f"日付が正しい形式ではありません: {date_text}"

    screen.cleanup()
    root.destroy()


def test_clock_screen_displays_weekday():
    """曜日が表示される"""
    root = tk.Tk()
    screen = ClockScreen(root)

    # date_labelのテキストを取得
    date_text = screen.date_label.cget('text')

    # 曜日（月, 火, 水, 木, 金, 土, 日のいずれか）が含まれるかチェック
    weekdays = ['月', '火', '水', '木', '金', '土', '日']
    assert any(day in date_text for day in weekdays), \
        f"曜日が表示されていません: {date_text}"

    screen.cleanup()
    root.destroy()


def test_clock_screen_has_required_widgets():
    """必要なウィジェットが存在する"""
    root = tk.Tk()
    screen = ClockScreen(root)

    # 必須ウィジェットの確認
    assert hasattr(screen, 'time_label')
    assert hasattr(screen, 'date_label')
    assert hasattr(screen, 'main_frame')

    # ウィジェットがLabelインスタンスであることを確認
    assert isinstance(screen.time_label, tk.Label)
    assert isinstance(screen.date_label, tk.Label)
    assert isinstance(screen.main_frame, tk.Frame)

    screen.cleanup()
    root.destroy()


def test_clock_screen_cleanup_cancels_timer():
    """cleanup()がタイマーをキャンセルする"""
    root = tk.Tk()
    screen = ClockScreen(root)

    # タイマーIDが設定されていることを確認
    assert screen.update_timer_id is not None

    # cleanupを呼び出す
    screen.cleanup()

    # タイマーIDがNoneになることを確認
    assert screen.update_timer_id is None

    root.destroy()
