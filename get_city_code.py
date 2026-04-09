import pandas as pd

def get_city_code(city: str) -> str:
    """从当前目录下的Amap_adcode_citycode.xlsx文件中获取城市的adcode"""
    df = pd.read_excel("Amap_adcode_citycode.xlsx")
    matches = df[df["city"].str.contains(city)]
    city_adcode = ''
    if not matches.empty:
        city_adcode = matches.iloc[0]["adcode"]
    return city_adcode