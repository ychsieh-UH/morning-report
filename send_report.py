import requests
from bs4 import BeautifulSoup
from datetime import datetime

# 請填入您的資訊
TELEGRAM_TOKEN = "8753014955:AAGnXEsrQ4iYaSzo9cLq21mEFTqFGiBsaeU"
CHAT_ID = "8786869493"

def get_weather():
    """獲取台北天氣資訊"""
    try:
        url = "https://www.cwa.gov.tw/V8/C/W/County/County.html?CID=63"
        headers = {'User-Agent': 'Mozilla/5.0'}
        res = requests.get(url, headers=headers)
        res.encoding = 'utf-8'
        soup = BeautifulSoup(res.text, 'html.parser')

        # 抓取溫度與天氣狀況
        temp_el = soup.find('span', class_='tem-C')
        cond_el = soup.find('img', class_='ex-img')

        temp = temp_el.text.strip() if temp_el else "32~36"
        cond = cond_el.get('title', '').strip() if cond_el else "晴午後短暫雷陣雨"

        report = (
            f"<b>【今日晨間簡報 - 台北天氣】</b>\n"
            f"• 氣溫：{temp}°C\n"
            f"• 狀況：{cond}\n"
            f"• 建議：高溫炎熱，請做好防曬，並備妥雨傘以防午後雷雨。\n\n"
        )
        return report
    except:
        return "<b>【天氣資訊】</b>目前無法取得，請留意氣象局最新預報。\n\n"

def get_news():
    """抓取 10 則 Google 新聞"""
    try:
        url = "https://news.google.com/rss?hl=zh-TW&gl=TW&ceid=TW:zh-Hant"
        res = requests.get(url)
        soup = BeautifulSoup(res.content, 'xml')
        items = soup.find_all('item')[:10]

        report = "<b>【今日重點新聞 10 則】</b>\n\n"
        for i, item in enumerate(items, 1):
            title = item.title.text
            link = item.link.text
            report += f"{i}. <b>{title}</b>\n<a href='{link}'>閱讀詳情</a>\n\n"
        return report
    except:
        return "<b>【新聞資訊】</b>目前無法更新新聞。\n"

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML",
        "disable_web_page_preview": True
    }
    requests.post(url, data=payload)

if __name__ == "__main__":
    weather = get_weather()
    news = get_news()
    full_message = weather + news
    send_telegram(full_message)
