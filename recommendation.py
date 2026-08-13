movies = {
    "action": ["Avengers", "John Wick", "War"],
    "comedy": ["3 Idiots", "Hera Pheri", "Welcome"],
    "horror": ["The Conjuring", "Bhool Bhulaiyaa", "Annabelle"],
    "romance": ["Jab We Met", "Titanic", "Veer-Zaara"]
}

print("Welcome to Movie Recommendation System!")

genre = input("Enter your favourite genre (action/comedy/horror/romance): ")

if genre in movies:
    print("\nRecommended movies:")
    for movie in movies[genre]:
        print("-", movie)
else:
    print("Sorry, this genre is not available.")