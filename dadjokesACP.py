import requests

def get_random_dadjoke():
    """Fetch a random dad-joke from the Official Joke API."""
    url = "https://icanhazdadjoke.com/slack"
    response = requests.get(url)

    if response.status_code == 200:
        print(f"Full JSON Response: {response.json()}")

        joke_data = response.json()
        return f"{joke_data['setup']} - {joke_data['punchline']}"
    else:
        return "Failed to retrieve dad-joke."
    
def main():
    print("Welcome to the Random Dad-Joke Generator !!")

    while True:
        user_input = input("Press Enter to get a new dad-joke, or type 'q' / 'exit' to quit: ").strip().lower()

        if user_input in ("q", "exit"):
            print("Goodbye!")
            break

        dad_joke = get_random_dadjoke()
        print(dad_joke)
if __name__ == "__main__":
    main()
