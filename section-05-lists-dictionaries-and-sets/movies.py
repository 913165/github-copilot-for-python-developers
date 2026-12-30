movies = [
    {"title": "The Blue Door", "year": 2019, "rating": 7.9},
    {"title": "Night Train", "year": 2022, "rating": 8.6},
    {"title": "Lost Island", "year": 2024, "rating": 8.2},
]

print(movies[0]["title"])

for movie in movies:
    print(f'{movie["title"]} ({movie["year"]}): {movie["rating"]}')

for movie in movies:
    if movie["rating"] > 8:
        print(movie["title"])
