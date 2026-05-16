import random
from dataclasses import dataclass

@dataclass
class Vector2:
  x: float
  y: float

@dataclass
class City:
  name: str
  country: str
  population: int
  coordinates: Vector2

cities = []

fake_city_names = [
  "Aldoria", "Brighthaven", "Crestfall", "Dunemar", "Eldermoor",
  "Frostwick", "Goldspire", "Highmere", "Ironvale", "Jadewood",
  "Kingsport", "Lunaris", "Mistford", "Northpass", "Oakshade",
  "Pinewatch", "Queensreach", "Riverhold", "Silverkeep", "Thornfield",
  "Umberfall", "Valewind", "Westhaven", "Xanford", "Yarrowdale",
  "Zephyr Bay", "Ashbourne", "Blackridge", "Copperhill", "Driftwood",
  "Eastcliff", "Fairwater", "Graystone", "Harborview", "Ivydale",
  "Juniper", "Kestrel Point", "Lakegrove", "Mooncliff", "Nobleford",
  "Opalridge", "Port Ember", "Quartz Bay", "Red Hollow", "Stonebridge",
  "Timbercrest", "Unity Falls", "Verdant Bay", "Willowbrook", "Zenith City"
]

countries = [
  "USA", "Canada", "Brazil", "Germany", "Japan",
  "Australia", "France", "India", "South Africa", "Norway"
]

fake_city_names_sample = random.sample(fake_city_names, 50)
for city in fake_city_names_sample:
  country = random.choice(countries)
  population = random.randint(5000, 1_200_000)
  coordinates = Vector2(random.uniform(-50, 50), random.uniform(-50, 50))

  cities.append(City(city, country, population, coordinates))

print("Cities to name population:\n")

city_population = {city.name: city.population for city in cities}
print(city_population)

print("\nCities with population over 1M:\n")

cities_over_1m = [city.name for city in cities if city.population > 1_000_000]
print(cities_over_1m)

print ("\nSort them by decreasing population:\n")

cities_sorted = sorted(cities, key=lambda city: city.population, reverse=True)
for city in cities_sorted:
  print(f"City: {city.name} population: {city.population}")