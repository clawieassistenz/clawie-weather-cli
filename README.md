# clawie-weather-cli

Kleines, funktionstüchtiges Python-Projekt mit CLI + Tests.

## Ausführen

```bash
cd clawie-weather-cli
PYTHONPATH=src python3 -m weather_cli.main --temp 9 --rain
```

## Tests

```bash
cd clawie-weather-cli
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
