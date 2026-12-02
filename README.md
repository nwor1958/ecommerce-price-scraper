# 🛒 E-Commerce Price & Stock Web Scraper

[PT] Pipeline automatizado de web scraping (ETL) em Python com Requests, BeautifulSoup4 e Pandas para extrair, limpar e estruturar dados de catálogos de e-commerce em CSV e JSON prontos para análise e BI.
[ES] Pipeline automatizado de web scraping (ETL) en Python con Requests, BeautifulSoup4 y Pandas para extraer, limpiar y estructurar datos de catálogos de comercio electrónico en CSV y JSON listos para análisis y BI.
[EN] Automated web scraping pipeline (ETL) in Python using Requests, BeautifulSoup4, and Pandas to extract, clean, and structure e-commerce catalog data into CSV and JSON datasets ready for analytics and BI.

---

## 🇧🇷 Português

### 📌 Sobre o Projeto
O **E-Commerce Price & Stock Web Scraper** é um coletor automatizado de dados web desenvolvido em Python para extrair informações de produtos (título, preço, disponibilidade em estoque, avaliação e URL) em catálogos com paginação. O projeto foi estruturado com foco em limpeza de dados, resiliência em requisições HTTP e exportação padronizada para fluxos de análise de dados e *Business Intelligence*.

### 🚀 Funcionalidades e Diferenciais
- **Paginação Dinâmica:** Percorre múltiplas páginas do catálogo automaticamente resolvendo URLs relativas com `urljoin`.
- **Higienização e Resiliência a Encoding:** Utiliza expressões regulares (`re`) para isolar valores numéricos (`float`) e contornar falhas de codificação, além de normalizar textos de estoque e mapear avaliações para inteiros.
- **Requisições HTTP Resilientes:** Configura cabeçalhos `User-Agent`, controle de `timeout` e registro estruturado de logs para rastrear falhas de rede.
- **Deduplicação e Exportação Dupla:** Remove registros duplicados com `Pandas` e gera arquivos `products.csv` e `products.json` prontos para consumo.

### 🛠️ Stack Tecnológica
- **Linguagem:** Python 3.10+
- **Coleta e Parsing HTTP:** `requests` & `BeautifulSoup4`
- **Processamento de Dados:** `pandas` & `re` (expressões regulares)
- **Observabilidade:** `logging`

---

## 🇪🇸 Español

### 📌 Sobre el Proyecto
El **E-Commerce Price & Stock Web Scraper** es un extractor automatizado de datos web desarrollado en Python para recolectar información de productos (título, precio, disponibilidad de stock, calificación y URL) en catálogos con paginación. El proyecto está diseñado con enfoque en limpieza de datos, peticiones HTTP resilientes y exportación estructurada para análisis de datos y *Business Intelligence*.

### 🚀 Funcionalidades y Diferenciales
- **Paginación Dinámica:** Recorre múltiples páginas del catálogo de forma automática resolviendo enlaces relativos mediante `urljoin`.
- **Limpieza de Datos y Manejo de Encoding:** Emplea expresiones regulares (`re`) para extraer valores numéricos (`float`) y corregir problemas de codificación, normalizando textos de stock y convirtiendo reseñas a enteros.
- **Peticiones HTTP Resilientes:** Incluye cabeceras `User-Agent`, control de `timeout` y registro estructurado con `logging` para diagnosticar errores.
- **Deduplicación y Exportación Dual:** Elimina duplicados con `Pandas` y exporta los resultados limpios en `products.csv` y `products.json`.

### 🛠️ Stack Tecnológico
- **Lenguaje:** Python 3.10+
- **Peticiones y Parsing HTML:** `requests` & `BeautifulSoup4`
- **Procesamiento de Datos:** `pandas` & `re` (expresiones regulares)
- **Observabilidad:** `logging`

---

## 🇺🇸 English

### 📌 About the Project
The **E-Commerce Price & Stock Web Scraper** is an automated web data extraction pipeline built in Python to collect product records (title, price, stock availability, rating, and URL) across paginated catalogs. It is engineered around clean data transformation, resilient HTTP requests, and structured exports for analytics and *Business Intelligence* workflows.

### 🚀 Key Features & Differentiators
- **Dynamic Pagination:** Iterates through catalog pages automatically by resolving relative links with `urljoin`.
- **Data Cleaning & Encoding Resilience:** Uses regular expressions (`re`) to parse numeric prices (`float`) and handle encoding artifacts, while normalizing stock strings and mapping ratings to integers.
- **Resilient HTTP Requests:** Configures `User-Agent` headers, request timeouts, and structured `logging` to trace network or parsing errors.
- **Deduplication & Dual Export:** Drops duplicate entries via `Pandas` and exports clean `products.csv` and `products.json` files.

### 🛠️ Tech Stack
- **Language:** Python 3.10+
- **HTTP & HTML Parsing:** `requests` & `BeautifulSoup4`
- **Data Processing:** `pandas` & `re` (regular expressions)
- **Observability:** `logging`

---

## 📁 Como Executar o Projeto / Cómo Ejecutar / How to Run

1. **Clone o repositório / Clona el repositorio / Clone the repo:**
   ```bash
   git clone [https://github.com/nwor1958/ecommerce-price-scraper.git](https://github.com/nwor1958/ecommerce-price-scraper.git)
   cd ecommerce-price-scraper
