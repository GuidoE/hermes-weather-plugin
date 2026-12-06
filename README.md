# Hermes Weather Plugin

Weather plugin for [Hermes Agent](https://github.com/NousResearch/hermes-agent).

A trimmed fork of
[FahrenheitResearch/hermes-weather-plugin](https://github.com/FahrenheitResearch/hermes-weather-plugin)
that keeps the weather-service tools. The model-image, radar, sounding and
calculation tools were removed together with their dependencies, so nothing has
to compile and `requests` is the only requirement.

## Install

```bash
hermes plugins install GuidoE/hermes-weather-plugin --ref <commit> --enable
```

## Tools

| Tool | What it returns |
|------|-----------------|
| `wx_conditions` | Current observed conditions |
| `wx_forecast` | NWS 7-day or hourly forecast |
| `wx_alerts` | Active NWS alerts |
| `wx_metar` | Raw and decoded METAR |
| `wx_brief` | Conditions, short forecast and alert count |
| `wx_global` | Global weather via Open-Meteo |
| `wx_severe` | SPC categorical outlook and active watches |

Data comes from the NWS, SPC, METAR and Open-Meteo APIs.

## Test

```bash
python3 -m unittest discover -s tests
```

## Credits

- [Fahrenheit Research](https://github.com/FahrenheitResearch) for the original plugin
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) by Nous Research
