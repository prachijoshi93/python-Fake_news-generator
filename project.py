   #import random module 
import random
#create subjects 
subjects = [
    "MS Dhoni",
    "light yagami",
    "Prachi",
    "Joshi ji",
    "Coders"
]
actions = [
    "dances",
    "plants bomb",
    "swirls",   
    "eat instant ramen",
    "celebrates"
]
place_or_things=[
    "at red fort",
    "in mumbai local train",
    "in hawai",
    "inside nani's house",
    "inside water bottle"
]

#start the headline generation loop

while True:
    subject= random.choice(subjects)
    action=random.choice(actions)
    place_or_thing = random.choice(place_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {place_or_thing}"
    print("\n" + headline)

    user_input = input("\nDO you want another headline? (yes/no) ").strip().lower()
    if user_input == "no":
        break
print("Thanks for using Fake news generator. Have a funnn day !!! ")