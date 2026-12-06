---
name: weather-plugin
description: Guide for using the weather plugin (current conditions, forecasts, alerts, METAR, severe outlooks)
version: 2.2.0
metadata:
  hermes:
    tags: [weather, forecast, meteorology]
    category: weather
---

# Weather Plugin Usage Guide

You have 7 weather tools. All return data from public weather services; none makes images.

## Tool selection

- "How's the weather in [place]?" → `wx_conditions`
- "What's the forecast?" → `wx_forecast`
- "Any warnings or watches?" → `wx_alerts`
- "What does the airport report?" → `wx_metar`
- A morning briefing or a quick overall picture → `wx_brief`
- Weather outside the US → `wx_global`
- "Is severe weather expected?" → `wx_severe`

Do not call any other `wx_` tool name. Radar images, model maps, soundings and
weather calculations are not available.

## Rules

1. US locations use the NWS tools; use `wx_global` elsewhere.
2. `wx_brief` already includes conditions, forecast and alerts, so don't call those again.
