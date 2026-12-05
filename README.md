# XTikAPI — Dify Tool Plugin

Official Dify tool plugin for [XTikAPI](https://xtikapi.com) — give your Dify Agents, Chatflows, and Workflows live access to **19 social media platforms** (**229 normalized endpoints**): Douyin, Xiaohongshu (RedNote), WeChat Official Accounts, WeChat Channels, Kuaishou, Bilibili, Weibo, Zhihu, Xingtu, Pugongying, TikTok, YouTube, Instagram, X (Twitter), Reddit, Threads, Telegram, and LinkedIn.

- **Source repository**: [https://github.com/xtikapi/dify-plugin-xtikapi](https://github.com/xtikapi/dify-plugin-xtikapi)
- **Documentation**: [https://xtikapi.com/docs](https://xtikapi.com/docs)
- **Hosted MCP Server**: `https://xtikapi.com/v1/mcp` (Official MCP Registry: `io.github.xtikapi/mcp`)

## Tools Included

1. **`find_endpoints` (Free)** — Search all 229 endpoints in English or Chinese to inspect endpoint IDs, required parameters, and exact USD per-call pricing.
2. **`call_endpoint` ($0.002–$0.04/call)** — Execute any endpoint by ID with optional `max_price_usd` (`X-Max-Price`) spend guard. Upstream errors and timeouts are never charged.

## Setup & Credentials

1. Sign up and create an API key (free starter credits included, no credit card required) at [https://xtikapi.com/settings/apikeys](https://xtikapi.com/settings/apikeys).
2. Install this plugin from the Dify Marketplace (or package locally with `dify plugin package .`).
3. Open the plugin configuration in Dify and enter your **XTikAPI API Key** (`dk_...`) under credentials. Saving checks reachability against `https://xtikapi.com/v1/status` (free).

## Usage Examples

- **Discover endpoints in an Agent or Workflow**: Call `find_endpoints` with `query: "tiktok video search"` (or `"douyin comments"`, optional `platform: "tiktok"`) to obtain the exact `endpoint_id`, parameters, and price.
- **Fetch normalized JSON data**: Call `call_endpoint` with:
  - `endpoint_id`: `"tiktok.videos.search"`
  - `params_json`: `{"keyword": "ai agents"}`
  - `max_price_usd`: `0.05` (optional safety cap)

## Connection Requirements

- Outbound HTTPS (TLS, port 443) access to `https://xtikapi.com/v1/*` (`xtikapi.com`).
- No local browser, proxy, or social media account cookies are required. All requests are authenticated via `Authorization: Bearer <API_KEY>` over HTTPS.

## Pricing

- Free starter credits upon signup (no credit card required).
- Pay per call ($0.002–$0.04), credits never expire, and failed calls or timeouts are never charged.

## License

MIT © [XTikAPI](https://xtikapi.com)
