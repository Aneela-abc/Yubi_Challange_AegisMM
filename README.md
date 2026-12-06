# AegisMM — Adaptive Adversarial Market-Making Agent

**Yubi Engineering Campus Challenge | Problem Statement 3 – Adversarial Market-Making Agent**

AegisMM is a simulation-first quantitative market-making research prototype designed to explore how an automated market maker can generate competitive bid and ask quotes while managing inventory exposure, market volatility, and potentially toxic order flow.

The system combines inventory-aware reservation pricing, volatility adaptation, order-flow toxicity analysis, risk constraints, a simulated limit order book, synthetic competing agents, performance benchmarking, and an interactive Streamlit dashboard.

The primary objective is to demonstrate a modular and testable market-making architecture that balances quote competitiveness, inventory management, execution quality, and risk protection.

---

## 1. Problem Statement

### Problem 3 – Adversarial Market-Making Agent

Market makers continuously provide buy and sell quotes to facilitate trading. However, maintaining profitable quotes is challenging because market conditions change, inventory accumulates, and incoming orders may originate from participants with better information.

An effective market-making agent must address several challenges:

- **Inventory risk:** Excessive long or short positions can expose the agent to unwanted market movements.
- **Market volatility:** Fixed quote spreads may become unsuitable when market volatility changes.
- **Adverse selection:** The agent may repeatedly trade against participants whose information gives them an advantage.
- **Order-flow toxicity:** Certain patterns in incoming orders may indicate potentially unfavorable execution conditions.
- **Risk management:** The agent must enforce position, exposure, and loss constraints.
- **Execution correctness:** Orders, cancellations, and partial fills must be handled consistently.

AegisMM explores these challenges through a modular simulation environment.

## 2. Project Objectives

The main objectives are:

1. Develop an adaptive market-making strategy using inventory-aware pricing.
2. Adjust quote behavior according to estimated market volatility.
3. Estimate order-flow toxicity using a rolling flow and price-alignment heuristic.
4. Implement risk controls to restrict excessive exposure and losses.
5. Simulate order-book execution, including limit orders, market orders, partial fills, and cancellations.
6. Evaluate the strategy under different synthetic market conditions.
7. Measure strategy decision latency and throughput.
8. Provide an interactive dashboard for configuration, simulation, and performance analysis.
9. Verify important system behaviors through automated tests.

## 3. System Overview

AegisMM follows a modular architecture in which market observations are processed by the strategy and supporting intelligence modules before quotes and risk decisions are evaluated.

### High-level execution flow

```text
              Market Data / Simulation Input
                         |
                         v
                Market State Analysis
                         |
             +-----------+-----------+
             |                       |
             v                       v
       Volatility Analysis     Order-Flow Analysis
             |                       |
             +-----------+-----------+
                         |
                         v
              Market-Making Strategy
                         |
                         v
              Reservation Price
                         |
                         v
                 Quote Generation
                         |
                         v
                 Risk Validation
                         |
                 +-------+-------+
                 |               |
              Approved         Rejected
                 |               |
                 v               v
           Order Execution   Risk Protection
                 |
                 v
          Simulated Order Book
                 |
                 v
       Fills / Inventory / P&L
                 |
                 v
       Performance Evaluation
                 |
                 v
           Dashboard Results
```

This represents the conceptual system flow. The exact execution responsibilities are implemented across the modules described below.

## 4. Core Strategy and Technical Approach

### 4.1 Inventory-Aware Reservation Pricing

A market maker should not quote the same prices regardless of its current inventory.

AegisMM uses inventory-aware reservation pricing to adjust its reference quoting price according to the agent's position.

The strategy considers:

- Current market reference price
- Current inventory
- Inventory-related pricing adjustment
- Market volatility
- Configured quoting constraints

The objective is to discourage additional exposure in an already concentrated position and encourage inventory movement toward a more balanced level.

### 4.2 Adaptive Volatility Estimation

Market volatility affects the uncertainty associated with future price movements.

AegisMM uses an Exponentially Weighted Moving Average (EWMA)-based volatility adaptation approach.

EWMA gives greater importance to recent observations while retaining information from earlier observations.

The general EWMA variance formulation is:

\[
\sigma_t^2 =
\lambda \sigma_{t-1}^2 +
(1-\lambda)r_t^2
\]

Where:

- \(\sigma_t^2\) represents the estimated variance at time \(t\).
- \(\lambda\) is the smoothing parameter.
- \(r_t\) represents the latest return or price change.

The volatility estimate helps the strategy adapt its quoting behavior to changing market conditions.

### 4.3 Order-Flow Toxicity Intelligence

Adverse selection occurs when a market maker executes trades at unfavorable prices because the incoming participant may possess better information.

AegisMM includes a rolling order-flow intelligence module that evaluates:

- Signed order flow
- Recent order-flow behavior
- Price movement alignment with trading direction
- Rolling toxicity indicators

The module produces a bounded heuristic toxicity score.

The score acts as a warning signal that can inform quote adjustments and risk awareness.

