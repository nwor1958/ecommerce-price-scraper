import logging
import re
from typing import Dict, List, Optional
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

#configuração de logs para acompanhamento da execução
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

BASE_URL = "https://books.toscrape.com/catalogue/"
START_URL = "https://books.toscrape.com/catalogue/page-1.html"

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five":5
}

def fetch_page(url: str, timeout: int = 10) -> Optional[BeautifulSoup]:
    """Faz a requisição HTTP e retorna o objeto BeautifulSoup"""
    headers = {
        "User-Agent":(
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
            "AppleWebKit/537.36 (KHTML, like Gecko)"
            "Chrome/128.0.0.0 Safari/537.36"
        )
    }
    try: 
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
        response.enconding = "utf-8"
        return BeautifulSoup(response.text, "html.parser")
    except requests.ResquestException as exc: 
        logging.error(f"Erro ao acessar {url}: {exc}")
        return None

def parse_price(raw_price: str) -> float:
    """Remove símbolos monetários e converte o preço para float"""
    match = re.search(r"\d+(?:\.\d+)?", raw_price)
    return float(match.group()) if match else 0.0

def parse_stock(raw_stock: str) -> str:
    """ Limpa espaços extras do textos de disponibilidade"""
    return " ".join(raw_stock)

def extract_books_from_soup(soup: BeautifulSoup, page_url: str) -> List[Dict]:
    """ Extrai os dados estruturados de todos os produtos da página"""
    items = []
    articles = soup.select("article.product_pod")

    for articles in articles: 
        title_tag = articles.select_one("h3 a")
        price_tag = articles.select_one("p.price_color")
        stock_tag = articles.select_one("p.instock_availability")
        rating_tag = articles.select_one("p.star-rating")

        title = title_tag["title"].strip()if title_tag and title_tag.has_attr("title") else "N/A"
        relative_link = title_tag["href"] if title_tag and title_tag.has_attr("href") else " "
        product_url = urljoin(page_url, relative_link)

        raw_price = price_tag.get_text(strip=True) if price_tag else "0"
        price_gbp = parse_price(raw_price)

        raw_stock = stock_tag.get_text() if stock_tag else "Unknown" 
        availability = parse_stock(raw_stock)
        in_stock = "in stock" in availability.lower()

        rating_classes = rating_tag.get("class", []) if rating_tag else []
        rating_word = next((c for c in rating_classes if c in RATING_MAP), None)
        rating = RATING_MAP.get(rating_word, 0)

        items.append(
            {
                "title": title,
                "price-gbp": price_gbp,
                "in_stock": in_stock, 
                "availability_detail": availability,
                "rating_stars": rating,
                "product_url": product_url
            }
        )
    return items

def scraper_catalog(max_pages: int = 3) -> pd.DataFrame: 
    """Percorre múltiplas páginas do catálogo e retorna um DataFrame limpo"""
    all_products: List[Dict] = []
    current_url: Optional[str] = START_URL
    page_count = 0

    while current_url and page_count < max_pages:
        page_count += 1
        logging.info(f"Extraindo página {page_count}: {current_url}")
        soup = fetch_page(current_url)
        if not soup: 
            break

        page_items = extract_books_from_soup(soup, current_url)
        all_products.extend(page_items)

        next_btn = soup.select_one("li.next a")
        current_url = urljoin(current_url, next_btn["href"]) if next_btn else None

    df = pd.DataFrame(all_products)
    if not df.empty:
        df.drop_duplicates(subset=["product_url"], inplace=True)
        df.reset_index(drop=True, inplace=True)
    return df

def export_data(df: pd.DataFrame, csv_path: str = "products.csv", json_path: str = "products.json") -> None:
    """ Exporta dados limpos pra csv e json"""
    if df.empty:
        logging.warning("Nenhum dado extraído para exportar")
        return

    df.to_csv(csv_path, index=False, encoding="utf-8")
    df.to_json(json_path, orient="records", indent=2, force_ascii=False)
    logging.info(f"Exportados {len(df)} registros para '{csv_path}' e '{json_path}'.")

if __name__=="__main__": 
    dataframe = scraper_catalog(max_pages=3)
    export_data(dataframe)
