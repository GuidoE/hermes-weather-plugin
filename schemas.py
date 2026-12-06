"""Tool schemas — what the LLM sees when deciding which weather tool to call."""

# =============================================================================
# Tier 1 — Data (Python, NWS API direct)
# =============================================================================

WX_CONDITIONS = {
    "name": "wx_conditions",
    "description": (
        "Current weather conditions for a location — latest observation with "
        "temperature, wind, visibility, sky cover, dewpoint, and pressure. "
        "Use this as the default for 'how's the weather' questions."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "lat": {"type": "number", "description": "Latitude"},
            "lon": {"type": "number", "description": "Longitude"},
        },
        "required": ["lat", "lon"],
    },
}

WX_FORECAST = {
    "name": "wx_forecast",
    "description": (
        "NWS 7-day or hourly forecast for a US location. Returns detailed "
        "periods with temperature, wind, precipitation chance. "
        "Use for 'what's the forecast' or 'will it rain tomorrow' questions."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "lat": {"type": "number", "description": "Latitude"},
            "lon": {"type": "number", "description": "Longitude"},
            "hourly": {
                "type": "boolean",
                "description": "If true, return hourly forecast instead of 7-day",
            },
        },
        "required": ["lat", "lon"],
    },
}

WX_ALERTS = {
    "name": "wx_alerts",
    "description": (
        "Active NWS weather alerts (warnings, watches, advisories) for a "
        "location or state. Use when someone asks about warnings or severe threats."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "lat": {"type": "number", "description": "Latitude (use with lon)"},
            "lon": {"type": "number", "description": "Longitude (use with lat)"},
            "state": {"type": "string", "description": "Two-letter state code (e.g., OK, TX). Alternative to lat/lon."},
        },
    },
}

WX_METAR = {
    "name": "wx_metar",
    "description": (
        "Raw and decoded METAR observation for an ICAO station. Returns "
        "temperature, dewpoint, wind, altimeter, visibility, clouds, and raw METAR string."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "station": {"type": "string", "description": "ICAO station code (e.g., KPDX, KOKC, KJFK)"},
        },
        "required": ["station"],
    },
}

WX_BRIEF = {
    "name": "wx_brief",
    "description": (
        "Quick weather briefing — conditions + 3-period forecast + alert count "
        "in one call. Use for fast overviews."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "lat": {"type": "number", "description": "Latitude"},
            "lon": {"type": "number", "description": "Longitude"},
        },
        "required": ["lat", "lon"],
    },
}

WX_GLOBAL = {
    "name": "wx_global",
    "description": (
        "Global weather via Open-Meteo — works ANYWHERE in the world, not just US. "
        "Returns temperature, humidity, wind, precipitation. "
        "Use for international locations where NWS data is unavailable."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "lat": {"type": "number", "description": "Latitude"},
            "lon": {"type": "number", "description": "Longitude"},
        },
        "required": ["lat", "lon"],
    },
}

WX_SEVERE = {
    "name": "wx_severe",
    "description": (
        "SPC severe weather outlook — Day 1 categorical risk level and active watches. "
        "Use when someone asks about severe weather risk or SPC forecasts."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "lat": {"type": "number", "description": "Latitude"},
            "lon": {"type": "number", "description": "Longitude"},
            "state": {"type": "string", "description": "Two-letter state code. Alternative to lat/lon."},
        },
    },
}

ALL_SCHEMAS = [
    WX_CONDITIONS, WX_FORECAST, WX_ALERTS, WX_METAR, WX_BRIEF,
    WX_GLOBAL, WX_SEVERE,
]
