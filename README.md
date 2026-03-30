# openclaw-skills

A collection of agent skills for [OpenClaw](https://openclaw.ai).

## Skills

| Skill | Description |
|-------|-------------|
| agent-browser-clawdbot | Headless browser automation CLI for AI agents |
| ai-compliance | AI compliance analysis (EU AI Act, ISO 42001, NIST AI RMF, GDPR, etc.) |
| data-analyst | Data visualization, report generation, SQL queries, spreadsheet automation |
| excel-xlsx | Create, inspect, and edit Microsoft Excel workbooks |
| goodwill-search | Search ShopGoodwill.com for auction listings |
| isai-story-builder | Build and email ISAI sprint stories using a standard story template |
| legal | Think through legal situations like a lawyer |
| markdown-converter | Convert documents to Markdown using markitdown |
| mermaid-diagrams | Generate architecture and sequence diagrams as PNG files |
| model-audit | Monthly LLM stack audit — compare models against latest benchmarks |
| multi-search-engine | Multi search engine integration with 17 engines |
| news-summary | Fetch news from RSS feeds and create voice summaries |
| openai-image-gen | Batch-generate images via OpenAI Images API |
| openclaw-backup | Backup and restore OpenClaw data |
| self-improving-agent | Captures learnings and errors for continuous improvement |
| skill-vetter | Security-first skill vetting for AI agents |
| stock-market-pro | Yahoo Finance powered stock analysis |

## Installation

Copy any skill folder into your OpenClaw workspace skills directory:

```bash
cp -r <skill-name> ~/.openclaw/workspace/skills/
```

OpenClaw picks up skills automatically from that directory.
