"""Whereby API v1 client implementation."""
from __future__ import annotations
import httpx
from typing import Any, Dict, List, Optional

class WherebyClient:
    def __init__(self, api_key: str):
        self.base_url = "https://api.whereby.dev/v1"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

    async def create_meeting(self, end_date: str, is_locked: bool = False, room_mode: str = "normal", room_name_prefix: Optional[str] = None, fields: Optional[List[str]] = None) -> Dict[str, Any]:
        payload: Dict[str, Any] = {
            "endDate": end_date,
            "isLocked": is_locked,
            "roomMode": room_mode,
            "fields": fields or ["hostRoomUrl"]
        }
        if room_name_prefix:
            payload["roomNamePrefix"] = room_name_prefix
        async with httpx.AsyncClient() as client:
            res = await client.post(f"{self.base_url}/meetings", headers=self.headers, json=payload, timeout=15.0)
            res.raise_for_status()
            return res.json()

    async def get_meeting(self, meeting_id: str, fields: Optional[List[str]] = None) -> Dict[str, Any]:
        params = {}
        if fields:
            params["fields"] = ",".join(fields)
        async with httpx.AsyncClient() as client:
            res = await client.get(f"{self.base_url}/meetings/{meeting_id}", headers=self.headers, params=params, timeout=15.0)
            res.raise_for_status()
            return res.json()

    async def delete_meeting(self, meeting_id: str) -> None:
        async with httpx.AsyncClient() as client:
            res = await client.delete(f"{self.base_url}/meetings/{meeting_id}", headers=self.headers, timeout=15.0)
            res.raise_for_status()
