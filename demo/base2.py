import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.get_weather_agent import get_city_weather

user_input = input("请输入一个城市：")

print(get_city_weather(user_input))