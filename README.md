<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/brand/wordmark-dark.svg">
  <img alt="resume" src="docs/images/brand/wordmark-light.svg" height="52">
</picture>

# Younghwan Chae — Resume

**LaTeX resume for ML/AI, numerical optimization, and quant roles — built automatically into English and Korean PDFs.**

PhD in numerical optimization building Physical AI, surrogate optimization, LLM agent orchestration, and open-source quant systems, with **6 peer-reviewed papers** and **10 patent applications**.

[![Build Resume PDFs](https://github.com/younghwan91/resume/actions/workflows/build.yml/badge.svg)](https://github.com/younghwan91/resume/actions/workflows/build.yml)
[![Latest Release](https://img.shields.io/github/v/release/younghwan91/resume?label=latest%20release)](https://github.com/younghwan91/resume/releases/latest)

[Download](#download) · [Highlights](#highlights) · [Projects](#selected-projects) · [Build](#building-locally) · [LinkedIn](https://www.linkedin.com/in/younghwan-chae/) · [GitHub](https://github.com/younghwan91) · [Homepage](https://younghwan91.github.io/) · [Email](mailto:chyohw97@gmail.com)

</div>

## Download

PDFs are built and published on every push to `main` via [`.github/workflows/build.yml`](.github/workflows/build.yml).

| Track | English | Korean |
|---|---|---|
| **Engineer** (`en/`, `ko/`) — ML, optimization, Physical AI | [resume_en.pdf](https://github.com/younghwan91/resume/releases/latest/download/resume_en.pdf) | [resume_ko.pdf](https://github.com/younghwan91/resume/releases/latest/download/resume_ko.pdf) |
| **Quant** (`quant/en/`, `quant/ko/`) — quant research projects first | [resume_quant_en.pdf](https://github.com/younghwan91/resume/releases/latest/download/resume_quant_en.pdf) | [resume_quant_ko.pdf](https://github.com/younghwan91/resume/releases/latest/download/resume_quant_ko.pdf) |

## Highlights

- **Doosan Robotics — Principal Data Scientist & ML Engineer, Physical AI Platform Team** (`Aug 2025–Present`): owns the robotic sanding solution (CAD-free RBF surface fitting at sub-0.5 mm RMSE, **NVIDIA PhysicsNeMo** surrogates trained on FEM-calibrated **NVIDIA Newton** data and ~15,000× faster than FEM, measured roughness Ra within **7%** of target), builds **LLM agent tool orchestration** (`Agentic Robot OS`) and a single-camera imitation-learning data pipeline, and joined the early phase of a depalletizing vision system (`RF-DETR` LoRA + `SAM`, `94.2%` mAP@0.5).
- **bitsensing Inc. — AI Perception & Sensor Fusion Engineer** (`Aug 2022–Aug 2025`): cut camera/radar fusion RMSE by **51%** and shipped 256-target **IMM/Kalman** multi-object tracking across 12 lanes to mass production (**~200 units in 8 countries**); built **PV-RCNN** / **TensorRT INT8** 3D radar perception on NVIDIA Jetson and deep-learning DoA super-resolution (**2×** angular resolution).
- **Next Securities — API Development Ambassador** (`2026`): selected ahead of the US-equity REST API beta based on open-source quant optimization, overfitting-control, and live execution repositories on GitHub.
- **PhD in Numerical Optimization — University of Pretoria** (`2017–2021`): developed **GOALS** gradient-only line searches and sub-dimensional surrogates, after MEng research on combinatorial sensor placement (~10²⁶ candidate layouts); South African National Mathematics Olympiad **Top 100** (2nd in province).
- **Publications & Patents**: **6 peer-reviewed papers** (*IEEE Sensors Journal* ×2, *IEEE RadarConf*, *Applied Intelligence*, *Advances in AI Reviews*, *Engineering Structures*) and **10 patent applications** (domestic & US/EP).

## Selected Projects

Independent open-source quant engineering applying numerical optimization, statistical overfitting gates, and noisy-signal estimation to financial markets:

| Project | Description |
|---|---|
| [**portfolio-research**](https://github.com/younghwan91/portfolio-research) | 158-factor US equity DSL and expanding-window walk-forward optimizer on point-in-time data including delistings (20,931 tickers, 1997–2026), gated by Deflated Sharpe and PBO |
| [**quantbox**](https://github.com/younghwan91/quantbox) | Binance USDT-M perpetuals trading system with server-side Algo Orders, strict look-ahead prevention, and out-of-sample research notes ([`crypto-quant-insights`](https://github.com/younghwan91/crypto-quant-insights)) |
| [**swing-it**](https://github.com/younghwan91/swing-it) | KOSPI/KOSDAQ 8-gate alpha validation framework judging per-trade R distributions with random negative controls enforced in CI, purged walk-forward, and Deflated Sharpe |
| [**quant-airflow**](https://github.com/younghwan91/quant-airflow) | 21 Airflow DAGs loading KOSPI/KOSDAQ prices, flows, earnings, and consensus into TimescaleDB with backfills of delisted names (4,169 delisted vs 2,646 listed) |
| [**automated-stock-trading-systems**](https://github.com/younghwan91/automated-stock-trading-systems) | Event-driven Python re-implementation of L. Bensdorp's seven non-correlated systems with circular block-bootstrap Monte Carlo and walk-forward checks |

**Supporting libraries & data clients:** [`krx-quant-core`](https://github.com/younghwan91/krx-quant-core) · [`kiwoom-client`](https://github.com/younghwan91/kiwoom-client) · [`krx-fundamentals-client`](https://github.com/younghwan91/krx-fundamentals-client) · [`krx-news-client`](https://github.com/younghwan91/krx-news-client)

## Building Locally

Requires Python 3 and [Tectonic](https://tectonic-typesetting.github.io/) at `./tectonic` (CI builds with `latexmk` in XeLaTeX mode via [`.github/workflows/build.yml`](.github/workflows/build.yml)):

```bash
# Verify shared sections match between engineer and quant tracks
python3 scripts/check_shared.py

# Compile all four PDFs
./tectonic -X compile en/resume.tex
./tectonic -X compile ko/resume.tex
./tectonic -X compile quant/en/resume.tex
./tectonic -X compile quant/ko/resume.tex
```
