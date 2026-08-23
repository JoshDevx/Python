sample_articles = [
    {
        "title": "python logra nuevo exito",
        "source": {"name": "TechNews"},
        "description": "Gran noticia",
        "category": "Economia",
    },
    {
        "title": "  La IA generativa   llega al agro  ",
        "source": {"name": "AgroDigital"},
        "description": "Sensores y modelos predictivos en campo",
        "category": "Tecnologia",
    },
    {
        "title": "El BCR",  # mantiene la tasa de referencia
        "source": {"name": "Gestion"},
        "description": "",
        "category": "Economia",
    },
    {
        "title": "Nueva version de FastAPI acelera despliegues",
        "source": {"name": "DevWeekly"},
        "description": "Mejoras en validacion y rendimiento",
        "category": "Tecnologia",
    },
    {
        "title": "PYTHON LOGRA NUEVO EXITO",
        "source": {"name": "TechNews"},
        "description": "Gran noticia",
        "category": "Tecnologia",
    },
    {
        "title": "Exportaciones agricolas crecen 12% en el trimestre",
        "source": {"name": "Andina"},
        "description": None,
        "category": "Economia",
    },
    {
        "title": "Cusco recibe record de visitantes",
        "source": {"name": "El Comercio"},
        "description": "Cifras del sector turismo",
        "category": "Turismo",
    },
]


def extract_titles_traditional(articles):
    """Extrae solo los titulos usando for"""
    titles = []
    for article in articles:
        if len(article["title"]) > 10:
            titles.append(article["title"])
    return titles


print(extract_titles_traditional(sample_articles))
print("==========")


def extract_titles_comprehension(articles):
    """Extrae solo los titulos usando comprehension"""
    return [article["title"] for article in articles if len(article["title"]) > 10]


def extract_title_summaries(articles):
    return {article["title"]: article["description"] for article in articles}


def extract_source(articles):
    return {
        article["source"]["name"]
        for article in articles
        if article.get("source") and article.get("source").get("name")
    }


def categorize_traditional(articles):
    sources = extract_source(articles)
    results = {}

    for source in sources:
        if source not in results:
            results[source] = []

        for article in articles:
            if source == article.get("source").get("name"):
                results[source].append(article)

    return results


def categorize_comprehension(articles):
    sources = extract_source(articles)
    return {
        source: [
            article
            for article in articles
            if source == article.get("source").get("name")
        ]
        for source in sources
    }


print(extract_titles_comprehension(sample_articles))
print("==========")
print(extract_title_summaries(sample_articles))
print("==========")
print(extract_source(sample_articles))
print("==========")
print(categorize_traditional(sample_articles))
print("==========")
print(categorize_comprehension(sample_articles))