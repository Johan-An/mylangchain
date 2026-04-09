from dotenv import load_dotenv
from get_city_code import get_city_code
from langchain.tools import tool
import requests
import os

load_dotenv()

@tool
def get_weather_fake(city: str) -> str:
    """获取城市的天气信息（模拟）"""
    return f"{city}的天气: 晴朗, 温度: 25℃, 湿度: 60%"

@tool
def get_weather_real(city: str) -> str:
    """获取城市的天气信息"""
    city_adcode = get_city_code(city)
    if not city_adcode:
        return f"未找到 {city} 的天气信息"

    url = f"https://restapi.amap.com/v3/weather/weatherInfo?city={city_adcode}&key={os.getenv('AMAP_API_KEY')}"
    response = requests.get(url)
    data = response.json()
    
    # return f    """获取指定城市的天气信息（模拟）"""
    """格式: {city}的天气: {weather}, 温度: {temperature}, 湿度: {humidity}"""
    weather_data = {
        "city": f"{city}的天气: {data['lives'][0]['weather']}, 温度: {data['lives'][0]['temperature']}, 湿度: {data['lives'][0]['humidity']}"
    }
    return weather_data.get("city", f"未找到 {city} 的天气信息")
        
