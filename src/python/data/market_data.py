class MarketData:
    def __init__(self,timestamp,open,high,low,close,volume):
        self.timestamp = timestamp
        self.open = open
        self.high = high
        self.low = low
        self.close = close
        self.volume = volume
    def __str__(self):
        return (
            f"{self.timestamp}: "
            f"Close={self.close}"
        )