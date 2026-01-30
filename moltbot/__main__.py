#!/usr/bin/env python3
"""Entrypoint for minimal moltbot package."""
import sys


def main(argv=None):
    argv = argv or sys.argv[1:]
    if not argv:
        print("Usage: moltbot gateway")
        return 0

    cmd = argv[0]
    if cmd == "gateway":
        print("moltbot: gateway starting...")
        # 模拟运行逻辑，实际实现可以替换为异步服务器等
        import time
        time.sleep(0.1)
        print("moltbot: gateway stopped")
        return 0

    print(f"Unknown command: {cmd}")
    print("Usage: moltbot gateway")
    return 2


if __name__ == '__main__':
    raise SystemExit(main())
