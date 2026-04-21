#!/usr/bin/env python3
"""Webhook Router - Receive, filter, forward, log."""
import json, re, sys, urllib.request

class WebhookRouter:
    def __init__(self, rules=None):
        self.rules = rules or []
        self.log = []
    
    def add_rule(self, name, filter_fn, target_url, method='POST'):
        self.rules.append({'name': name, 'filter': filter_fn, 'target': target_url, 'method': method})
    
    def route(self, payload):
        """Process incoming webhook payload."""
        matched = False
        for rule in self.rules:
            if rule['filter'](payload):
                matched = True
                self._forward(rule, payload)
        
        self.log.append({
            'payload_preview': str(payload)[:200],
            'matched': matched,
            'timestamp': self._now()
        })
        return matched
    
    def _forward(self, rule, payload):
        try:
            data = json.dumps(payload).encode('utf-8')
            req = urllib.request.Request(
                rule['target'],
                data=data,
                headers={'Content-Type': 'application/json'},
                method=rule['method']
            )
            urllib.request.urlopen(req, timeout=10)
        except Exception as e:
            self.log.append({'error': str(e), 'rule': rule['name']})
    
    def _now(self):
        from datetime import datetime
        return datetime.now().isoformat()
    
    def filter_by_event(self, event_type):
        return lambda p: p.get('event') == event_type
    
    def filter_by_source(self, source):
        return lambda p: p.get('source') == source

def main():
    if len(sys.argv) < 2:
        print("Usage: echo '{\"event\":\"push\"}' | python webhook_router.py")
        return
    payload = json.loads(sys.argv[1])
    router = WebhookRouter()
    router.add_rule('github-push', router.filter_by_event('push'), 'https://example.com/hook')
    result = router.route(payload)
    print(json.dumps({'matched': result, 'log': router.log}, indent=2))

if __name__ == '__main__': main()
