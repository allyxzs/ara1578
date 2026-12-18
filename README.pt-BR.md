<p align="center"><img src="assets/demo.gif" alt="ARA 1578 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1578 logo" width="120"></p>

# ARA 1578 — Consumer Price Watch Rights

**A etiqueta da prateleira prometeu um preço — faça o recibo provar.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1578/actions/workflows/ci.yml/badge.svg)

> ⚖️ Informação geral e planejamento apenas — não é aconselhamento jurídico. As regras variam por local e mudam com o tempo; verifique junto a órgãos oficiais e procure um advogado qualificado ou a defensoria pública para o seu caso.

## O que faz

Compara o preço da prateleira com o preço do caixa item a item, soma qualquer cobrança a maior e confere se o percentual de desconto anunciado bate com o preço da prateleira — com uma lista para guardar as provas.

- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demonstração determinística offline, gráfico SVG do próprio código
- Só biblioteca padrão, zero dependências, escuta só em 127.0.0.1

## Interface

![ARA 1578](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Python, standard library only.

```bash
./bin/ara1578 demo
./bin/ara1578 check exemplo/receipt.json
./bin/ara1578 grafico assets/grafico.svg
./bin/ara1578 serve   # http://127.0.0.1:15780
make check
```

## Demonstração determinística (dados fictícios, data de referência 2026-12-18)

```text
ARA 1578 — Consumer Price Watch Rights (demo, 2026-12-18)
Mercado Fictício: paid 151.30 · overcharge 6.00 · flagged items 2 of 4
Coffee 500g: shelf 24.90 vs checkout 27.90 x2 = +6.00 overcharge
```

## Entrada de exemplo

[`exemplo/receipt.json`](exemplo/receipt.json) — fictional, fixed data, fully offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1578","porta":15780}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/check` | main analysis (JSON body like the example) |

## Testes

```bash
make check
```

## Privacidade

Tudo roda na sua máquina. Sem rede externa, sem CDN, sem telemetria, sem conta. Sua entrada nunca sai de 127.0.0.1.

## Limites honestos

Estimativas e listas são ajudas de planejamento baseadas só nos números que você digita; não leem contratos, recibos ou registros oficiais e não podem confirmar o que uma empresa, tribunal ou órgão decidirá. Informação geral e planejamento apenas — não é aconselhamento jurídico. As regras variam por local e mudam com o tempo; verifique junto a órgãos oficiais e procure um advogado qualificado ou a defensoria pública para o seu caso.

MIT — Copyright (c) 2026 allyxzs
