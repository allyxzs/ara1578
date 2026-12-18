<p align="center"><img src="assets/demo.gif" alt="ARA 1578 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1578 logo" width="120"></p>

# ARA 1578 — Consumer Price Watch Rights

**La etiqueta del estante prometió un precio — que el recibo lo pruebe.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1578/actions/workflows/ci.yml/badge.svg)

> ⚖️ Solo información general y planificación — no es asesoramiento legal. Las reglas varían según el lugar y cambian con el tiempo; verifica con organismos oficiales y busca un abogado calificado o la defensoría pública para tu caso.

## Qué hace

Compara el precio del estante con el de caja ítem por ítem, suma cualquier cobro de más y verifica si el porcentaje de descuento anunciado coincide con el precio del estante — con una lista para guardar las pruebas.

- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demostración determinista sin conexión, gráfico SVG del propio código
- Solo biblioteca estándar, cero dependencias, escucha solo en 127.0.0.1

## Interfaz

![ARA 1578](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

Python, standard library only.

```bash
./bin/ara1578 demo
./bin/ara1578 check exemplo/receipt.json
./bin/ara1578 grafico assets/grafico.svg
./bin/ara1578 serve   # http://127.0.0.1:15780
make check
```

## Demostración determinista (datos ficticios, fecha de referencia 2026-12-18)

```text
ARA 1578 — Consumer Price Watch Rights (demo, 2026-12-18)
Mercado Fictício: paid 151.30 · overcharge 6.00 · flagged items 2 of 4
Coffee 500g: shelf 24.90 vs checkout 27.90 x2 = +6.00 overcharge
```

## Entrada de ejemplo

[`exemplo/receipt.json`](exemplo/receipt.json) — fictional, fixed data, fully offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1578","porta":15780}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/check` | main analysis (JSON body like the example) |

## Pruebas

```bash
make check
```

## Privacidad

Todo corre en tu máquina. Sin red externa, sin CDN, sin telemetría, sin cuenta. Tu entrada nunca sale de 127.0.0.1.

## Límites honestos

Las estimaciones y listas son ayudas de planificación basadas solo en los números que escribes; no leen contratos, recibos ni registros oficiales y no pueden confirmar lo que decidirá una empresa, un tribunal o un organismo. Solo información general y planificación — no es asesoramiento legal. Las reglas varían según el lugar y cambian con el tiempo; verifica con organismos oficiales y busca un abogado calificado o la defensoría pública para tu caso.

MIT — Copyright (c) 2026 allyxzs
