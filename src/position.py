class Position:
    def __init__(self,symbol,quantity,avg_price):
        self.symbol = symbol
        self.quantity = quantity
        self.avg_price = avg_price

    def buy(self,price,quantity):
        total_cost = self.avg_price*self.quantity+price*quantity
        self.quantity +=quantity
        self.avg_price = total_cost/self.quantity

    def sell(self,quantity):
        if quantity>self.quantity:
            raise ValueError("Not enough shares to sell")
        self.quantity -=quantity

    def __str__(self):
        return(
            f"{self.symbol}: {self.quantity} shares at average price {self.avg_price}"
        )