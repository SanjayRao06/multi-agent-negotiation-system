# Small-Batch Manufacturing Matchmaker

A multi-agent system for connecting Indian small businesses with manufacturers willing to accept small-batch orders.

## Problem
Small businesses and startups often need low-quantity manufacturing runs (e.g. 50 custom t-shirts, 100 specialized PCBs), but many suppliers only accept large minimum orders. This system helps identify reliable manufacturers and automates outreach.

## Solution Overview
- `ScraperAgent`: finds candidate manufacturers via web search / marketplace scraping.
- `InterviewAgent`: engages the business owner to capture product specs, quality expectations, delivery timeline, budget, and order volume.
- `NegotiatorAgent`: drafts and sends professional inquiries to manufacturers to find partners willing to accept small quantities.

## Tech Stack
- Python
- LangGraph for agent orchestration and negotiation workflows
- Tavily AI for deep web search and discovery
- OpenAI / other LLM for interview and message generation
- Optional FastAPI for a lightweight frontend or webhook layer

## Project Structure
- `main.py` — orchestration entrypoint
- `agents/` — agent modules
- `requirements.txt` — environment dependencies
- `docs/architecture.md` — architecture and workflow details

## Next Steps
1. Add API credentials for LangGraph, Tavily, and OpenAI in `.env`
2. Implement deep-search integration in `ScraperAgent`
3. Implement business interview flow in `InterviewAgent`
4. Implement outreach/response flow in `NegotiatorAgent`
5. Add real database or file storage for candidate manufacturers and negotiation history

## Notes
This repository is a starting scaffold. The core business value is in tuning the manufacturer discovery signals and the negotiation prompt flow for small-batch acceptance.
