import requests
from bs4 import BeautifulSoup

# 請填入您的資訊
TELEGRAM_TOKEN = "8753014955:AAGnXEsrQ4iYaSzo9cLq21mEFTqFGiBsaeU"
CHAT_ID = "8786869493"
WEATHER_API_KEY = "4852e3d2e4e6db68927bb85681bfed27" # 

def get_location():
    """透過 IP 判定所在地"""
    try:
        res = requests.get("http://ip-api.com/json/")
        data = res.json()
        return data.get("city", "Taipei"), data.get("country", "Taiwan")
    except:
        return "Taipei", "Taiwan"

def get_weather(city):
    """獲取指定城市的天氣資訊"""
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=zh_tw"
        data = requests.get(url).json()
        temp = data['main']['temp']
        pressure = data['main']['pressure']
        humidity = data['main']['humidity']
        desc = data['weather'][0]['description']

        report = (f"<b>【今日晨間簡報 - {city}】</b>\n"
                  f"• 溫度：{temp}°C\n• 濕度：{humidity}%\n"
                  f"• 氣壓：{pressure} hPa\n• 狀況：{desc}\n\n")
        return report
    except:
        return f"<b>【{city} 天氣】</b>無法取得詳細資訊。\n\n"

def get_news(query, count=5):
    """抓取新聞並分組"""
    try:
        url = f"https://news.google.com/rss/search?q={query}&hl=zh-TW&gl=TW&ceid=TW:zh-Hant"
        res = requests.get(url)
        soup = BeautifulSoup(res.content, 'xml')
        items = soup.find_all('item')[:count]
        report = f"<b>【{query}重點新聞】</b>\n"
        for i, item in enumerate(items, 1):
            report += f"{i}. <a href='{item.link.text}'>{item.title.text}</a>\n"
        return report + "\n"
    except:
        return f"<b>【{query}新聞】</b>無法更新。\n\n"

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message, "parse_mode": "HTML"}
    requests.post(url, data=payload)

if __name__ == "__main__":
    city, country = get_location()
    weather = get_weather(city)
    taiwan_news = get_news("台灣", 5)
    intl_news = get_news("國際", 5)

    send_telegram(weather + taiwan_news + intl_news)
