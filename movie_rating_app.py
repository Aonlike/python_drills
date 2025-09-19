movies = {
    "Kantara": [1, 2, 3, 4, 5],
    "Mortal Kombat": [1, 2, 3, 4, 5],
    "Tron:Ares": [1, 2, 3, 4, 5],
    "Kraken": [1, 2, 3, 4, 5],
    "Play Dirty": [1, 2, 3, 4, 5],
}

def add_movie():
    title = input("Enter a movie name to add: ")
    if title not in movies:
        movies[title] = []
        print(f"'{title}' was added to the list.")
    else:
        print("Movie already exists.")

def rate_movie():
    title = input("Enter a movie title to rate: ")
    if title in movies:
        try:
            rating = int(input("Enter a rating (1 to 5): "))
            if 1 <= rating <= 5:
                movies[title].append(rating)
                print(" Rating added.")
            else:
                print(" Rating must be between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    else:
        print(" Movie not found.")

def view_ratings():
    title = input("Enter a movie title to view its average rating: ")
    if title in movies:
        ratings = movies[title]
        if ratings:
            average = sum(ratings) / len(ratings)
            print(f" '{title}' has an average rating of {average:.2f}")
        else:
            print("No ratings yet for this movie.")
    else:
        print(" Movie not found.")

def menu():
    while True:
        print("Movie Rating App Menu")
        print("1: Add a movie")
        print("2: Rate a movie")
        print("3: View average rating for a movie")
        print("4: Exit")
        option = input("Please enter your choice (1-4): ")

        if option == '1':
            add_movie()
        elif option == '2':
            rate_movie()
        elif option == '3':
            view_ratings()
        elif option == '4':
            print("Exit the app. See you next time!")
        else:
            print("Invalid choice. Please select from 1 to 4.")

print(movies)
menu()

