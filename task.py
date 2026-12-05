class Task:
    def __init__(self,title,desc,reward_like):
        self.title = title      #任务名
        self.desc = desc        #任务描述
        self.reward_like = reward_like      #完成奖励好感
        self.is_finish = False      #是否完成

    def finish(self):
        if not self.is_finish:
            self.is_finish = True
            return self.reward_like
        else:
            print("该任务已经完成，无法重复领取奖励！")
            return 0