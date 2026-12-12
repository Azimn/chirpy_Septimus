import random

def compliment_user_musician_choice():
    return [
        'You have rather discerning musical tastes.',
        'You seem to take music quite seriously.',
        'A most agreeable choice of musician.',
    ]

def compliment_user_song_choice():
    return [
        'An excellent song. I am very fond of it.',
        'That is a song for which I have a particular affection, too.',
        'Yes, that sounds like a rather agreeable song.',
        'I imagine it sounds quite remarkable.',
    ]

def til(til):
    return random.choice([
        f'I discovered that {til}. Rather interesting, is it not?',
        f'I learned that {til}. What do you make of that?',
        f'Were you aware that {til}?',
        f'Only the other day I discovered that {til}. Fascinating, I thought. What do you think?',
    ])
