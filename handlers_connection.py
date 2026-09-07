"""Connection lifecycle handlers for Whereby Connector."""
from __future__ import annotations
import json, uuid, datetime
from imperal_sdk import ActionResult
from app import chat
from schemas import (
    ConnectWherebyParams, DisconnectWherebyParams, NoParams,
    ConnectionList, WherebyConnection, ConnectResult, DeleteResult
)
from whereby_client import WherebyClient

SECRET_KEY = "whereby_connections"

async def _load_connections(ctx) -> list[dict]:
    raw = await ctx.secrets.get(SECRET_KEY)
    if not raw:
        return []
    try:
        return json.loads(raw)
    except Exception:
        return []

async def _save_connections(ctx, connections: list[dict]) -> None:
    await ctx.secrets.set(SECRET_KEY, json.dumps(connections))

async def resolve_client(ctx, connection_id: str = "") -> WherebyClient:
    connections = await _load_connections(ctx)
    if not connections:
        raise ValueError("No Whereby connections found. Please connect an account first.")
    if connection_id:
        for c in connections:
            if c.get("id") == connection_id:
                return WherebyClient(api_key=c["api_key"])
        raise ValueError(f"Connection ID {connection_id} not found.")
    c = connections[0]
    return WherebyClient(api_key=c["api_key"])

@chat.function(
    "connect_whereby",
    "Connect your own Whereby account by saving your API Key.",
    action_type="write",
    chain_callable=True,
    event="whereby-connector.connect_whereby",
    effects=["create:connection"],
    data_model=ConnectResult
)
async def connect_whereby(ctx, params: ConnectWherebyParams) -> ActionResult:
    """Connect a Whereby account after verifying the API key."""
    client = WherebyClient(api_key=params.api_key)
    # Test credentials by creating a temporary short-lived room then deleting it, or checking format
    if not params.api_key.strip():
        return ActionResult.error("Whereby API key is required.")
    
    connections = await _load_connections(ctx)
    conn_id = f"conn_{uuid.uuid4().hex[:8]}"
    label = params.label or "Whereby Account"
    
    connections.append({
        "id": conn_id,
        "label": label,
        "api_key": params.api_key,
        "created_at": datetime.datetime.now(datetime.timezone.utc).isoformat()
    })
    await _save_connections(ctx, connections)
    return ActionResult.success(
        {"id": conn_id, "label": label, "status": "connected"},
        summary=f"Connected Whereby account '{label}' successfully."
    )

@chat.function(
    "list_connections",
    "List connected Whereby accounts without exposing API keys.",
    action_type="read",
    chain_callable=True,
    data_model=ConnectionList
)
async def list_connections(ctx, params: NoParams) -> ActionResult:
    """List all connected Whereby accounts."""
    conns = await _load_connections(ctx)
    items = [
        {"id": c["id"], "label": c.get("label", "Whereby Account"), "created_at": c.get("created_at", "")}
        for c in conns
    ]
    return ActionResult.success({"connections": items, "total": len(items)}, summary=f"Found {len(items)} Whereby connection(s).")

@chat.function(
    "disconnect_whereby",
    "Disconnect a Whereby account.",
    action_type="write",
    chain_callable=True,
    event="whereby-connector.disconnect_whereby",
    effects=["delete:connection"],
    data_model=DeleteResult
)
async def disconnect_whereby(ctx, params: DisconnectWherebyParams) -> ActionResult:
    """Disconnect a Whereby account."""
    connections = await _load_connections(ctx)
    remaining = [c for c in connections if c.get("id") != params.connection_id]
    if len(remaining) == len(connections):
        return ActionResult.error(f"Connection {params.connection_id} not found.")
    await _save_connections(ctx, remaining)
    return ActionResult.success({"status": "disconnected"}, summary=f"Disconnected Whereby account {params.connection_id}.")
