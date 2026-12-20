# LLM Daily

[![CI](https://github.com/likw99/llm-daily/actions/workflows/ci.yml/badge.svg)](https://github.com/likw99/llm-daily/actions/workflows/ci.yml)
[![Latest release](https://img.shields.io/github/v/release/likw99/llm-daily)](https://github.com/likw99/llm-daily/releases/latest)
[![License MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

**Build your own AI newsletter in English, Simplified Chinese, or both.** Choose the sources,
model and schedule. LLM Daily collects papers from arXiv, trending GitHub projects, models
from Hugging Face and technology news. It writes a linked Markdown digest that you can
read locally, publish as a static site with Atom feeds or deliver by email.

[Read a real issue](docs/issue.md) · [阅读中文版](docs/issue.zh.md) · [Run with one key](#quickstart-with-one-vercel-ai-gateway-key) · [Join Discussions](https://github.com/likw99/llm-daily/discussions)

## Try it without any keys

Install [uv](https://docs.astral.sh/uv/) and Git, then run the offline demo with sample data.

```bash
git clone https://github.com/likw99/llm-daily.git
cd llm-daily
uv sync
uv run llm-daily --dry-run --lang both
```

Open `data/dry-run/site/index.html` to explore both editions. The demo uses a simulated
model and makes no paid calls. For current news, [connect a model](#quickstart-with-one-vercel-ai-gateway-key).

### What a live issue looks like

[![December 20 issue showing AI research highlights and a Chinese edition link](docs/preview.png)](docs/issue.md)

I started sending LLM Daily in March 2025. As the hosted newsletter winds down at the end of
2026, I'm sharing the Python code so you can make your own edition. If you adapt it,
[share what you built or ask a question](https://github.com/likw99/llm-daily/discussions).

## Make it yours with a coding agent

After cloning, try giving your agent this prompt. Replace the topics with your own.

> Run the offline demo first. Show me where the sources and prompts live.
> Adapt the digest to focus on open models and inference costs. Show me
> the changes and tests. Leave my .env file alone and ask before making
> paid requests, publishing anything or setting up a schedule.

## Quickstart with one Vercel AI Gateway key

Install [uv](https://docs.astral.sh/uv/) and run the demo above. Create a local `.env` in the
clone or edit the existing one. Enter your [Gateway](https://vercel.com/ai-gateway) key
after the empty equals sign. Use a dedicated key with a spending limit.

```dotenv
LLMDAILY_PROVIDER=openai
OPENAI_BASE_URL=https://ai-gateway.vercel.sh/v1
OPENAI_API_KEY=
LLMDAILY_MODEL=anthropic/claude-haiku-5.5
LLMDAILY_LANG=en
LLMDAILY_PUBLISHERS=archive
```

```bash
uv run --extra openai llm-daily --check-provider
uv run --extra openai llm-daily --skip-reddit --skip-x --no-publish
uv run llm-daily-site --out site
```

Open `site/index.html`. Both model commands are billable. Source excerpts go to your provider.
Keep private feeds out of the input. Review claims, dates and links before sharing. A second run
on the same day can replace that day's files.

On December 20, 2026, Haiku used 10,006 input and 2,382 output tokens for a two-section issue
(about $0.0022). Replaying three populated feeds with weekend research included cost about
$0.0031 in English and $0.0011 more for Chinese. These estimates use the
[Gateway catalog](https://ai-gateway.vercel.sh/v1/models) at $0.10/$0.50 per million input/output
tokens for short requests. Volume, context tiers and prices can change. Try
`openai/gpt-4.1-nano` or `google/gemini-2.5-flash-lite` for cheaper output. Both passed a short
translation check. Only Haiku was tested on a full issue.

## Direct providers

From the cloned directory, run `cp .env.example .env` once if you do not
already have a local .env file. Edit it locally. Never paste keys into chat.
Set `ANTHROPIC_API_KEY`, or set `OPENAI_API_KEY` and `LLMDAILY_MODEL` for
an OpenAI-compatible provider. Only set `OPENAI_BASE_URL` to a trusted
endpoint for that key. See [provider options](#bring-your-own-key).

The next two commands can incur charges. The first sends a short test prompt
without collecting or publishing. The second generates a local issue without
Reddit or X credentials. For Anthropic you can omit `--extra openai`.

```bash
uv run --extra openai llm-daily --check-provider
uv run --extra openai llm-daily --skip-reddit --skip-x --no-publish
```

The newsletter is written to `data/output/llm_newsletter_<date>.md` and to `archive/YYYY/MM/`.
Raw collector output for the day is saved under `data/output/`.

Useful flags: `--lang en|zh|both`, `--publishers`, `--no-publish`, `--dry-run`, `--provider`,
`--model`, `--skip-<source>` for each source, `--debug`. Run `uv run llm-daily --help` for all of them.

## How it stays honest

An automated newsletter is only useful if you can trust it, so the pipeline enforces a few rules:

- **No data, no section.** If a section's sources returned nothing, the section is left out. The
  model is never asked to fill a gap from its own knowledge.
- **Every item links to its source.** Prompts require one linked, dated bullet per item taken from
  the collected data. A validator then removes any bullet or paragraph without a link.
- **Failures are shown, not hidden.** Each issue ends with a "Sources & method" note listing the
  sources used, sources that were unavailable, sections left out, lines removed, the model and
  the tokens spent. The same facts are saved as JSON next to the issue in `archive/`.
- **Nothing to say, nothing sent.** If no section has content, no issue is published.

## Bring your own key

Only one LLM key is needed. Pick a provider with `LLMDAILY_PROVIDER` or `--provider`.

| Provider | Settings | Notes |
|---|---|---|
| Anthropic (default) | `ANTHROPIC_API_KEY`; optional `LLMDAILY_MODEL` (default `claude-sonnet-5-5`), `LLMDAILY_EFFORT` (default `medium`) | Uses the official SDK with retries and server-side refusal fallbacks. Set `LLMDAILY_FALLBACKS=off` to disable them. |
| OpenRouter | `LLMDAILY_PROVIDER=openai`, `OPENAI_BASE_URL=https://openrouter.ai/api/v1`, `OPENAI_API_KEY`, `LLMDAILY_MODEL` | Any model OpenRouter lists. |
| DeepSeek | `OPENAI_BASE_URL=https://api.deepseek.com`, `LLMDAILY_MODEL=deepseek-chat` | |
| Qwen (DashScope) | `OPENAI_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1`, `LLMDAILY_MODEL=qwen-plus` | |
| Ollama (local) | `OPENAI_BASE_URL=http://localhost:11434/v1`, `OPENAI_API_KEY=ollama`, `LLMDAILY_MODEL=llama3.1` | Free, runs on your machine. |
| OpenAI | `OPENAI_API_KEY`, `LLMDAILY_MODEL` | Leave `OPENAI_BASE_URL` unset. |

The `openai` provider needs the extra: `uv sync --extra openai`. If only `OPENAI_API_KEY` is set,
it is selected automatically.

The run log ends with the number of LLM calls and tokens used, so you can see what a day costs.

## Chinese edition

`--lang both` (or `LLMDAILY_LANG=both`) writes a Simplified Chinese edition next to the English one
with one extra LLM call. If translation fails or changes the URL list, the CLI keeps English locally, skips external delivery and exits with an error. `--lang zh` sends the Chinese edition instead of the English one.

## Where issues go

Choose publishers with `LLMDAILY_PUBLISHERS` (comma separated) or `--publishers`. The default is
`archive`. `--no-publish` keeps only the archive.

| Publisher | Settings | What it does |
|---|---|---|
| `archive` | none | Writes `archive/YYYY/MM/<date>.md`, the Chinese edition and a JSON record of the run. `llm-daily-site` turns the archive into a website with Atom feeds. |
| `kit` | `KIT_API_KEY`; `KIT_STATUS=draft` (default) or `send`; optional `KIT_SEGMENT_ID`, `KIT_TEMPLATE_ID`, `KIT_PUBLIC` | Creates a [Kit](https://kit.com) broadcast. |
| `buttondown` | `BUTTONDOWN_API_KEY`; `NEWSLETTER_STATUS=draft` (default) or `about_to_send` | Creates a Buttondown email. |
| `telegram` | `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` | Posts the Highlights and a link to a channel. |
| `webhook` | `LLMDAILY_WEBHOOK_URL`; optional `LLMDAILY_WEBHOOK_FORMAT` | Posts the Highlights and a link to Discord, Slack, Feishu/Lark (detected from the URL) or any JSON endpoint. |

Set `LLMDAILY_SITE_URL` to the site's public address so emails and posts can link to each issue.

## Data sources

- **Reddit** needs a free "script" app from [reddit.com/prefs/apps](https://www.reddit.com/prefs/apps).
  Put its ID and secret in `REDDIT_CLIENT_ID` and `REDDIT_CLIENT_SECRET`. The redirect URI can be
  `http://localhost:8000`; it is never used.
- **Subreddits and the X list** are configured in [`config/sources.yaml`](config/sources.yaml).
  Point `LLMDAILY_SOURCES` at another file to use your own.
- **GitHub, Hugging Face, Product Hunt** work without keys. `GITHUB_TOKEN`, `HF_TOKEN` and
  `PRODUCTHUNT_API_TOKEN` raise rate limits.
- **X** is off in the default workflow. It needs `uv sync --extra x`, `X_BEARER_TOKEN` and a list ID.


## Run it daily with GitHub Actions

`.github/workflows/daily.yml` runs every day at 02:17 UTC and on demand. Each run commits the new
issue to `archive/`, which also keeps GitHub from pausing the schedule. Public repositories get
GitHub Actions minutes for free.
Until an LLM key secret is set, the workflow finishes without doing anything, so a fresh copy never
fails or sends.

1. Use this repository as a template, or fork it and enable workflows in the Actions tab.
2. Add repository **secrets**: one LLM key (`ANTHROPIC_API_KEY` or `OPENAI_API_KEY`),
   `REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`. Add publisher secrets as needed: `KIT_API_KEY`,
   `BUTTONDOWN_API_KEY`, `TELEGRAM_BOT_TOKEN`, `LLMDAILY_WEBHOOK_URL`. Optional: `HF_TOKEN`,
   `PRODUCTHUNT_API_TOKEN`.
3. Add repository **variables** as needed: `LLMDAILY_PUBLISHERS` (for example `archive,kit,telegram`),
   `LLMDAILY_LANG`, `LLMDAILY_PROVIDER`, `LLMDAILY_MODEL`, `LLMDAILY_EFFORT`, `OPENAI_BASE_URL`,
   `KIT_STATUS`, `TELEGRAM_CHAT_ID`, `LLMDAILY_SITE_URL`.
4. For the website, set **Settings › Pages › Source** to *GitHub Actions* and add the variable
   `LLMDAILY_PAGES=true`. The site is published at `https://<owner>.github.io/<repo>/`.
5. Run the workflow once from the Actions tab. Start with `KIT_STATUS=draft` and check the draft in
   Kit before switching to `send`.

## Customize your brief

Edit `config/sources.yaml` for communities, use the skip flags for entire feeds, and change
section instructions in `llm_daily/generators/newsletter_generator.py`. The Chinese prompt is in
`llm_daily/generators/translator.py`. Use `--lang both` to compare editions. Research can reach
back seven days over weekends. A feed with no linked results may be unavailable or simply quiet.

> Add an inference-cost section using the collected papers. Keep each source URL and date,
> add a fixture and test the empty case. Show me the offline preview before using my key.

## Project layout

```
config/sources.yaml          data source settings
llm_daily/cli.py             entry point (llm-daily / python -m llm_daily)
llm_daily/collectors/        one module per source, all subclass BaseCollector
llm_daily/generators/        section prompts and newsletter assembly
llm_daily/generators/validate.py   removes unsourced lines
llm_daily/llm/               provider layer: anthropic, openai-compatible, offline stub
llm_daily/publishers/        archive, kit, buttondown, telegram, webhook
llm_daily/site.py            static site and Atom feeds (llm-daily-site)
llm_daily/fixtures/          example data for --dry-run
archive/                     one Markdown file per issue, plus a JSON run record
tests/                       offline unit tests
```

## Development

```bash
uv sync --extra dev --extra openai --extra x
uv run pytest -q
uv run ruff check .
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for adding sources or providers.

## References

- [Anthropic API](https://docs.anthropic.com/en/api/) · [Kit API](https://developers.kit.com/) · [Buttondown API](https://docs.buttondown.com/)
- [PRAW](https://praw.readthedocs.io/) · [Reddit Data API terms](https://www.redditinc.com/policies/data-api-terms)
- [arXiv API](https://info.arxiv.org/help/api/index.html) · [X API](https://docs.x.com/x-api/introduction)

## License

MIT
