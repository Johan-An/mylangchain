from agents.get_weather_agent import get_city_weather
import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox

# ------------------- GUI 界面 -------------------
root = tk.Tk()
root.title("城市天气查询工具")
root.geometry("500x300")

# 标签
label = ttk.Label(root, text="请输入城市名称：", font=("微软雅黑", 12))
label.pack(pady=10)

# 输入框
entry = ttk.Entry(root, font=("微软雅黑", 12), width=30)
entry.pack(pady=5)

# 结果框
result_text = tk.Text(root, height=8, width=45, font=("微软雅黑", 11))
result_text.pack(pady=10)

# ------------------- 查询函数 -------------------
def search_weather():
    city = entry.get().strip()
    if not city:
        messagebox.showwarning("提示", "请输入城市名称")
        return

    # 清空结果
    result_text.delete(1.0, tk.END)

    # 查询天气
    weather = get_city_weather(city=city)

    result_text.insert(tk.END, weather)

    # 模糊匹配
    # matches = df[df["city"].str.contains(city, na=False)]

    # if matches.empty:
    #     result_text.insert(tk.END, f"❌ 未找到：{city}\n")
    # else:
    #     result_text.insert(tk.END, f"✅ 找到 {len(matches)} 条结果：\n\n")
    #     for _, row in matches.iterrows():
    #         result_text.insert(
    #             tk.END,
    #             f"城市：{row['city']}\nADcode：{row['adcode']}\nCityCode：{row['citycode']}\n\n"
    #         )

# 查询按钮
btn = ttk.Button(root, text="开始查询", command=search_weather)
btn.pack(pady=5)

# 回车也能查询
entry.bind("<Return>", lambda event: search_weather())

# 启动界面
root.mainloop()