import os

ENTRY = "Simmer pork bones 2h with ginger/garlic, season 400ml broth with 2 tbsp soy tare, black-garlic oil, cook thin ramen 90s, top with chashu, 6-min egg, scallion, torch chashu so fat melts into soup."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
