# EvoLink Model Router Examples

OpenAI-compatible and agent-tool examples for routing text, coding, and reasoning workloads through EvoLink.

## EvoLink Quick Start

<p align="center">
  <a href="https://evolink.ai/models?utm_source=github&utm_medium=readme&utm_campaign=evolink-model-router-examples"><strong>Model Page</strong></a> &nbsp;·&nbsp;
  <a href="https://docs.evolink.ai?utm_source=github&utm_medium=readme&utm_campaign=evolink-model-router-examples"><strong>Docs</strong></a> &nbsp;·&nbsp;
  <a href="https://evolink.ai/signup?utm_source=github&utm_medium=readme&utm_campaign=evolink-model-router-examples"><strong>API Key</strong></a> &nbsp;·&nbsp;
  <a href="https://github.com/EvoLinkAI/openclaw-models-list"><strong>Model List</strong></a> &nbsp;·&nbsp;
  <a href="https://github.com/EvoLinkAI/awesome-claude-fable-5"><strong></strong></a>
</p>

```bash
export EVOLINK_API_KEY="your_key_here"

curl --request POST \
  --url https://direct.evolink.ai/v1/chat/completions \
  --header "Authorization: Bearer ${EVOLINK_API_KEY}" \
  --header 'Content-Type: application/json' \
  --data '{
    "model": "gpt-5.4",
    "messages": [
      {
        "role": "user",
        "content": "Write a concise migration checklist for moving an OpenAI app to EvoLink."
      }
    ]
  }'
```

## Router Targets

| Use case | Good default | Alternative |
|---|---|---|
| Coding agent planning | Claude Fable 5 | GPT-5.5, DeepSeek V4 |
| Cheap implementation loops | DeepSeek V4 | MiniMax-M3, Gemini Flash |
| Long-context review | Claude Fable 5 | Claude Opus, Gemini Pro |
| Fast product copy or summaries | Gemini Flash | MiniMax-M3 |
| OpenAI-compatible migration | GPT-5.x family | DeepSeek, Doubao |

## OpenAI-compatible Clients

Use `https://direct.evolink.ai/v1` as the base URL for OpenAI-compatible clients.

```bash
export OPENAI_API_KEY="${EVOLINK_API_KEY}"
export OPENAI_BASE_URL="https://direct.evolink.ai/v1"
```

Examples:

- [Python OpenAI-compatible chat](examples/python/chat.py)
- [Node.js OpenAI-compatible chat](examples/node/chat.mjs)
- [OpenClaw provider config](examples/openclaw/models.json)

## Agent Integrations

| Tool | Setup |
|---|---|
| OpenClaw | Import `examples/openclaw/models.json`, then run `openclaw models set openai/gpt-5.4` |
| Cursor | Set the OpenAI-compatible base URL to `https://direct.evolink.ai/v1` and use your EvoLink API key |
| Claude Code | Use EvoLink Anthropic-compatible models through `https://direct.evolink.ai` where supported |
| Codex-style agents | Prefer OpenAI-compatible models for implementation loops and Fable/Claude models for planning/review |

## Related EvoLink GitHub Repos

- [openclaw-models-list](https://github.com/EvoLinkAI/openclaw-models-list)
- [awesome-claude-fable-5](https://github.com/EvoLinkAI/awesome-claude-fable-5)
- [awesome-openclaw-usecases-moltbook](https://github.com/EvoLinkAI/awesome-openclaw-usecases-moltbook)
- [evolink-media-mcp](https://github.com/EvoLinkAI/evolink-media-mcp)
