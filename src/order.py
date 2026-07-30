class order:
    def __init__(self,symbol,price,quantity,direction):
        self.symbol = symbol
        self.price = price
        self.quantity = quantity
        self.direction = direction

    def value(self):
        return self.price * self.quantity

    def __str__(self):
        return(
            f"{self.direction} "
            f"{self.quantity} shares of {self.symbol} at {self.price} "
        )