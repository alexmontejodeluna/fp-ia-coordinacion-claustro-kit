# Kit de Coordinación de Claustro · Curso de Especialización en IA y Big Data

[![tests](https://github.com/alexmontejodeluna/fp-ia-coordinacion-claustro-kit/actions/workflows/tests.yml/badge.svg)](https://github.com/alexmontejodeluna/fp-ia-coordinacion-claustro-kit/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Herramientas reproducibles de **coordinación académica y jefatura de estudios** para el **Curso de Especialización en Inteligencia Artificial y Big Data** (`600 horas`, `36 ECTS`, `5` módulos `5071–5075`, `25` resultados de aprendizaje y `6` títulos de acceso del Art. 13), según el [Real Decreto 279/2021 (`BOE-A-2021-7686`)](https://www.boe.es/buscar/act.php?id=BOE-A-2021-7686) y el [Real Decreto 497/2024 (`BOE-A-2024-10682`)](https://www.boe.es/eli/es/rd/2024/05/21/497).

![Resumen reproducible del kit de coordinación académica FP](assets/fp_coord_overview.png)

> **Transparencia de datos:** el **100 %** de horarios, programaciones y la cohorte de `90` perfiles Art. 13 es sintético y reproducible (`seed=20261215` vía `scripts/build_coord_fixtures.py`). La nivelación modela un incremento determinista de `+20` puntos en competencias débiles; no representa datos reales de alumnado.

---

## Mapa normativo oficial cubierto (BOE RD 279/2021)

- **Duración total:** `600 horas` (`36` créditos ECTS) distribuidas en `3` trimestres (`<= 220 h`/trimestre de laboratorio).
- **Módulos estatales (`330 h` mínimas estatales, `25` RAs):** `5071` Modelos de IA (`40 h`, `4` ECTS, `6` RAs), `5072` Sistemas de ML (`50 h`, `5` ECTS, `6` RAs), `5073` Programación de IA (`110 h`, `12` ECTS, `4` RAs), `5074` Sistemas de Big Data (`55 h`, `6` ECTS, `4` RAs) y `5075` Big Data aplicado (`75 h`, `8` ECTS, `5` RAs).
- **Art. 13 · 6 títulos oficiales de acceso:** `DAM`, `DAW`, `ASIR`, `STI`, `Mecatrónica Industrial` y `Automatización y Robótica Industrial`.

---

## Resultados verificados (`results/metrics.json`)

| Herramienta de coordinación | Baseline ingenuo | Validador / Modelo de coordinación | Resultado reproducible |
| --- | --- | --- | --- |
| **1. Horarios `600 h` (`24` planes, `12` con fallos)** | Comprobar solo suma `600 h` (`total_hours_only_check`) | Validador DAG (`5073->5072`, `5074->5075`) + mínimos BOE + tope `<= 220 h` | Recall pasa de **16.67 %** (`2/12`, `0.2858` F1) a **100.0 %** (`12/12`, `0.0 %` FPR, **1.000 F1**) |
| **2. Nivelación Art. 13 (`n=90`, `6` títulos de acceso)** | Inicio uniforme día 1 | Cápsulas diagnósticas (`+20` pts simulados en competencias `< 60`) | Alumnado listo (`>= 60` en Python/SQL/Estadística/Linux): **0.0 % -> 81.11 %** (`0 -> 73/90`); brechas críticas (`< 45`): **44.44 % -> 0.0 %** (`40 -> 0`) |
| **3. Auditoría de RAs (`20` programaciones, `10` fallidas)** | Comprobar solo suma `100 %` (`weight_sum_only_check`) | Auditor completo (`100 %` RAs BOE + `>= 30 %` defensa oral/supervisada) | Recall pasa de **20.0 %** (`2/10`, `0.3333` F1) a **100.0 %** (`10/10`, `0.0 %` FPR, **1.000 F1**) |

---

## Limitaciones honestas

1. **Modelo de nivelación determinista:** el módulo de nivelación Art. 13 simula una ganancia acotada de `+20` puntos en competencias `< 60` sobre perfiles sintéticos para cuantificar dónde se concentran los cuellos de botella por titulación de origen; requiere calibración con el diagnóstico real de cada centro.
2. **Restricciones de centro:** el límite de `220 h`/trimestre de aula GPU es configurable según dotación real de equipos y profesorado disponible.

---

## Ejecución rápida

```bash
python -m pip install -e ".[dev]"
python -m fp_coord_kit.cli verify-saved
python -m pytest -q
```

Guía de coordinación en [docs/guia_coordinacion_fp.md](docs/guia_coordinacion_fp.md) y plantilla trimestral en [docs/plantilla_auditoria_claustro.md](docs/plantilla_auditoria_claustro.md).

## Licencia

MIT © 2026 Alejandro Montejo de Luna ([`LICENSE`](LICENSE)).
