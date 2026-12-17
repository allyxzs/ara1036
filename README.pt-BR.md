[English](README.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# ARA 1036 — Guia de Energia Solar

![logo](assets/logo.svg)

> Dimensione o sistema do telhado antes de falar com o instalador.

## O que faz

Um guia prático de dimensionamento: a partir do consumo mensal, da área útil do telhado, da orientação, da irradiação e da tarifa, estima kWp recomendado, número de painéis de 550 W, área necessária, geração mensal, custo aproximado, economia e payback simples.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demonstração determinística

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

## Como rodar

Local e privado: o servidor escuta só em `127.0.0.1:10360`, só biblioteca padrão, zero dependências, sem chamadas de rede, sem telemetria. A interface web é totalmente trilíngue (inglês por padrão, português e espanhol no seletor, preferência salva em localStorage).

```console
$ make demo
$ make serve   # http://127.0.0.1:10360
$ ./bin/ara1036 --version
$ ./bin/ara1036 grafico assets/grafico.svg
```

## API

`GET /api/health` → `{"ok":true,"agente":"ara1036","porta":10360}` · `GET /api/demo` · `POST /api/size` com o JSON de exemplo abaixo.

## Testes

`make check` roda a suíte de testes (incluindo conferência trilíngue de dicionários/READMEs), verifica `assets/grafico.svg` byte a byte contra o comando `grafico` e executa a demo e o comando principal no exemplo.

```console
$ make check
```

## Privacidade

Tudo roda na sua máquina. As entradas são processadas localmente e nunca enviadas para lugar nenhum.

## Estimativa educacional aproximada. Não substitui projeto elétrico, vistoria no local, regras de conexão da distribuidora nem orçamento de instalador habilitado; preços e tarifas variam.

Estimativa educacional aproximada. Não substitui projeto elétrico, vistoria no local, regras de conexão da distribuidora nem orçamento de instalador habilitado; preços e tarifas variam.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
