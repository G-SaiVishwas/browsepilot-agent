# BrowsePilot Agent

AI-powered browser task runner for defined web workflows. BrowsePilot wraps the [browser-use](https://github.com/browser-use/browser-use) library with ready-to-run demo tasks you can execute locally from the CLI or a Streamlit UI.

## Features

- **Google Search** — Search Google and return the top 3 organic result titles
- **Amazon Browse** — Search Amazon, open the first product, and return title + price
- **CLI & Web UI** — Run tasks via `run.py` or a local Streamlit dashboard

## Prerequisites

- Python 3.11+
- [uv](https://github.com/astral-sh/uv) (recommended) or pip
- OpenAI API key

## Setup

```bash
cd gen_ai_viva_proj
uv venv && source .venv/bin/activate
uv pip install -e ".[core,examples]"
playwright install chromium --with-deps
cp .env.example .env
# Edit .env and set OPENAI_API_KEY
```

## Run Tasks

### CLI

```bash
# Google search demo (primary task)
python run.py google

# Amazon browse demo
python run.py amazon

# Visible browser (useful if Google shows CAPTCHA)
python run.py --headed google
```

### Streamlit UI

```bash
uv pip install streamlit
streamlit run web/app.py
```

## Project Structure

```
├── browser_use/       # browser-use library (upstream, unmodified)
├── tasks/
│   ├── config.py      # Shared LLM & browser config
│   ├── google_search.py
│   └── amazon_browse.py
├── web/
│   └── app.py         # Streamlit demo UI
├── run.py             # CLI entry point
├── NOTICE             # MIT attribution
└── .env.example       # Environment template
```

## Troubleshooting

| Issue | Fix |
|-------|-----|
| Missing Chromium | `playwright install chromium --with-deps` |
| Google CAPTCHA | Run with `--headed` or retry |
| API key error | Ensure `.env` has a valid `OPENAI_API_KEY` |
| Task timeout | Increase `max_steps` in the task file |

## License & Attribution

BrowsePilot Agent customization layer is provided as-is. The underlying **browser-use** library is licensed under the [MIT License](https://github.com/browser-use/browser-use/blob/main/LICENSE). See [NOTICE](NOTICE) for full attribution.
