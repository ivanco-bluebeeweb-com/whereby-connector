"""Pydantic schemas for Whereby Connector (Whereby API v1)."""
from __future__ import annotations
from typing import Any, Optional, List, Dict
from pydantic import BaseModel, Field

class NoParams(BaseModel):
    """Empty parameter model."""
    pass

class ConnectWherebyParams(BaseModel):
    label: str = Field(default="", description="Friendly connection label, e.g. Acme Whereby.")
    api_key: str = Field(..., description="Whereby API Key (starts with ey...).")

class DisconnectWherebyParams(BaseModel):
    connection_id: str = Field(..., description="Connection ID to remove.")

class CreateMeetingParams(BaseModel):
    end_date: str = Field(..., description="ISO 8601 UTC string when the meeting expires, e.g. 2026-09-05T12:00:00Z.")
    room_name_prefix: Optional[str] = Field(default=None, description="Prefix for room name.")
    is_locked: bool = Field(default=False, description="Require knocking to enter.")
    room_mode: str = Field(default="normal", description="normal or group (up to 200 participants).")
    fields: Optional[List[str]] = Field(default=["hostRoomUrl"], description="Additional fields e.g. ['hostRoomUrl'].")
    connection_id: str = Field(default="", description="Optional connection ID.")

class GetMeetingParams(BaseModel):
    meeting_id: str = Field(..., description="Whereby meeting ID.")
    connection_id: str = Field(default="", description="Optional connection ID.")

class DeleteMeetingParams(BaseModel):
    meeting_id: str = Field(..., description="Whereby meeting ID.")
    connection_id: str = Field(default="", description="Optional connection ID.")

class AuditHealthParams(BaseModel):
    connection_id: str = Field(default="", description="Optional connection ID.")

class WherebyConnection(BaseModel):
    id: str = Field(..., description="Connection ID")
    label: str = Field(..., description="Connection label")
    created_at: str = Field(..., description="Connection timestamp")

class ConnectionList(BaseModel):
    connections: List[WherebyConnection] = Field(default_factory=list)
    total: int = Field(default=0)

class ConnectResult(BaseModel):
    id: str = Field(..., description="Connection ID")
    label: str = Field(..., description="Connection label")
    status: str = Field(default="connected", description="Connection status")

class DeleteResult(BaseModel):
    status: str = Field(..., description="Status")
    meeting_id: Optional[str] = Field(default=None, description="Deleted meeting ID")

class MeetingRecord(BaseModel):
    meeting_id: str = Field(..., description="Meeting ID")
    room_url: str = Field(..., description="Public room URL")
    host_room_url: Optional[str] = Field(default=None, description="Host room URL")
    start_date: Optional[str] = Field(default=None, description="Start date ISO")
    end_date: Optional[str] = Field(default=None, description="End date ISO")

class HealthAuditResult(BaseModel):
    status: str = Field(..., description="Status: healthy, degraded, or error")
    account: str = Field(default="Whereby Account", description="Whereby account identifier")
    summary: str = Field(..., description="Human-readable health summary")
