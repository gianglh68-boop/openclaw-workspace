import requests
from bs4 import BeautifulSoup
import json
import os

def get_yahoo_news():
    url = "https://news.yahoo.co.jp/categories/life"
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        news_items = []
        # Cấu trúc Yahoo News có thể thay đổi, đây là logic cơ bản
        links = soup.select('a[class^="sc-"]') 
        for link in links[:5]: # Lấy 5 tin đầu
            title = link.get_text()
            href = link.get('href')
            if title and href:
                news_items.append({"title": title, "url": href, "source": "Yahoo News"})
        return news_items
    except Exception as e:
        return []

def main():
    # Trong môi trường OpenClaw, mình sẽ dùng chính model AI để dịch và tóm tắt
    # Ở đây script chỉ thu thập dữ liệu thô
    news = get_yahoo_news()
    print(json.dumps(news, ensure_ascii=False))

if __name__ == "__main__":
    main()
