#!/usr/bin/env python3
"""AlphaPulse - Lightweight CLI watchdog for local Ollama AI nodes and HTTP services."""

import argparse
import json
import time
import urllib.error
import urllib.request

__version__ = "1.0.0"


def probe_http(url: str, timeout: float = 4.0) -> dict:
    start = time.perf_counter()
    try:
        req = urllib.request.Request(url, method="GET")
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            ms = round((time.perf_counter() - start) * 1000, 1)
            return {"url": url, "ok": 200 <= resp.status < 400, "status": resp.status, "latency_ms": ms}
    except urllib.error.HTTPError as err:
        ms = round((time.perf_counter() - start) * 1000, 1)
        return {"url": url, "ok": False, "status": err.code, "latency_ms": ms}
    except Exception as err:
        return {"url": url, "ok": False, "error": str(err)}


def probe_ollama(base_url: str, timeout: float = 4.0) -> dict:
    base = base_url.rstrip("/")
    res = probe_http(f"{base}/api/tags", timeout=timeout)
    if not res["ok"]:
        return {"ollama": base, **res, "models": []}
    try:
        with urllib.request.urlopen(f"{base}/api/tags", timeout=timeout) as r:
            data = json.loads(r.read().decode("utf-8"))
        models = [m.get("name") for m in data.get("models", [])]
        return {"ollama": base, "ok": True, "latency_ms": res["latency_ms"], "models": models}
    except Exception as err:
        return {"ollama": base, "ok": False, "error": str(err), "models": []}


def main() -> None:
    parser = argparse.ArgumentParser(description="AlphaPulse - Local AI & Service Watchdog")
    parser.add_argument("--version", action="version", version=f"AlphaPulse {__version__}")
    parser.add_argument("--ollama", action="append", default=[], help="Ollama base URL")
    parser.add_argument("--check", action="append", default=[], help="HTTP URL to probe")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    report = {
        "ollama": [probe_ollama(u) for u in args.ollama],
        "services": [probe_http(u) for u in args.check],
    }
    if args.json:
        print(json.dumps(report, indent=2))
        return
    for o in report["ollama"]:
        print(f"[OLLAMA] {o['ollama']} -> {'UP' if o['ok'] else 'DOWN'} | models={len(o.get('models', []))}")
    for s in report["services"]:
        print(f"[HTTP]   {s['url']} -> {'UP' if s['ok'] else 'DOWN'} ({s.get('status', s.get('error'))})")


if __name__ == "__main__":
    main()