**Important:** This is a heuristic estimate, not a proven identification system for informed traders or a statistically calibrated probability of adverse selection.

### 4.4 Quote Generation

The market-making strategy uses the estimated market state and inventory information to generate indicative bid and ask quotes.

The quoting process considers:

- Reservation pricing
- Inventory exposure
- Volatility conditions
- Configured spread and quoting constraints
- Available strategy parameters

The objective is to maintain competitive quotes without ignoring inventory and market risk.

### 4.5 Risk Management Engine

The risk engine provides pre-trade validation to prevent orders from exceeding configured limits.

The current implementation includes checks for:

| Risk control | Purpose |
|---|---|
| Maximum order size | Restricts excessively large orders |
| Inventory limit | Prevents excessive position accumulation |
| Notional exposure | Controls the value of outstanding exposure |
| Daily loss limit | Restricts trading after configured losses |
| Kill switch | Provides a mechanism to stop further trading |

Orders that violate configured risk conditions are rejected by the risk validation layer.

These are software-enforced simulation controls; they do not constitute a guarantee against every possible financial or operational risk.

## 5. Simulated Order Book

AegisMM includes a simulated limit order book to explore order execution and order lifecycle behavior.

The order book module supports:

- Limit order placement
- Market order execution
- Price-time-priority matching
- Partial order fills
- Order cancellation
- Owner-checked cancellation

### Price-Time Priority

The simulated matching engine prioritizes orders according to price and then time.

For equivalent prices, earlier eligible orders receive execution priority.

### Partial Fills

An order does not necessarily execute completely in one transaction.

When available opposing liquidity is smaller than the submitted order quantity, the order may be partially filled, with the remaining quantity retained according to the order-book implementation.

### Order Cancellation

The implementation checks order ownership when processing cancellation requests to prevent one owner from cancelling another owner's order.

The simulated order book is intended for local engineering and strategy evaluation. It should not be interpreted as a complete implementation of Yubi's private tournament execution protocol.

## 6. Synthetic Adversarial Market Environment

To evaluate strategy behavior under different trading conditions, AegisMM includes synthetic order-flow agents.

The current synthetic flow generators include:

| Agent | Simulated behavior |
|---|---|
| Random agent | Generates random trading activity |
| Momentum agent | Generates flow based on directional price movement |
| Informed agent | Generates synthetic directional flow intended to represent potentially informed activity |

These agents provide controlled inputs for simulation and comparison.

They are simplified synthetic flow generators rather than complete competing market-making agents.

The purpose is to examine how the strategy behaves when market activity and order-flow characteristics change.

## 7. Performance Evaluation and Benchmarking

AegisMM includes simulation metrics and a local benchmarking module.

### Strategy performance metrics

The dashboard presents metrics such as:

- Profit and Loss (P&L)
- Sharpe-like statistic
- Maximum drawdown
- Number of fills
- Fill rate
- Inventory metrics
- Equity curve comparison
- Market-regime comparison

The Sharpe-like statistic is calculated per simulation step and is not annualized.

Simulation results depend on the synthetic market assumptions, strategy parameters, and generated order flow. They do not establish live-market profitability.

### Engineering performance metrics

The benchmarking module measures:

- p50 decision latency
- p95 decision latency
- p99 decision latency
- Decision throughput

These measurements are intended to evaluate local strategy decision performance.

They should be reported together with the machine configuration, workload, and benchmark parameters. They do not represent guaranteed production or tournament latency.

## 8. Interactive Dashboard

AegisMM provides a browser-based dashboard built using Streamlit.

The dashboard allows users to explore the market-making prototype without manually running every simulation component.

### Dashboard capabilities

**1. Simulation Configuration**

Configure baseline and adversarial simulation runs to examine strategy behavior under different synthetic conditions.

**2. Performance Analysis**

Review P&L, Sharpe-like statistics, drawdown, fill count, fill rate, and inventory metrics.

**3. Equity Curve Comparison**

Compare simulated equity curves to understand how strategy performance changes across runs.

**4. Market Regime Analysis**

Review the comparison of performance across different simulated market regimes.

**5. Indicative Quote Laboratory**

Enter a market snapshot and inspect indicative bid and ask quote behavior.

**6. Order Book and Risk Exploration**

Inspect simulated order-book behavior and the available risk controls.

**7. Toxicity Analysis**

Explore the rolling order-flow toxicity heuristic.

**8. Benchmarking**

Run local decision-latency and throughput measurements.

## 9. Project Architecture and File Structure

The project is organized into separate modules to improve readability, testing, maintainability, and extensibility.

```text
yubi-challenge-/
│
├── README.md
│
├── SUBMISSION.md
│
├── Dockerfile
│
├── requirements.txt
│
├── app.py
│
├── src/
│   ├── __init__.py
│   ├── market_maker.py
│   ├── simulator.py
│   ├── order_book.py
│   ├── risk_engine.py
│   ├── flow_intelligence.py
│   ├── competitors.py
│   ├── benchmark.py
│   └── tournament_adapter.py
│
└── tests/
    ├── test_market_maker.py
    └── test_engine_v2.py
```

