# AegisMM — Adaptive Adversarial Market-Making Agent

AegisMM is a simulation-first market-making research prototype for Yubi Problem Statement 3. It combines inventory-aware reservation pricing, EWMA volatility adaptation, order-flow toxicity sensing and quote constraints, with a browser dashboard.

## Launch the web dashboard (Windows PowerShell)

From the extracted `aegismm` project directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit, normally `http://localhost:8501`. If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again.

## Run tests

```powershell
python -m unittest discover -s tests -v
```

## Optional command-line simulator

```powershell
python src/simulator.py
```

## Dashboard

- Configurable baseline and adversarial simulation runs.
- P&L, Sharpe-like statistic, drawdown, fill count, fill rate and inventory metrics.
- Equity-curve comparison and regime comparison table.
- Indicative quote laboratory for a user-specified market snapshot.

## Important limitations

This is a synthetic simulator, not a live trading system and not integrated with Yubi's private tournament protocol. P&L and Sharpe-like statistics are not live-market evidence or guarantees of profitability. Before tournament submission, implement and test the exact Yubi input/output contract, order lifecycle, cancellation semantics, queue priority and partial-fill behavior. The Sharpe-like statistic is per simulation step, not annualized.

Dependencies are pinned in `requirements.txt`.

## AegisMM 2.0 engineering modules
- `src/order_book.py`: price-time-priority book, limit/market orders, partial fills and owner-checked cancellations.
- `src/flow_intelligence.py`: bounded rolling flow/price-alignment toxicity heuristic.
- `src/risk_engine.py`: pre-trade order-size, inventory, notional, daily-loss and kill-switch checks.
- `src/competitors.py`: random, momentum and informed synthetic flow agents.
- `src/benchmark.py`: local p50/p95/p99 strategy decision latency and throughput measurement.
- `src/tournament_adapter.py`: fail-closed protocol boundary; requires Yubi's official schema.
- `tests/test_engine_v2.py`: invariants and edge-case tests for the new components.

Run all tests with `python -m unittest discover -s tests -v`.
