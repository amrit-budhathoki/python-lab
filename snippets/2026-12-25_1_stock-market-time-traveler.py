# Title: Stock Market Time Traveler

# A tiny stock market simulator that plays itself, automatically trading based on
# a simple AI strategy. Watch as the AI learns to buy low and sell high, trying to
# maximize profit while navigating random price fluctuations. It's interesting because
# the AI develops emergent trading patterns without explicit programming for them.

import random
from collections import deque

class StockGame:
    def __init__(self):
        self.price = 100
        self.cash = 1000
        self.shares = 0
        self.history = deque(maxlen=5)
        self.trades = []
        self.day = 0

    def step(self):
        self.day += 1
        volatility = random.gauss(0, 2)
        self.price = max(50, self.price + volatility)
        self.history.append(self.price)
        
        trend = sum(self.history) / len(self.history) if self.history else self.price
        price_ratio = self.price / trend if trend > 0 else 1
        
        if len(self.history) >= 3:
            recent_avg = sum(list(self.history)[-3:]) / 3
            is_rising = self.price > recent_avg
        else:
            is_rising = False
        
        signal = price_ratio * (1.2 if is_rising else 0.8)
        
        if signal < 0.85 and self.cash > 0:
            shares_to_buy = int(self.cash * 0.3 / self.price)
            if shares_to_buy > 0:
                cost = shares_to_buy * self.price
                self.cash -= cost
                self.shares += shares_to_buy
                self.trades.append(('BUY', self.day, self.price, shares_to_buy))
        
        elif signal > 1.15 and self.shares > 0:
            shares_to_sell = int(self.shares * 0.5)
            if shares_to_sell > 0:
                revenue = shares_to_sell * self.price
                self.cash += revenue
                self.shares -= shares_to_sell
                self.trades.append(('SELL', self.day, self.price, shares_to_sell))
        
        return self.price

    def run(self, days=100):
        for _ in range(days):
            self.step()
        return self.get_summary()

    def get_summary(self):
        portfolio_value = self.cash + (self.shares * self.price)
        profit = portfolio_value - 1000
        return {
            'final_price': round(self.price, 2),
            'cash': round(self.cash, 2),
            'shares': self.shares,
            'portfolio_value': round(portfolio_value, 2),
            'profit': round(profit, 2),
            'trades': len(self.trades)
        }

def display_game(game):
    summary = game.get_summary()
    print("=" * 50)
    print("STOCK MARKET AUTO-TRADER RESULTS")
    print("=" * 50)
    print(f"Final Stock Price:    ${summary['final_price']}")
    print(f"Cash on Hand:         ${summary['cash']}")
    print(f"Shares Owned:         {summary['shares']}")
    print(f"Portfolio Value:      ${summary['portfolio_value']}")
    print(f"Profit/Loss:          ${summary['profit']:+.2f}")
    print(f"Total Trades Made:    {summary['trades']}")
    print("=" * 50)
    print("\nTrade History (first 10):")
    for action, day, price, qty in game.trades[:10]:
        print(f"  Day {day:3d}: {action:4s} {qty:3d} shares @ ${price:6.2f}")

game = StockGame()
game.run(100)
display_game(game)
