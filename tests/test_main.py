#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
PiDashboard メインアプリケーションのテスト
起動して画面が一周するまでエラーが出ないことを確認
"""

import sys
from pathlib import Path
import logging

# srcディレクトリをパスに追加
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from main import PiDashboard  # noqa: E402


def test_pi_dashboard_cycles_through_all_screens(caplog):
    """PiDashboardが全画面を一周してエラーが出ない"""
    # ログレベルを設定
    caplog.set_level(logging.INFO)

    # 画面切り替え間隔を200msに設定（テスト用）
    app = PiDashboard(screen_switch_interval=200)

    # 全画面を一周するのに十分な時間後にアプリを終了（500ms）
    # 画面数×切り替え間隔 + 余裕 = 2×200 + 100 = 500ms
    app.root.after(500, app.quit_app)

    # アプリケーションを実行
    app.run()

    # ログから表示された画面のインデックスを取得
    displayed_indices = []
    for record in caplog.records:
        if "Screen displayed" in record.message:
            # "Screen displayed: index=0, class=ClockScreen" から index を抽出
            parts = record.message.split("index=")
            if len(parts) > 1:
                index_str = parts[1].split(",")[0]
                displayed_indices.append(int(index_str))

    # 全ての画面が表示されたことを確認
    assert 0 in displayed_indices, "ClockScreen（index=0）が表示されていません"
    assert 1 in displayed_indices, "HostStatusScreen（index=1）が表示されていません"

    # 少なくとも2画面が表示されたことを確認
    assert len(displayed_indices) >= 2, \
        f"画面が十分に表示されていません: {displayed_indices}"
