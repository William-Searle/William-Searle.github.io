---
title: "Option pricing engine"
description: "A C++ pricing library with a Python interface: analytic, Monte Carlo, tree and PDE engines checked against closed-form benchmarks."
date: 2026-11-15
image: thumbnail.png
categories: [C++, Python, derivatives]
---

<!-- TODO: keep this page updated as the project grows. Recruiters read project pages closely:
     state what it does, how it's built, how you tested it, and what you learned. -->

**Status:** in progress · [GitHub repository](https://github.com/USERNAME/option-pricing-engine)

## What it does

- Prices European, American and path-dependent options (e.g. barrier, Asian)
- Several engines behind one interface: Black–Scholes closed form, Monte Carlo, binomial trees, finite-difference PDE solvers
- Computes Greeks and compares every engine against analytical benchmarks

## Design

- Core library in modern C++; Python bindings via `pybind11`
- Started as a [Python notebook prototype](../../blog/posts/monte-carlo-option-pricing/index.ipynb)
- Unit tests plus convergence tests (error versus number of paths and grid size)

## Results

<!-- Add a convergence plot or benchmark table here. -->
