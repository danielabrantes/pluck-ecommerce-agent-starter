#!/usr/bin/env python3
"""Score ecommerce video hooks with Pluck's public free preview endpoint."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


API_URL = "https://plucklive.com/api/tools/score-hook"


def score_hook(product_title: str, hook: str, timeout: float) -> dict:
    body = json.dumps({"productTitle": product_title, "hook": hook}).encode("utf-8")
    request = Request(
        API_URL,
        data=body,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "pluck-ecommerce-agent-starter/1.0",
        },
        method="POST",
    )
    with urlopen(request, timeout=timeout) as response:
        return json.load(response)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("examples/hooks.json"),
        help="JSON file with productTitle and a hooks array",
    )
    parser.add_argument("--timeout", type=float, default=20.0)
    args = parser.parse_args()

    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        product_title = payload["productTitle"]
        hooks = payload["hooks"]
        if not isinstance(product_title, str) or not product_title.strip():
            raise ValueError("productTitle must be a non-empty string")
        if not isinstance(hooks, list) or not hooks or not all(
            isinstance(hook, str) and hook.strip() for hook in hooks
        ):
            raise ValueError("hooks must be a non-empty list of non-empty strings")

        for hook in hooks:
            result = score_hook(product_title.strip(), hook.strip(), args.timeout)
            print(
                json.dumps(
                    {"productTitle": product_title.strip(), "hook": hook.strip(), "result": result},
                    ensure_ascii=False,
                    separators=(",", ":"),
                )
            )
    except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError) as error:
        print(f"Input error: {error}", file=sys.stderr)
        return 2
    except HTTPError as error:
        detail = error.read().decode("utf-8", errors="replace")
        print(f"Pluck returned HTTP {error.code}: {detail}", file=sys.stderr)
        return 1
    except URLError as error:
        print(f"Could not reach Pluck: {error.reason}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
