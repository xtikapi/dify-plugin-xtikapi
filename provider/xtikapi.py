from typing import Any
import httpx
from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError


class XTikAPIProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = (credentials.get("api_key") or "").strip()
        if not api_key:
            raise ToolProviderCredentialValidationError("XTikAPI API key is required.")
        try:
            resp = httpx.get("https://xtikapi.com/v1/status", timeout=10.0)
            resp.raise_for_status()
        except Exception as exc:
            raise ToolProviderCredentialValidationError(f"Could not reach XTikAPI gateway: {exc}") from exc
