[Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# ARA 1036 — Solar Energy Guide

![logo](assets/logo.svg)

> Size a rooftop system before you talk to an installer.

## What it does

A practical sizing guide: from monthly consumption, usable roof area, orientation, irradiation and tariff it estimates recommended kWp, 550 W panel count, roof area needed, monthly generation, rough cost, savings and simple payback.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Deterministic demo

```console
$ ./bin/ara1036 demo
{
  "agent": "ara1036",
  "reference_date": "2026-12-17",
  "input": {
    "monthly_kwh": 450,
    "roof_m2": 40,
    "orientation": "north",
    "irradiation": 5.0,
    "tariff": 0.95
  },
  "result": {
    "recommended_kwp": 3.85,
    "panels_550w": 7,
    "roof_area_needed_m2": 18.2,
    "fits_roof": true,
    "estimated_monthly_kwh": 462.0,
    "estimated_cost_brl": 17325.0,
    "monthly_savings_brl": 427.5,
    "payback_years": 3.38,
    "orientation_factor": 1.0,
    "verdict": "fits"
  }
}
```

## {
  "monthly_kwh": 450,
  "roof_m2": 40,
  "orientation": "north",
  "irradiation": 5.0,
  "tariff": 0.95
}

`exemplo/exemplo.json`:

```json
{
  "monthly_kwh": 450,
  "roof_m2": 40,
  "orientation": "north",
  "irradiation": 5.0,
  "tariff": 0.95
}
```

```console
$ ./bin/ara1036 size exemplo/exemplo.json
```

## Run it

Local and private: the server binds only to `127.0.0.1:10360`, standard library only, zero dependencies, no network calls, no telemetry. The web UI is fully trilingual (English by default, Português and Español in the selector, preference saved in localStorage).

```console
$ make demo
$ make serve   # http://127.0.0.1:10360
$ ./bin/ara1036 --version
$ ./bin/ara1036 grafico assets/grafico.svg
```

## API

`GET /api/health` → `{"ok":true,"agente":"ara1036","porta":10360}` · `GET /api/demo` · `POST /api/size` with the example JSON below.

## Tests

`make check` runs the test suite (including trilingual dictionary/README checks), verifies `assets/grafico.svg` byte-for-byte against the `grafico` command, and runs the demo and the main command on the example.

```console
$ make check
```

## Privacy

Everything runs on your machine. Inputs are processed locally and never sent anywhere.

## Rough educational estimate only. It does not replace an electrical design, a site survey, the utility's connection rules or a licensed installer's quote; prices and tariffs vary.

Rough educational estimate only. It does not replace an electrical design, a site survey, the utility's connection rules or a licensed installer's quote; prices and tariffs vary.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
