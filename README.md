## Tikin Social Media Data API Cookbook

Zero-dependency Python and cURL recipes for fetching structured social media data across **23 platforms** (1,029 unified `POST` JSON endpoints) with **Tikin**.

- **API Catalog & Pricing**: [tikin.net/en/pricing.html](https://tikin.net/en/pricing.html) ([中文](https://tikin.net/pricing.html))
- **Integration Guide**: [tikin.net/en/guide.html](https://tikin.net/en/guide.html) ([中文](https://tikin.net/guide.html))
- **Machine-Readable Index**: [`https://tikin.net/catalog/index.json`](https://tikin.net/catalog/index.json)
- **Remote MCP Integration**: [tikindata/tikin-mcp](https://github.com/tikindata/tikin-mcp)

### Prerequisites

1. Create an API key at [console.tikin.net/keys](https://console.tikin.net/keys).
2. Export your API key locally (never commit real keys):

```bash
export TIKIN_API_KEY="sk-your-key-here"
```

### Unified Request Contract & Billing Guarantees

- **Endpoint pattern**: `POST https://console.tikin.net/api/v1/<endpoint>`
- **Headers**: `Authorization: Bearer $TIKIN_API_KEY` and `Content-Type: application/json`
- **Pricing**: Prepaid pay-as-you-go starting from `$0.001`/call (some discovery utilities are free); HTTP 400 (`invalid_request` / `fetch_failed`), 429, and 5xx responses incur **$0 charge**.

### Recipes

| Script | What It Does |
| --- | --- |
| [`python/search_catalog.py`](python/search_catalog.py) | Query `https://tikin.net/catalog/index.json` locally by platform, keyword, and maximum USD price (no API key needed) |
| [`python/fetch_tiktok_post.py`](python/fetch_tiktok_post.py) | Fetch structured post metadata for a TikTok video via `POST /api/v1/tiktok/app/v3/fetch_one_video` |
| [`python/multi_platform_client.py`](python/multi_platform_client.py) | Reusable zero-dependency Python client wrapper with clean error/retry handling across TikTok, Douyin, RedNote (Xiaohongshu), Instagram, and YouTube |

### Quick cURL Example

```bash
curl -X POST "https://console.tikin.net/api/v1/tiktok/app/v3/fetch_one_video" \
  -H "Authorization: Bearer $TIKIN_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"aweme_id":"7372484719365098283"}'
```

### Popular Platform Guides

- [TikTok API (163 endpoints)](https://tikin.net/en/platforms/tiktok.html)
- [Douyin / 抖音 API (318 endpoints)](https://tikin.net/en/platforms/douyin.html)
- [RedNote / 小红书 API (45 endpoints)](https://tikin.net/en/platforms/xiaohongshu.html)
- [Instagram API (93 endpoints)](https://tikin.net/en/platforms/instagram.html)
- [YouTube API (34 endpoints)](https://tikin.net/en/platforms/youtube.html)
- [X / Twitter API (25 endpoints)](https://tikin.net/en/platforms/twitter.html)
- [Bilibili / 哔哩哔哩 API (88 endpoints)](https://tikin.net/en/platforms/bilibili.html)
- [WeChat MP & Channels API](https://tikin.net/en/platforms/wechat_mp.html)
