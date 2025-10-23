# Pokemon Explorer Project (Using the PokeAPI)
import requests
import json
import os

CACHE_FILE = "pokemon_cache.json"
HISTORY_FILE = "search_history.json"

def initialize_files():
    if not os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "w") as f:
            json.dump({}, f)
    if not os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "w") as f:
            json.dump([], f)

def load_cache():
    with open(CACHE_FILE, "r") as f:
        return json.load(f)

def save_cache(cache):
    with open(CACHE_FILE, "w") as f:
        json.dump(cache,f, indent=4)

def load_history():
    with open(HISTORY_FILE, "r") as f:
        return json.load(f)

def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

def fetch_pokemon(name_or_id):
    cache = load_cache()
    name_or_id = str(name_or_id).lower()

    if name_or_id in cache:
        print(" Loading from cache.........")
        return cache[name_or_id]
    
    url = f"https://pokeapi.co/api/v2/pokemon/{name_or_id}"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        cache[name_or_id] = data
        save_cache(cache)
        return data
    except requests.exceptions.RequestException:
        print(" Error: Could not fetch data. Check your internet connection.")
        return None

def display_pokemon(data):
    if not data:
        return
    
    name = data["name"].title()
    poke_id = data["id"]
    height = data["height"]
    weight = data["weight"]
    types = [t["type"]["name"] for t in data["types"]]
    abilities = [a["ability"]["name"] for a in data["abilities"]]

    print("\n===== Pokemon Info =====")
    print(f" Name: {name} (ID: {poke_id})")
    print(f" Height: {height} | Weight: {weight}")
    print(f" Types: {', '.join(types)}")
    print(f" Abilities: {', '.join(abilities)}")
    print("\n Stats:")
    for stat in data["stats"]:
        print(f"- {stat['stat'] ['name'].capitalize()}: {stat['base_stat']}")

def update_history(name):
    history = load_history()
    history.append(name)
    if len(history) > 10:       #keep only last 10 searches
        history = history[-10:]
    save_history(history)

def view_history():
    history = load_history()
    if not history:
        print(" No search history found.")
        return
    print("\n Last Searches:")
    for i, name in enumerate(history, start=1):
        print(f"{i}. {name.title()}")

def main():
    initialize_files()

    while True:
        print("\n===== Pokemon Explorer =====")
        print("1. Search Pokemon")
        print("2. View Search History")
        print("3. Exit")

        choice = input(" Enter choice (1-3):").strip()

        if choice == "1":
            name_or_id = input(" Enter Pokemon name or ID: ").strip()
            data = fetch_pokemon(name_or_id)
            if data:
                display_pokemon(data)
                update_history(data["name"])
        elif choice == "2":
            view_history()
        elif choice == "3":
            print(" Goodbye!")
            break
        else:
            print(" Invalid choice. Try again.")

if __name__ == "__main__":
    main()