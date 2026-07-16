import requests
from bs4 import BeautifulSoup
from html import escape

# 請填入您的資訊
TELEGRAM_TOKEN = "8753014955:AAGnXEsrQ4iYaSzo9cLq21mEFTqFGiBsaeU"
CHAT_ID = "8786869493"
WEATHER_API_KEY = "4852e3d2e4e6db68927bb85681bfed27"

def get_weather():
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q=Taipei&appid={WEATHER_API_KEY}&units=metric&lang=zh_tw"
        data = requests.get(url, timeout=10).json()

        temp = data['main']['temp']
        pressure = data['main']['pressure']
        humidity = data['main']['humidity']
        desc = data['weather'][0]['description']

        # 降雨機率 (若無雨則為 0)
        rain_prob = data.get('rain', {}).get('1h', 0)

        # 紫外線概況備註 (免費 API 限制)
        uv_info = "建議採取防曬措施"

        return (f"<b>【今日晨間簡報 - 台北】</b>\n"
                f"• 溫度：{temp}°C\n"
                f"• 濕度：{humidity}%\n"
                f"• 氣壓：{pressure} hPa\n"
                f"• 降雨量(當前)：{rain_prob} mm/hr\n"
                f"• 紫外線概況：{uv_info}\n"
                f"• 概況：{escape(desc)}\n"
                f"• 建議：注意防曬與補充水分。\n\n")
    except Exception as e:
        return f"<b>【天氣資訊】</b>取得失敗: {e}\n\n"

def get_news(topic, count=5):
    try:
        url = f"https://news.google.com/rss/search?q={topic}&hl=zh-TW&gl=TW&ceid=TW:zh-Hant"
        res = requests.get(url, timeout=10)
        soup = BeautifulSoup(res.content, 'xml')
        items = soup.find_all('item')[:count]
        report = f"<b>【{topic}】</b>\n"
        for i, item in enumerate(items, 1):
            title = escape(item.title.text)
            desc = escape(item.description.text[:60]) if item.description else "無"
            report += f"{i}. <b>{title}</b>\n└ {desc}...\n"
        return report + "\n"
    except Exception as e:
        return f"<b>【{topic}】</b>無法更新: {e}\n\n"

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message, "parse_mode": "HTML", "disable_web_page_preview": True}
    res = requests.post(url, data=payload)
    return res.status_code

if __name__ == "__main__":
    msg = get_weather() + get_news("台灣新聞", 5) + get_news("國際新聞", 5)
    status = send_telegram(msg)
    print(f"發送狀態碼: {status}")
