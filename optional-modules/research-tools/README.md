# Optional Module: Research MCP Helpers (Firecrawl & Supadata)

Optional free-tier MCP connectors for deep web research or video transcript gathering. Not needed for normal coding.

## 1. Firecrawl MCP (High-Stakes Web Scraping)

- **What it solves:** Standard built-in AI web search often skips JS-heavy pages or domains that block basic AI crawlers and returns partial snippets. Firecrawl returns clean full-page Markdown.
- **Free Tier & Quota Guardrail:** ~1,000 free page reads/month — **DO NOT set Firecrawl as your default web search**, or an agent can burn your entire monthly quota in days. Explicitly say *"use Firecrawl"* only for high-stakes lookups requiring exact numbers, pricing, or full page content.

## 2. Supadata MCP (Multi-Platform Video Transcripts)

- **What it solves:** Pulls full timestamped Markdown transcripts from YouTube, TikTok, Instagram, X, and Facebook (~100 free videos/month).
- **Note for Google Antigravity users:** Gemini models natively understand audio and video, and Antigravity's built-in browser can already read YouTube transcripts directly — so you only need Supadata if you want one-command scraping across TikTok/Instagram/X or inside non-Antigravity harnesses.
