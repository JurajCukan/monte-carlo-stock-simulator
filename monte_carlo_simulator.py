import numpy as np
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

def get_stock_data(ticker, years=5):
    \"\"\"Fetch historical data and calculate daily returns.\"\"\"
    end_date = datetime.now()
    start_date = end_date - timedelta(days=years*365)
    
    data = yf.download(ticker, start=start_date, end=end_date)
    if data.empty:
        raise ValueError(f\"No data found for ticker: {ticker}\")
    
    returns = data['Close'].pct_change().dropna()
    return data['Close'].iloc[-1], returns

def monte_carlo_simulation(start_price, returns, days=252, iterations=1000):
    \"\"\"Run Monte Carlo simulation using Geometric Brownian Motion.\"\"\"
    mu = returns.mean()
    sigma = returns.std()
    
    # Generate daily returns
    daily_simulated_returns = np.random.normal(mu, sigma, (days, iterations))
    
    # Calculate price paths
    price_paths = np.zeros_like(daily_simulated_returns)
    price_paths[0] = start_price * (1 + daily_simulated_returns[0])
    
    for t in range(1, days):
        price_paths[t] = price_paths[t-1] * (1 + daily_simulated_returns[t])
        
    return price_paths

def main():
    print(\"--- Monte Carlo Stock Price Simulator ---\")
    ticker = input(\"Enter stock ticker (e.g., AAPL, MSFT, ADBE): \").upper()
    
    try:
        days = int(input(\"Enter number of days to forecast (default 252): \") or 252)
        iterations = int(input(\"Enter number of simulations (default 1000): \") or 1000)
        
        print(f\"Fetching data for {ticker}...\")
        last_price, returns = get_stock_data(ticker)
        
        print(f\"Running {iterations} simulations for {days} days...\")
        simulation_results = monte_carlo_simulation(last_price, returns, days, iterations)
        
        # Plotting
        plt.figure(figsize=(10,6))
        plt.plot(simulation_results)
        plt.title(f\"Monte Carlo Simulation for {ticker} ({iterations} iterations)\")
        plt.xlabel(\"Days\")
        plt.ylabel(\"Price\")
        plt.axhline(y=last_price, color='r', linestyle='--', label='Current Price')
        plt.legend()
        plt.show()
        
        # Stats
        final_prices = simulation_results[-1]
        print(f\"\
Results for {ticker}:\")
        print(f\"Current Price: ${last_price:.2f}\")
        print(f\"Expected Price (Mean): ${np.mean(final_prices):.2f}\")
        print(f\"95% Confidence Interval: [${np.percentile(final_prices, 2.5):.2f}, ${np.percentile(final_prices, 97.5):.2f}]\")
        
    except Exception as e:
        print(f\"Error: {e}\")

if __name__ == \"__main__\":
    main()
