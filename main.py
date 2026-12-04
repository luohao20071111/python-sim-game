import json
import os
from resident import Resident
from task import Task
from schedule import Schedule

SAVE_FILE = "save_data.json"

def save_game(resident_list):
    """保存全部居民数据到json"""
    save_list = []
    for res in resident_list:
        save_list.append (res.get_status())
    with open(SAVE_FILE,"w",encoding="utf-8") as f:
        json.dump(save_list,f,ensure_ascii=False,indent=2)
    print(">>> 存档保存成功！")
def load_game():
    """读取存档，文件不存在返回None"""
    if not os.path.exists(SAVE_FILE):
        return None
    try:
        with open(SAVE_FILE,"r",encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print(">>> 存档文件损坏，将开启新游戏")
        return None

def create_residents():
    """创建初始居民列表"""
    r1 = Resident("海莉")
    r2 = Resident("亚历克斯")
    return [r1,r2]

def show_resident_list(res_list,now_period):
    print("\n---居民列表---")
    for idx, r in enumerate(res_list):
        print(f"{idx+1},{r.name} {r.get_like_level()} | 好感：{r.like} | 饥饿：{r.hunger} | 无聊：{r.bored}   {r.talk(now_period).split('【')[-1]}")

def main():
    residents = create_residents()
    time_system = Schedule()
    save_data = load_game()
    if save_data is not None:
        for i, data in enumerate(save_data):
            if i < len(residents):
                residents[i].load_status(data)

    #设置示例任务
    task1 = Task("采集野果","帮海莉采集野果",15)

    while True:
        now_period = time_system.get_now()
        print(f"\n========= 小镇时光居民模拟系统 =========")
        print(f"当前时段：{now_period}")
        print("1.查看居民列表  2.和居民对话  3.赠送礼物")
        print("4.接取并完成任务  5.手动存档  6.退出游戏")
        op = input("请输入功能数字：").strip()

        if op == "1":
            show_resident_list(residents,now_period)

        elif op == "2":
            show_resident_list(residents,now_period)
            try:
                sel = int(input("选择要对话居民编号：")) - 1
                if 0 <= sel < len(residents):
                    print(residents[sel].talk(now_period))
                else:
                    print("编号超出范围")
            except ValueError:
                print("请输入合法数字！")

        elif op == "3":
            show_resident_list(residents,now_period)
            try:
                sel = int(input("选择赠送礼物的居民编号：")) - 1
                if 0 <= sel < len(residents):
                    residents[sel].add_like(10)
                    print(f"赠送礼物成功，当前好感 {residents[sel].like}")
                else:
                    print("编号超出范围")
            except ValueError:
                print("输入不是数字！")

        elif op == "4":
            print(f"任务：{task1.title},{task1.desc},完成奖励好感+{task1.reward_like}")
            confirm = input("是否完成该任务？ y/n：").strip().lower()
            if confirm == "y":
                like_get = task1.finish()
                residents[0].add_like(like_get)
                print(f"任务完成！海莉好感 +{like_get}")

        elif op == "5":
            save_game(residents)

        elif op == "6":
            save_game(residents)
            print("游戏已存档，程序退出。")
            break
        else:
            print("无效选项，请输入1-6之间数字！")

        #推进游戏时间，更新居民需求
        new_time = time_system.next_time()
        print(f"\n>>> 时间流转，现在是【{new_time}】")
        for r in residents:
            r.update_need()

if __name__ == "__main__":
    main()