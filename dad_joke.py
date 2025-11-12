from requests import get
from pyfiglet import figlet_format
from termcolor import colored

art = figlet_format("Dad Joke Generator", font="slant")
colored_art = colored(art, "cyan")
print(colored_art)
user_input = input(">Ask me for a dad joke! What topic do you want me to base it on: ")
response = get(f"https://icanhazdadjoke.com/search?term={user_input}", headers={"Accept": "application/json"})
data = response.json()
if data["total_jokes"]:
    print(colored(f"I found {data['total_jokes']} jokes about {user_input}. Here's one:", "green"))
    import random
    jokes = data.get("results")
    joke = random.choice(jokes)
    print(colored(joke["joke"], "yellow"))
else:
    print(colored("Sorry, I couldn't find any jokes on that topic. Try another one!", "red"))