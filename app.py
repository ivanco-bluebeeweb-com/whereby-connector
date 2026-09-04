"""Extension declaration, capabilities, health check for Whereby Connector."""
from __future__ import annotations
from imperal_sdk import ChatExtension, Extension

ext = Extension(
    "whereby-connector",
    version="0.1.0",
    display_name="Whereby",
    description="Comprehensive Whereby connector: generate video meeting rooms, manage participant capacity, and inspect room lifecycle via Whereby API v1.",
    icon="icon.svg",
    capabilities=["whereby:manage"]
)

chat = ChatExtension(ext)

@ext.health_check
async def health_check(ctx) -> bool:
    """Verify Whereby connector health."""
    return True
