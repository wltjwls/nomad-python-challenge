# BLUEPRINT | DONT EDIT

import requests

movie_ids = [
    238, 680, 550, 185, 641, 515042, 152532, 120467, 872585, 906126, 840430
]

# /BLUEPRINT

# 👇🏻 YOUR CODE 👇🏻:

for movie_id in movie_ids:
    movie = f"https://nomad-movies-2.nomadcoders.workers.dev/movies/{movie_id}"
    response = requests.get(movie)
    data = response.json()
    print("제목 = ",data["title"])
    print("줄거리 = ",data["overview"])
    print("평점 = ",data["vote_average"],"\n")
