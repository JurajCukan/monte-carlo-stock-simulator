# Monte Carlo Stock Price Simulator

A Python tool that simulates future stock price paths using **Geometric Brownian Motion (GBM)** with historical data fetched live from Yahoo Finance. Works with any publicly traded stock ticker.

## Features

- Interactive CLI: enter any stock ticker, forecast horizon, and number of simulations
- Live data fetching via `yfinance` (no API key required)
- Geometric Brownian Motion (GBM) simulation
- Plots all simulated price paths with matplotlib
- Outputs key statistics: expected price, 95% confidence interval
- Graceful error handling for invalid tickers or network issues

## Requirements

- Python 3.8+
- numpy
- pandas
- yfinance
- matplotlib

## Installation

```bash
git clone https://github.com/JurajCukan/monte-carlo-stock-simulator.git
cd monte-carlo-stock-simulator
pip install -r requirements.txt
```

## Usage

```bash
python monte_carlo_simulator.py
```

You will be prompted to enter:
1. **Stock ticker** (e.g., `AAPL`, `MSFT`, `TSLA`, `ADBE`)
2. **Number of days** to forecast (default: 252 trading days = ~1 year)
3. **Number of simulations** (default: 1000)

### Example Output

```
--- Monte Carlo Stock Price Simulator ---
Enter stock ticker (e.g., AAPL, MSFT, ADBE): AAPL
Enter number of days to forecast (default 252): 252
Enter number of simulations (default 1000): 1000
Fetching data for AAPL...
Running 1000 simulations for 252 days...

Results for AAPL:
Current Price: $189.30
Expected Price (Mean): $201.45
95% Confidence Interval: [$142.10, $278.90]
```

## How It Works

The simulator uses **Geometric Brownian Motion**, the standard model for stock price dynamics:

1. Fetches 5 years of historical daily closing prices from Yahoo Finance
2. Computes the historical daily return mean (mu) and volatility (sigma)
3. Generates `N` random price paths over `T` days using:
   - `dS = S * (mu * dt + sigma * sqrt(dt) * Z)` where `Z ~ N(0,1)`
4. Plots all paths and highlights the current price as a reference
5. Reports final price distribution statistics

## License

MIT License. See [LICENSE](LICENSE) for details.
