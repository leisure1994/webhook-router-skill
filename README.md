# Webhook Router Skill

接收任意 Webhook → 条件过滤 → 转发 → 日志记录，自动化中枢。

## 用法

```python
from scripts.webhook_router import WebhookRouter
router = WebhookRouter()
router.add_rule('github', router.filter_by_event('push'), 'https://myapp.com/hook')
router.route(incoming_payload)
```

```bash
echo '{"event":"push","source":"github"}' | python scripts/webhook_router.py
```

## 赞助

- 爱发电: https://ifdian.net/a/leisure1994

## License

MIT
