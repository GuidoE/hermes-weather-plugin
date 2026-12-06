"""Hermes weather plugin: weather-service data only.

NWS, SPC, METAR and Open-Meteo over HTTP; `requests` is the only dependency.
"""

import logging
import shutil
from pathlib import Path

from . import schemas
from .tools import data

logger = logging.getLogger(__name__)

_PLUGIN_DIR = Path(__file__).parent


def _install_skill():
    """Copy bundled weather skill to ~/.hermes/skills/ on first load."""
    try:
        from hermes_cli.config import get_hermes_home
        dest = get_hermes_home() / "skills" / "weather-plugin" / "SKILL.md"
    except Exception:
        dest = Path.home() / ".hermes" / "skills" / "weather-plugin" / "SKILL.md"

    source = _PLUGIN_DIR / "skill.md"
    if not source.exists() or dest.exists():
        return

    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, dest)
    logger.info("Installed weather-plugin skill to %s", dest)


def register(ctx):
    """Register the weather-service tools."""
    schema_map = {s["name"]: s for s in schemas.ALL_SCHEMAS}
    tools = {
        "wx_conditions": data.wx_conditions,
        "wx_forecast": data.wx_forecast,
        "wx_alerts": data.wx_alerts,
        "wx_metar": data.wx_metar,
        "wx_brief": data.wx_brief,
        "wx_global": data.wx_global,
        "wx_severe": data.wx_severe,
    }
    for name, handler in tools.items():
        ctx.register_tool(name=name, toolset="weather", schema=schema_map[name], handler=handler)

    _install_skill()

    logger.info("Weather plugin loaded: %d weather-service tools", len(tools))
