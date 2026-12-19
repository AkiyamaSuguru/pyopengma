# SPDX-FileCopyrightText: 2026 Jay Ma
# SPDX-License-Identifier: AGPL-3.0-only
"""使用须知（免责声明）：启动时弹出，也可以点启动器和工作区右上角的“使用须知”再看。"""
from __future__ import annotations

import flet as ft

from .. import theme as th
from ..strings import S
from . import widgets as w
from .dialogs import close, show


def disclaimer_paragraphs() -> list[str]:
    """
    使用须知的正文，按段落顺序排列。

    Returns
    -------
    list of str
        开源许可、不做保证、请自行核对结果三段文字（按当前界面语言）。
    """
    return [S.DISCLAIMER_OPEN_SOURCE, S.DISCLAIMER_NO_WARRANTY, S.DISCLAIMER_CHECK]


def build_disclaimer(app, startup: bool = False) -> ft.AlertDialog:
    """
    构建使用须知（免责声明）对话框。

    对话框是模态的，必须点“我已了解”才能关闭。勾选“启动时不再显示”后，设置中的
    hide_disclaimer 变为 True，以后启动时不再自动弹出，但随时可以点“使用须知”按钮再看。

    Parameters
    ----------
    app : GMA.UI.app.App
        应用对象，用到它的 p（配色）、settings（设置）和 save_settings()。
    startup : bool, optional
        是否是启动时自动弹出，默认 False（用户手动点开）。只影响按钮文字：启动时是
        “我已了解，开始使用”，手动点开时是“我已了解”。

    Returns
    -------
    flet.AlertDialog
        构建好的对话框，尚未显示。
    """
    p = app.p
    dont_show = ft.Checkbox(label=S.DISCLAIMER_DONT_SHOW, value=app.settings.hide_disclaimer)

    def accept(e) -> None:
        close(box)
        hidden = bool(dont_show.value)
        if hidden != app.settings.hide_disclaimer:
            app.settings.hide_disclaimer = hidden
            app.save_settings()

    content = ft.Column(
        [w.text(paragraph, p, th.SIZE_BODY) for paragraph in disclaimer_paragraphs()]
        + [w.faint(S.LICENSE, p), dont_show],
        spacing=12, tight=True, scroll=ft.ScrollMode.AUTO)
    box = ft.AlertDialog(
        modal=True, bgcolor=p.panel, shape=ft.RoundedRectangleBorder(radius=th.RADIUS_PANEL),
        icon=ft.Icon(ft.Icons.WARNING_AMBER_ROUNDED, color=p.primary, size=30),
        title=ft.Text(S.DISCLAIMER_TITLE, size=16, weight=ft.FontWeight.W_600, color=p.text),
        content=ft.Container(width=480, content=content),
        actions=[ft.FilledButton(S.DISCLAIMER_ACCEPT_STARTUP if startup else S.DISCLAIMER_ACCEPT, on_click=accept)],
        actions_alignment=ft.MainAxisAlignment.END)
    return box


def show_disclaimer(app, startup: bool = False) -> ft.AlertDialog:
    """
    弹出使用须知（免责声明）。

    Parameters
    ----------
    app : GMA.UI.app.App
        应用对象，见 build_disclaimer()；还用到它的 page。
    startup : bool, optional
        是否是启动时自动弹出，默认 False。

    Returns
    -------
    flet.AlertDialog
        弹出的对话框（主要给测试用）。
    """
    box = build_disclaimer(app, startup)
    show(app.page, box)
    return box
