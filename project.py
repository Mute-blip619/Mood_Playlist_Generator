import json
import random

from textblob import TextBlob

with open("playlist.json", "r") as file:
    playlist = json.load(file)

print("Welcome to the Mood-Based playlist generator!")
mood = input("Tell me how you feel today: ").lower()

if mood in playlist:
    chosen_playlist = random.choice(playlist[mood])
    print(f"Your {mood} playlist is ready!")
    print(chosen_playlist)