class Schedule:
    def __init__(self):
        #一天4个时段循环
        self.period = ["早晨","中午","傍晚","夜晚"]
        self.current_index = 0

    def get_now(self):
        return self.period[self.current_index]

    def next_time(self):
        #切换下一个时段
        self.current_index = (self.current_index + 1) % 4
        return self.get_now()

    #用于存档读写时间索引
    def get_index(self):
        return self.current_index

    def set_index(self,idx):
        self.current_index = max(0,idx % 4)