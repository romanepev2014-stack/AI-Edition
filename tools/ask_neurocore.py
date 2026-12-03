
import requests

API = "https://ru.wikipedia.org/w/api.php"

print("=" * 42)
print("       NEUROCORE v0.1")
print("       Knowledge Interface")
print("=" * 42)
print("Напиши вопрос или exit для выхода.\n")

while True:
    question = input("Ты > ").strip()

    if question.lower() in ("exit", "выход"):
        print("NEUROCORE > До встречи!")
        break

    if not question:
        continue

    try:
        response = requests.get(
            API,
            params={
                "action": "query",
                "format": "json",
                "list": "search",
                "srsearch": question,
                "srlimit": 3,
            },
            headers={
                "User-Agent": "NEUROCORE/0.1 (local research project)"
            },
            timeout=15,
        )
        response.raise_for_status()

        results = response.json()["query"]["search"]

        if not results:
            print("NEUROCORE > Ничего не нашёл.")
            continue

        print("\nNEUROCORE > Вот что удалось найти:\n")

        for item in results:
            print(f"• {item['title']}")
            print(item["snippet"].replace("<span class=\"searchmatch\">", "")
                  .replace("</span>", "").replace("<b>", "").replace("</b>", ""))
            print()

    except requests.RequestException as error:
        print(f"NEUROCORE > Ошибка подключения: {error}")
