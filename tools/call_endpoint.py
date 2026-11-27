from collections.abc import Generator
import json
from typing import Any
from urllib.parse import quote
import httpx
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage


class CallEndpointTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        endpoint_id = str(tool_parameters.get("endpoint_id") or "").strip()
        raw_params = tool_parameters.get("params_json") or "{}"
        max_price = tool_parameters.get("max_price_usd")

        try:
            params = json.loads(raw_params) if isinstance(raw_params, str) else dict(raw_params)
        except json.JSONDecodeError as exc:
            yield self.create_text_message(f"Invalid params_json: {exc}")
            return

        spec_resp = httpx.get(f"https://xtikapi.com/v1/catalog/{quote(endpoint_id, safe='')}", timeout=15.0)
        if spec_resp.status_code != 200:
            yield self.create_text_message(f"Unknown endpoint '{endpoint_id}'. Use find_endpoints first.")
            return
        spec = spec_resp.json()

        headers = {"Authorization": f"Bearer {api_key}", "Accept": "application/json"}
        if max_price is not None and float(max_price) > 0:
            headers["X-Max-Price"] = str(max_price)

        url = f"https://xtikapi.com{spec['path']}"
        if spec["method"].upper() == "GET":
            res = httpx.get(url, params=params, headers=headers, timeout=30.0)
        else:
            res = httpx.post(url, json=params, headers=headers, timeout=30.0)

        try:
            payload = res.json()
        except Exception:
            payload = {"status": res.status_code, "body": res.text}
        yield self.create_json_message(payload)
