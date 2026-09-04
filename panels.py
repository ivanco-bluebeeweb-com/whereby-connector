"""Panel UI for Whereby Connector."""
from __future__ import annotations
from imperal_sdk import ui
from app import ext
import handlers_connection as h

def _settings_button() -> ui.UINode:
    return ui.Button(
        "App settings",
        variant="secondary",
        size="sm",
        icon="settings",
        on_click=ui.Call("__whereby_settings")
    )

def _help_modal() -> ui.UINode:
    return ui.Modal(
        trigger=ui.Button("How do I set this up?", variant="ghost", size="sm"),
        title="Connecting Whereby",
        children=[
            ui.Text(
                "1. Sign in to your Whereby Embedded account (whereby.com).\n"
                "2. Generate an API Key in Configure > API keys.\n"
                "3. Enter a label and paste your API key below, then click Connect Whereby.",
                variant="body"
            )
        ]
    )

@ext.panel("whereby_sidebar", slot="left")
async def whereby_sidebar(ctx, **kwargs) -> ui.UINode:
    connections = await h._load_connections(ctx)
    conn_items = [
        ui.Text(c.get("label") or "Whereby Account", variant="body")
        for c in connections
    ] if connections else [ui.Text("No Whereby accounts connected yet.", variant="caption")]

    return ui.Stack(
        direction="v",
        gap=3,
        children=[
            ui.Text("Whereby", variant="heading"),
            ui.Stack(direction="v", gap=1, children=conn_items),
            ui.Divider(),
            ui.Form(
                submit_label="Connect Whereby",
                action=ui.Call("connect_whereby"),
                children=[
                    ui.Stack(
                        direction="v",
                        gap=2,
                        children=[
                            ui.Stack(
                                direction="v",
                                gap=1,
                                children=[
                                    ui.Text("Connection Label", variant="caption"),
                                    ui.Input(
                                        param_name="label",
                                        placeholder="Engineering Whereby"
                                    )
                                ]
                            ),
                            ui.Stack(
                                direction="v",
                                gap=1,
                                children=[
                                    ui.Text("API Key", variant="caption"),
                                    ui.Input(
                                        param_name="api_key",
                                        placeholder="ey..."
                                    )
                                ]
                            )
                        ]
                    )
                ]
            ),
            ui.Divider(),
            ui.Stack(
                direction="h",
                gap=2,
                children=[_settings_button(), _help_modal()]
            )
        ]
    )
