# slang_agent.py

class InternetSlangTranslatorAgent:
    def __init__(self):
        self.dictionary = {
            "赋能": "给你打个鸡血/把你推上去干活（还得你自己动）",
            "沉淀": "把学到的东西收起来放好，别让它消失在会议里",
            "打法": "具体怎么做的套路/策略（不是口号，是行动指南）",
            "闭环": "再跑一圈确认结果、总结一下，然后继续下一轮（像回圈升级）",
            "对齐": "把大家的理解\"强行拧到同一个版本\"，否则谁都别谈继续干",
            "颗粒度": "把话说细到能执行的程度; 不够细=你在偷懒和逃避责任",
            "抓手": "给一个真正能上手推进的落地点，别拿愿景当工具",
            "心智": "让别人脑子里自动记住你的那套叙事; 不服就再灌一遍洗一遍",
        }

    def translate(self, text: str) -> str:
        # 简单替换：输入里出现哪个词，就把它替换成大白话
        for slang, plain in self.dictionary.items():
            text = text.replace(slang, plain)
        return text


def main():
    agent = InternetSlangTranslatorAgent()
    print("互联网黑话翻译 Agent 已上线。输入一句话回车翻译（输入 q 退出）。")

    while True:
        s = input("你说：").strip()
        if s.lower() == "q":
            print("拜拜～")
            break

        out = agent.translate(s)
        print("翻译：", out)


if __name__ == "__main__":
    main()