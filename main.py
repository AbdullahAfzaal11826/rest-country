import sys
import requests

BASE_URL = "https://restcountries.com/v3.1"

def get_country(name):
    # Bad input check
    if not name.strip():
        print("Error: country name cannot be empty.")
        return None

    try:
        # Removed fullText=true to allow fuzzy, case-insensitive, and partial matching
        response = requests.get(f"{BASE_URL}/name/{name}", timeout=6)
    except requests.exceptions.Timeout:
        print(f"Error: request timed out for '{name}'. Try again.")
        return None
    except requests.exceptions.ConnectionError:
        print("Error: no internet connection.")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Error: request failed: {e}")
        return None

    if response.status_code == 404:
        print(f"Error: '{name}' not found.")
        return None
    if response.status_code != 200:
        print(f"Error: API returned status {response.status_code}")
        return None

    country_list = response.json()

    if not country_list:
        print(f"Error: no data returned for '{name}'")
        return None

    return country_list[0]

def show_country(country):
    name       = country["name"]["common"]
    capital    = country.get("capital", ["N/A"])[0]
    population = country.get("population", 0)
    area       = country.get("area", 0)
    region     = country.get("region", "N/A")
    languages  = ", ".join(country.get("languages", {}).values())
    currencies = ", ".join(v.get("name", "N/A")
                           for v in country.get("currencies", {}).values())

    print(f"\nName:       {name}")
    print(f"Capital:    {capital}")
    print(f"Population: {population:,}")
    print(f"Area:       {area:,} km²")
    print(f"Region:     {region}")
    print(f"Languages:  {languages}")
    print(f"Currencies: {currencies}")
    print("-" * 40)

def compare(names):
    for name in names:
        print(f"Fetching {name}...")
        c = get_country(name)
        if c:
            show_country(c)
        else:
            print(f"Skipping '{name}' due to fetch error.\n" + "-" * 40)

if len(sys.argv) < 2:
    print("Usage: python main.py <Country1> [Country2 ...]")
    print("Example: python main.py Pakistan Germany Nigeria")
    sys.exit(1)

compare(sys.argv[1:])
