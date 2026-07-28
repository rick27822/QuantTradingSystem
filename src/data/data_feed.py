class Data_feed:
    """数据输入模块基类"""
    def __init__(self):
        pass

    def load_data(self):
        """加载数据"""
        raise NotImplementedError("子类必须实现该方法")

    def get_next_data(self):
        """获取下一条数据"""
        raise NotImplementedError("子类必须实现该方法")