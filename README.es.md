[English](README.md) · [Português](README.pt-BR.md)

![demo](assets/demo.gif)

# ARA 1036 — Guía de Energía Solar

![logo](assets/logo.svg)

> Dimensiona el sistema del techo antes de hablar con el instalador.

## Qué hace

Una guía práctica de dimensionamiento: a partir del consumo mensual, el área útil del techo, la orientación, la irradiación y la tarifa, estima kWp recomendado, número de paneles de 550 W, área necesaria, generación mensual, costo aproximado, ahorro y recuperación simple.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demostración determinista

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

## Cómo ejecutarlo

Local y privado: el servidor escucha solo en `127.0.0.1:10360`, solo biblioteca estándar, cero dependencias, sin llamadas de red, sin telemetría. La interfaz web es totalmente trilingüe (inglés por defecto, portugués y español en el selector, preferencia guardada en localStorage).

```console
$ make demo
$ make serve   # http://127.0.0.1:10360
$ ./bin/ara1036 --version
$ ./bin/ara1036 grafico assets/grafico.svg
```

## API

`GET /api/health` → `{"ok":true,"agente":"ara1036","porta":10360}` · `GET /api/demo` · `POST /api/size` con el JSON de ejemplo siguiente.

## Pruebas

`make check` ejecuta la suite de pruebas (incluida la verificación trilingüe de diccionarios/README), comprueba `assets/grafico.svg` byte a byte contra el comando `grafico` y ejecuta la demo y el comando principal con el ejemplo.

```console
$ make check
```

## Privacidad

Todo se ejecuta en tu máquina. Las entradas se procesan localmente y nunca se envían a ningún sitio.

## Estimación educativa aproximada. No reemplaza un proyecto eléctrico, una visita al sitio, las reglas de conexión de la distribuidora ni el presupuesto de un instalador habilitado; precios y tarifas varían.

Estimación educativa aproximada. No reemplaza un proyecto eléctrico, una visita al sitio, las reglas de conexión de la distribuidora ni el presupuesto de un instalador habilitado; precios y tarifas varían.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
