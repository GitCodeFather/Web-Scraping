import requests
from bs4 import BeautifulSoup


KEYWORDS = ['дизайн', 'фото', 'web', 'python']

response = requests.get('https://habr.com/ru/articles/')
soup = BeautifulSoup(response.text, 'html.parser')

articles = soup.find_all('article')


for article in articles:
    text = article.get_text(' ', strip=True).lower()

    for word in KEYWORDS:
        if word.lower() in text:
            date = article.find('time')['datetime'][:10]
            title = article.find('h2').text.strip()
            link = 'https://habr.com' + article.find('h2').find('a')['href']
            # --- код основного задания ---
            print(f'{date} - {title} - {link}')

            article_response = requests.get(link)
            article_soup = BeautifulSoup(article_response.text, 'html.parser')
            article_body = article_soup.find('div', class_='article-formatted-body')

            filename = title.replace('/', '-').replace(':', '-') + '.txt'

            with open(filename, 'w', encoding='utf-8') as file:
                file.write(article_body.get_text('\n'))

            break
