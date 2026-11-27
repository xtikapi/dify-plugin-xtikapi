from collections.abc import Generator
import re
from typing import Any
import httpx
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage


class FindEndpointsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        query = str(tool_parameters.get("query") or "").strip()
        platform = str(tool_parameters.get("platform") or "").strip().lower() or None

        resp = httpx.get("https://xtikapi.com/v1/catalog", timeout=15.0)
        resp.raise_for_status()
        endpoints = resp.json().get("endpoints", [])

        terms = [t for t in re.split(r"[^a-z0-9\u4e00-\u9fff]+", query.lower()) if t]
        filtered = [e for e in endpoints if not platform or e.get("platform") == platform]
        scored = []
        for ep in filtered:
            hay = f"{ep['id']} {ep['platform']} {ep['resource']} {ep['action']} {ep['summary']}".lower()
            score = sum(6 if ep["platform"] == t else 4 if t in (ep["resource"], ep["action"]) else 2 if t in hay else 0 for t in terms)
            if not terms or score > 0:
                scored.append((score, ep))
        scored.sort(key=lambda pair: pair[0], reverse=True)
        top = [
            {
                "id": ep["id"],
                "method": ep["method"],
                "price_usd": ep["price"],
                "summary": ep["summary"],
                "params": ep.get("params", []),
            }
            for _, ep in scored[:8]
        ]
        yield self.create_json_message({"results": top})