### Module responsibilities

| File | Responsibility |
|---|---|
| `app.py` | Streamlit dashboard and interactive visualization |
| `market_maker.py` | Core market-making strategy and quote generation |
| `simulator.py` | Simulation execution and strategy evaluation |
| `order_book.py` | Order placement, matching, fills, and cancellations |
| `risk_engine.py` | Pre-trade risk checks and trading limits |
| `flow_intelligence.py` | Rolling order-flow toxicity heuristic |
| `competitors.py` | Synthetic random, momentum, and informed flow generators |
| `benchmark.py` | Local latency and throughput benchmarking |
| `tournament_adapter.py` | Boundary for future integration with the official tournament protocol |
| `test_market_maker.py` | Tests for the original strategy implementation |
| `test_engine_v2.py` | Tests for the additional engineering modules |

## 10. Installation and Setup

### Prerequisites

Install the following software:

- Python 3.10 or a compatible Python version supported by the pinned dependencies
- Git
- Visual Studio Code (recommended)
- A modern web browser

### Step 1: Clone the repository

```bash
git clone https://github.com/Aneela-abc/Yubi_Challange_AegisMM.git
```

### Step 2: Navigate into the project

```bash
cd Yubi_Challange_AegisMM
```

### Step 3: Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
```

### Step 4: Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

### Step 5: Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 11. Running the Application

### Launch the dashboard

From the project root directory:

```powershell
python -m streamlit run app.py
```

Streamlit will display a local URL, normally:

```text
http://localhost:8501
```

Open that URL in your browser to access the AegisMM dashboard.

### Run the command-line simulator

```powershell
python src/simulator.py
```

This runs the optional command-line simulation.

## 12. Automated Testing

Automated tests are included to verify important strategy and engineering behaviors.

Run the complete test suite:

```powershell
python -m unittest discover -s tests -v
```

The test suite covers the original strategy tests and additional order-book, risk, and flow-intelligence behaviors.

The current development test run completed with 12 passing tests.

Passing tests demonstrate the tested behaviors only; they do not prove compatibility with an external trading platform or correctness under every possible market condition.

## 13. Reproducibility and Dependencies

Dependencies are specified in `requirements.txt` to support reproducible environment setup.

The project also includes a Dockerfile as a starting point for containerized execution.

For reproducible evaluation:

- Use the specified dependency versions.
- Run the application from the project root.
- Use the provided automated tests.
- Record the Python version and machine configuration for benchmark comparisons.
- Keep the submitted Git commit fixed after the submission deadline.

## 14. Tournament Integration Status

The current implementation is a simulation-first research prototype.

The `tournament_adapter.py` module deliberately uses a fail-closed boundary because the official Yubi tournament input/output schema and execution protocol are not included in the assignment guidelines available to this project.

Before claiming tournament compatibility, the adapter must be implemented and tested against the official protocol, including:

- Input and output message formats
- Order placement and cancellation semantics
- Partial-fill handling
- Queue-priority behavior
- Position and cash updates
- Error handling and invalid-input behavior
- Runtime and execution constraints

Until these details are available and validated, AegisMM should be considered a standalone simulation and research implementation, not a live or tournament-ready trading agent.

## 15. Current Limitations and Future Enhancements

### Current limitations

1. The market environment is synthetic and does not reproduce all real-market microstructure effects.
2. The toxicity score is a heuristic rather than a calibrated adverse-selection probability.
3. Synthetic agents generate simplified order flow and are not full market-making competitors.
4. Benchmark results depend on the local execution environment.
5. The tournament adapter requires the official Yubi protocol before integration can be completed.
6. Simulated profitability does not guarantee real-world profitability.

### Future enhancements

- Integrate the official Yubi tournament protocol.
- Extend market simulation with more realistic order arrival and execution models.
- Improve toxicity estimation using statistically validated features.
- Add richer inventory and execution-cost optimization.
- Expand adversarial testing with unseen market conditions.
- Introduce reproducible benchmark datasets and experiment configurations.
- Evaluate strategy robustness across multiple random seeds and parameter settings.
- Add further tests for concurrency, order lifecycle, and risk invariants where supported by the execution model.

## 16. Conclusion

AegisMM demonstrates a modular approach to adaptive market making by combining inventory-aware quote generation, volatility adaptation, order-flow intelligence, risk controls, simulated execution, and performance evaluation.

The project emphasizes engineering modularity, transparent assumptions, automated testing, and measurable system behavior.

Its simulation-first design provides a foundation for further development toward a protocol-compatible adversarial market-making agent.

---

## Project Information

**Project:** AegisMM – Adaptive Adversarial Market-Making Agent  
**Challenge:** Yubi Engineering Campus Challenge  
**Selected Problem:** Problem Statement 3 – Adversarial Market-Making Agent  
**Repository:** https://github.com/Aneela-abc/Yubi_Challange_AegisMM

