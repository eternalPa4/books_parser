import requests
from bs4 import BeautifulSoup
import csv

rating_map = {
    'One': '⭐ (1)',
    'Two': '⭐⭐ (2)',
    'Three': '⭐⭐⭐ (3)',
    'Four': '⭐⭐⭐⭐ (4)',
    'Five': '⭐⭐⭐⭐⭐ (5)'
}

url = "https://books.toscrape.com/"

def parse_books(max_books = 20) -> list:

    data = []
    page = 1

    while len(data) < max_books:
        if page == 1:
            page_url = url
        else:
            page_url = f"https://books.toscrape.com/catalogue/page-{page}.html"

        response = requests.get(page_url, timeout=10)
        response.encoding = 'utf-8'
        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.find_all('article', class_='product_pod')
        if not books:
            break

        for book in books:
            if len(data) >= max_books:
                break

            title_tag = book.find('h3').find('a')
            title = title_tag.get('title') if title_tag else "Названия нет"

            price_tag = book.find('p', class_='price_color')
            price = price_tag.text if price_tag else "Нет цены"

            rating_tag = book.find('p', class_='star-rating')
            if rating_tag:
                classes = rating_tag.get('class', [])
                rating_raw = classes[1] if len(classes) > 1 else "Оценки нет"
            else:
                rating_raw = "Оценки нет"

            rating_display = rating_map.get(rating_raw, rating_raw)

            print(f" {title} | {price} | {rating_display}")

            data.append({
                'title': title,
                'price': price,
                'rating': rating_display
            })
        page += 1

    return data

def save_to_csv(data):
    with open('books.csv', 'w', newline='', encoding='utf-8-sig') as f:  
        writer = csv.DictWriter(f, fieldnames=['title', 'price', 'rating'])
        writer.writeheader()
        writer.writerows(data)
    print(f"Сохранено {len(data)} книг в books.csv")

def main():
    data = parse_books()
    save_to_csv(data)

if __name__ == "__main__":
    main()