# import time
from dataclasses import dataclass

import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent

# from pprint import pprint


base_page = "https://habr.com"
main_page = "https://habr.com/ru/articles/top/daily/"


def get_url_html(url: str):
    res = requests.get(url, headers={"User-Agent": UserAgent().google})
    # time.sleep(2.0)
    return res.text


def get_soup(html_text: str) -> BeautifulSoup:
    return BeautifulSoup(html_text, "lxml")


def get_article_text(url: str):
    html = get_url_html(url)
    soup = get_soup(html)
    p_all_soup = soup.find("div", class_="article-body").find_all("p")
    p_text = []
    for p_soup in p_all_soup:
        p_text.append(p_soup.get_text())
    return "\n\n".join(p_text)


@dataclass
class ArticleData:
    title: str
    views: str
    # url: str
    # text: str


def get_all_habr_posts(soup: BeautifulSoup) -> list[ArticleData]:
    posts_data = []
    all_articles_soup = soup.find_all(
        "article", class_="tm-articles-list__item"
    )
    for article_soup in all_articles_soup:
        article_title = (
            article_soup.find("a", class_="tm-title__link").find("span").text
        )
        article_views = article_soup.find(
            "span", class_="tm-icon-counter__value"
        ).text
        # root_url = article_soup.find("a", class_="tm-title__link").get("href")
        # article_url = f"{base_page}{root_url}"
        # article_text = get_article_text(article_url)
        posts_data.append(
            ArticleData(
                title=article_title,
                views=article_views,
                # url=article_url,
                # text=article_text,
            )
        )
    return posts_data


def main():
    html = get_url_html(main_page)
    soup = get_soup(html)
    posts = get_all_habr_posts(soup)
    # pprint(posts)
    # print(f"{posts}")
    for num, article in enumerate(posts, start=1):
        print(f"{num}. {article.title} | Просмотры: {article.views}")


if __name__ == "__main__":
    main()
