import random

subjects = ["Virat Kohli", "Nirmala Sitaraman", "Shah Rukh Khan", 
            "A group of Baddies", "Jay", "Gautam Gambhir"]

actions = ["dancing in the corner", "sleeping", "launches", "cancels",
           "eats", "declares war", "swimming"]

places = ["at Red Fort", "inside IIT KGP", "at Ganga Ghat",
          "during an IPL match", "inside Parliament"]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places)
    
    headline = f"Breaking News: {subject} {action} {place}!"
    print("\n" + headline)
    
    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
    
    if user_input == "no":
        break

print("\nThanks for using the Fake News Headline Generator!")
