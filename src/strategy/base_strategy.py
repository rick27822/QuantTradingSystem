class Strategy:
    """所有交易策略的基类"""
    def __init__(self):
        pass

    def on_market_data(self, market_data):
        """处理市场数据"""
        raise NotImplementedError("子类必须实现该方法")

    def generate_signals(self):
        """生成交易信号"""
        raise NotImplementedError("子类必须实现该方法")