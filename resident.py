class Resident:
    def __init__(self,name):
        self.name = name
        self.like = 0       #好感度 0-100
        self.hunger = 0     #饥饿值
        self.bored = 0      #无聊值
        self.current_task = None        #当前接取的任务

    def talk(self,period):
        """根据好感 + 当前时段返回对话"""
        base_msg = ""
        if self.like < 20:
            base_msg = f"{self.name}：你好，有事吗？"
        elif 20 <= self.like < 40:
            base_msg = f"{self.name}：你好，今天天气不错。"
        elif 40 <= self.like < 60:
            base_msg = f"{self.name}：最近经常见到你呢。"
        elif 60 <= self.like < 80:
            base_msg = f"{self.name}：很高兴又见到你！"
        else:
            base_msg = f"{self.name}：见到你真的太开心了！"

        #根据时段追加行为描述
        if period == "早晨":
            extra = "【正在户外散步】"
        elif period == "中午":
            extra = "【正在吃饭】"
            self.hunger = max(0,self.hunger - 2)
        elif period == "傍晚":
            extra = "【在街上闲逛】"
        else:
            extra = "【正在休息】"
        return base_msg + " " + extra

    def add_like(self,num):
        """增加好感，上限100"""
        self.like = min(100,self.like + num)

    def get_like_level(self):
        """获取好感等级文本标签"""
        if self.like < 20:
            return "【陌生】"
        elif self.like < 40:
            return "【初识】"
        elif self.like < 60:
            return "【熟识】"
        elif self.like < 80:
            return "【友好】"
        else:
            return "【亲密】"

    def update_need(self):
        """时间流逝，饥饿无聊变化，增加衰减"""
        self.hunger += 1
        self.bored += 1
        #每轮时间流转，小幅衰减
        self.hunger = max(0,self.hunger - 1)
        self.bored = max(0,self.bored - 1)

    def get_status(self):
        """返回居民状态字典，用于存档"""
        return {
            "name": self.name,
            "like": self.like,
            "hunger": self.hunger,
            "bored": self.bored
        }
    def load_status(self,data):
        """从存档字典恢复状态"""
        self.like = data["like"]
        self.hunger = data["hunger"]
        self.bored = data["bored"]

    def get_status_tip(self):
        tip_list = []
        if self.hunger >= 5:
            tip_list.append("【饥饿】")
        if self.bored >= 5:
            tip_list.append("【无聊】")
        return " ".join(tip_list)