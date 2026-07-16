import requests
from bs4 import BeautifulSoup

# 請填入您的資訊
TELEGRAM_TOKEN = "8753014955:AAGnXEsrQ4iYaSzo9cLq21mEFTqFGiBsaeU"
CHAT_ID = "8786869493"
WEATHER_API_KEY = "4852e3d2e4e6db68927bb85681bfed27"

def get_weather():
    """獲取天氣資訊，預設台北"""
    try:
        # 改用經緯度固定為台北，避免雲端伺服器位置導致判斷錯誤
        city = "Taipei"
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=zh_tw"
        data = requests.get(url).json()

        temp = data['main']['temp']
        pressure = data['main']['pressure']
        humidity = data['main']['humidity']
        desc = data['weather'][0]['description']

        return (f"<b>【今日晨間簡報 - 台北】</b>\n"
                f"• 溫度：{temp}°C\n• 濕度：{humidity}%\n"
                f"• 氣壓：{pressure} hPa\n• 概況：{desc}\n"
                f"• 建議：注意防曬與補充水分。\n\n")
    except:
        return "<b>【天氣資訊】</b>目前無法取得，請檢查 API Key。\n\n"

def get_news(topic, count=5):
    """抓取新聞並提供標題與簡短內容預覽"""
    try:
        url = f"https://news.google.com/rss/search?q={topic}&hl=zh-TW&gl=TW&ceid=TW:zh-Hant"
        res = requests.get(url)
        soup = BeautifulSoup(res.content, 'xml')
        items = soup.find_all('item')[:count]

        report = f"<b>【{topic}重點新聞】</b>\n"
        for i, item in enumerate(items, 1):
            title = item.title.text
            # 嘗試抓取描述作為摘要
            desc = item.description.text if item.description else "無摘要內容"
            report += f"{i}. <b>{title}</b>\n└ 摘要：{desc[:100]}...\n"
        return report + "\n"
    except:
        return f"<b>【{topic}新聞】</b>無法更新。\n\n"

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message, "parse_mode": "HTML", "disable_web_page_preview": True}
    requests.post(url, data=payload)

if __name__ == "__main__":
    weather = get_weather()
    tw_news = get_news("台灣新聞", 5)
    intl_news = get_news("國際新聞", 5)
    send_telegram(weather + tw_news + intl_news)
