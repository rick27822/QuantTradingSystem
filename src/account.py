from position import Position
from order import order

class Account:
    def __init__(self,cash):
        self.cash = cash
        self.positions = {}
        self.orders = []

    def buy(self,symbol,price,quantity):
        if self.cash < price*quantity:
            raise ValueError("Not enough cash to buy")

        if symbol not in self.positions:
            self.positions[symbol] = Position(symbol,0,0)

        self.positions[symbol].buy(price,quantity)
        self.cash -= price*quantity

    def sell(self,symbol,price,quantity):
        if symbol not in self.positions:
            raise ValueError("No position in this symbol")

        self.positions[symbol].sell(quantity)
        self.cash += price*quantity
