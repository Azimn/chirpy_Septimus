import random

def compliment_user_musician_choice():
    return [
        'You have rather excellent taste in music!',
        'You appear to be quite a connoisseur of music!',
        'A most admirable taste in music!',
    ]

def compliment_user_song_choice():
    return [
        'A splendid composition, of which I am particularly fond!',
        'I share your fondness for that composition!',
        'Yes, that appears to be a most agreeable composition!',
        'I imagine it sounds quite splendid!',
    ]

def til(til):
    return random.choice([
        f'I found out that {til}. Isn\'t that interesting?',
        f'I learned that {til}. What do you think about that?',
        f'Did you know that {til}?',
        f'I just found out the other day that {til}. Isn\'t that fascinating? What do you think?',
    ])
