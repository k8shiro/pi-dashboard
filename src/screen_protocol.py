#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
画面クラスのProtocol定義
すべての画面クラスが実装すべきインターフェースを定義する
"""

from typing import Protocol
import tkinter as tk


class Screen(Protocol):
    """
    画面クラスが実装すべきインターフェース

    このProtocolに準拠することで、型チェッカーが
    画面クラスの実装を検証できる（継承は不要）
    """

    root: tk.Tk  # Tkinterのルートウィンドウ

    def __init__(self, root: tk.Tk) -> None:
        """
        画面の初期化

        Args:
            root: Tkinterのルートウィンドウ
        """
        ...

    def cleanup(self) -> None:
        """
        画面のクリーンアップ処理
        画面切り替え時に呼び出される

        タイマーのキャンセル、ウィジェットの破棄など、
        リソースの解放を行う
        """
        ...
