articles = [
    {
        "title": "The Solar System",
        "content": "Earth is one of eight planets orbiting the Sun.",
    },
    {
        "title": "Growing a Garden",
        "content": "Plants need sunlight, water, and healthy soil to grow.",
    },
    {
        "title": "Python Programming",
        "content": "Python uses lists, loops, and functions to organize code.",
    },
    {
        "title": "Ocean Life",
        "content": "Whales, fish, and sea turtles live in ocean habitats.",
    },
    {
        "title": "Weather and Clouds",
        "content": "Clouds form when water vapor cools in the atmosphere.",
    },
]


def search_articles(article_list, keyword):
    """Return articles whose title or content contains the keyword."""
    matches = []
    # TODO: Search each article and add matching articles to matches.
    return matches


def main():
    keyword = input("Enter a keyword to search: ").strip()
    results = search_articles(articles, keyword)

    if results:
        for article in results:
            print(f"\n{article['title']}")
            print(article["content"])
    else:
        print("No matching articles found.")


if __name__ == "__main__":
    main()
