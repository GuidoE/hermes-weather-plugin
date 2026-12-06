"""The plugin registers the weather-service tools only and needs nothing but requests."""
import importlib.util
import os
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED = ["wx_alerts", "wx_brief", "wx_conditions", "wx_forecast", "wx_global", "wx_metar", "wx_severe"]


class Ctx:
    def __init__(self):
        self.names = []

    def register_tool(self, **kw):
        self.names.append(kw["name"])


def load_plugin():
    """Import the repository folder as a package, the way Hermes loads a user plugin."""
    spec = importlib.util.spec_from_file_location(
        "weather_plugin", ROOT / "__init__.py", submodule_search_locations=[str(ROOT)])
    module = importlib.util.module_from_spec(spec)
    sys.modules["weather_plugin"] = module
    spec.loader.exec_module(module)
    return module


class RegisterTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.saved = {k: os.environ.get(k) for k in ("HOME", "HERMES_HOME")}
        os.environ["HOME"] = self.tmp.name
        os.environ["HERMES_HOME"] = str(Path(self.tmp.name) / ".hermes")

    def tearDown(self):
        for k, v in self.saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        for name in [m for m in sys.modules if m.split(".")[0] == "weather_plugin"]:
            del sys.modules[name]
        self.tmp.cleanup()

    def test_registers_the_seven_weather_service_tools(self):
        plugin = load_plugin()
        ctx = Ctx()
        plugin.register(ctx)
        self.assertEqual(sorted(ctx.names), EXPECTED)
        self.assertEqual(sorted(s["name"] for s in plugin.schemas.ALL_SCHEMAS), EXPECTED)

    def test_requests_is_the_only_dependency(self):
        project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
        self.assertEqual(project["dependencies"], ["requests>=2.31"])

    def test_installing_dependencies_does_not_publish_a_pip_plugin(self):
        # Hermes installs plugin requirements into one environment shared by all profiles; a pip
        # entry point there offers the plugin to every one of them.
        data = tomllib.loads((ROOT / "pyproject.toml").read_text())
        self.assertNotIn("entry-points", data["project"])
        self.assertNotIn("build-system", data)

    def test_bundled_skill_header_is_valid_yaml(self):
        # No YAML library here: an unquoted value holding ": " is what breaks the header.
        header = (ROOT / "skill.md").read_text().split("---")[1]
        for line in header.splitlines():
            key, sep, value = line.strip().partition(": ")
            if sep and not value.startswith(("'", '"', "[")):
                self.assertNotIn(": ", value, f"quote the value of {key!r}")

    def test_bundled_skill_names_only_tools_that_exist(self):
        text = (ROOT / "skill.md").read_text()
        for gone in ("wx_model_image", "wx_radar_image", "wx_storm_image", "wx_calc", "wx_sounding", "wx_ecape"):
            self.assertNotIn(gone, text)


if __name__ == "__main__":
    unittest.main()
