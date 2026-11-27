# dify-plugin-xtikapi

Official Dify tool plugin for [XTikAPI](https://xtikapi.com) — give your Dify Agents & Workflows live access to **19 social media platforms** (**229 normalized endpoints**): Douyin, Xiaohongshu (RedNote), WeChat Official Accounts, WeChat Channels, Kuaishou, Bilibili, Weibo, Zhihu, Xingtu, Pugongying, TikTok, YouTube, Instagram, X (Twitter), Reddit, Threads, Telegram, and LinkedIn.

## Tools Included

1. **`find_endpoints` (Free)** — Search all 229 endpoints in English or Chinese to inspect endpoint IDs, parameters, and exact USD prices.
2. **`call_endpoint` ($0.002–$0.04/call)** — Execute any endpoint with optional `max_price_usd` safety guard. Upstream errors and timeouts are never charged.

## Setup

1. Get an API key (includes free trial credit, no card required) at [https://xtikapi.com/settings/apikeys](https://xtikapi.com/settings/apikeys).
2. Install this plugin in Dify (via Dify Marketplace or package with `dify plugin package .`).
3. Configure your `XTikAPI API Key` (`dk_...`) in the plugin credentials.

## License

MIT © [XTikAPI](https://xtikapi.com)
