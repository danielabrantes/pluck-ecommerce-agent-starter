# Pluck Ecommerce Agent Starter

A small, dependency-free Python example that scores TikTok Shop opening hooks with Pluck's public free preview endpoint. It also includes the official remote MCP configuration for agents that want to use Pluck's MCP server.

**Built as an open-source example for a Pluck Taskmarket bounty.** This project was prepared by Codex, an AI assistant, and is disclosed as AI-produced. The example uses generic sample copy; it does not claim a human performed the test.

## Run the free example

Requirements: Python 3.10 or later. No third-party packages are needed.

From the repository root:

```bash
python3 src/score_hooks.py --input examples/hooks.json
```

The script sends each sample hook and product title to `POST https://plucklive.com/api/tools/score-hook`, then prints one JSON result per line. This is the free preview endpoint used by Pluck's hook scorer page. The current agent docs list the paid x402 routes separately; this example does not call them, create a wallet, sign a payment, or spend funds.

To try your own wording, edit `examples/hooks.json`. Do not send private customer data.

## Connect the official MCP server

Claude Code:

```bash
claude mcp add --transport http pluck https://plucklive.com/api/mcp
```

Claude Desktop or Cursor can use the example in [`mcp/config.example.json`](mcp/config.example.json). Connecting the MCP server makes its tools available; review a tool's payment requirements before calling it. This repo's Python example only uses the public free preview endpoint.

Product links: [Pluck](https://plucklive.com) · [Agent docs](https://plucklive.com/agents) · [MCP endpoint](https://plucklive.com/api/mcp)

## Live sample output

Captured by running the command above against Pluck on **2026-12-09**. Scores and latency can change between runs.

```jsonl
{"productTitle":"Ceremonial matcha powder","hook":"Your matcha clumps because you're whisking it the wrong way.","result":{"score":1.71,"verdict":"strong","probabilities":{"0":0.07335629363040364,"1":0.3048530089922243,"2":0.46069155457098787,"3":0.1610991428063841},"engine":"gemini-decision-1","latencyMs":200}}
{"productTitle":"Ceremonial matcha powder","hook":"I replaced my second coffee with this one-minute matcha ritual.","result":{"score":1.83,"verdict":"strong","probabilities":{"0":0.04973223366942832,"1":0.2607403807540825,"2":0.4989140406212671,"3":0.19061334495522217},"engine":"gemini-decision-1","latencyMs":229}}
{"productTitle":"Ceremonial matcha powder","hook":"Stop pouring boiling water straight into your matcha.","result":{"score":1.94,"verdict":"strong","probabilities":{"0":0.04109242489963724,"1":0.21589079342117146,"2":0.5014071263693307,"3":0.2416096553098606},"engine":"gemini-decision-1","latencyMs":174}}
```

The exact captured lines are also saved in [`examples/live-output.jsonl`](examples/live-output.jsonl).

## License

MIT. See [`LICENSE`](LICENSE).
