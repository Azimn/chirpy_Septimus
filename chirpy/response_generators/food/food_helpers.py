import random
import logging
from functools import cmp_to_key
from chirpy.core.util import infl
from chirpy.core.response_generator.response_type import add_response_types, ResponseType
from chirpy.response_generators.food.regex_templates import FavoriteTypeTemplate
from chirpy.response_generators.food.regex_templates import FOODS, CATEGORIES, INGREDIENTS
import logging

import inflect
engine = inflect.engine()

logger = logging.getLogger('chirpylogger')

ADDITIONAL_RESPONSE_TYPES = ['RECOGNIZED_FOOD', 'UNKNOWN_FOOD', 'RECOGNIZED_UTTERANCE_TYPE']

ResponseType = add_response_types(ResponseType, ADDITIONAL_RESPONSE_TYPES)



def is_recognized_food(rg, utterance):
    slots = FavoriteTypeTemplate().execute(utterance)
    return slots is not None and is_known_food(slots['type'])

def is_unknown_food(rg, utterance):
    slots = FavoriteTypeTemplate().execute(utterance)
    return slots is not None and not is_known_food(slots['type'])



# for food in FOODS:
#     FOODS[food]['ingredients'] = set(FOODS[food]['ingredients'])
#     FOODS[food]['types'] = set(FOODS[food]['types'])

def is_known_food(food: str) -> bool:
    """Make sure to call this first, all of the following functions assume input is in FOODS"""
    logger.primary_info(str((food.lower() in FOODS) or is_ingredient(food) or get_custom_question(food)))
    return (food.lower() in FOODS) or is_ingredient(food) or get_custom_question(food)

def get_food_data(food):
    return FOODS[food.lower()]

def get_foods_containing(ingredient: str) -> set:
    """Returns all foods in which queried food is an ingredient"""
    ingredient = ingredient.lower()
    out = set()
    for food in FOODS:
        if ingredient in FOODS[food]['ingredients']:
            out.add(food)
    return out

def is_subclassable(food: str):
    return food.lower() in CATEGORIES

def sample_from_type(food):
    # logger.primary_info(food)
    # logger.primary_info(FOODS.items())
    food = food.lower()
    foods = [(f, f_data) for f, f_data in FOODS.items() if f_data['type'] == food]
    weights = [f_data['views']**2 for f, f_data in foods]
    logger.primary_info(f"Sampling from: {[f[0] for f in foods]}, weights={weights}")
    food_name, food_data = random.choices(foods, weights=weights)[0]
    return food_name # food_data['name']

def get_attribute(food: str):
    if food is None: return None, None
    food = food.lower()
    if food not in FOODS: return None, None
    food_data = get_food_data(food)
    if 'ingredients' in food_data:
        return 'ingredient', sample_ingredient(food)
    elif 'texture' in food_data:
        return 'texture', food_data['texture']
    # elif 'origin' in food_data:
    #     return 'origin', food_data['origin']
    return None, None

def get_ingredients_in(food: str) -> set:
    """Returns ingredients in a food"""
    food = food.lower()
    if food not in FOODS: return None
    food_data = get_food_data(food)
    return food_data.get('ingredients', None)

BAD_INGREDIENTS = ['binding agent', 'sweeteners']

def sample_ingredient(food):
    ingredients = get_ingredients_in(food)
    def key(a, b):
        if a in BAD_INGREDIENTS: return 1
        if b in BAD_INGREDIENTS: return -1
        if len(a.split()) > 4: return 1
        if len(b.split()) > 4: return -1
        return INGREDIENTS[a] - INGREDIENTS[b]
    ingredients = sorted(ingredients, key=cmp_to_key(key))
    return ingredients[0]

def is_ingredient(food: str):
    food = food.lower()
    # logger.primary_info(f"Food checking: {food}")
    # logger.primary_info(f"{any('ingredients' in item and food in item['ingredients'] for item in FOODS)}")
    # logger.primary_info(f"{any('ingredients' in item and food in item['ingredients'] for item in FOODS)}")
    return any('ingredients' in item_data and food in item_data['ingredients'] for item, item_data in FOODS.items())

def sample_food_containing_ingredient(food: str):
    food = food.lower()
    return random.choice([item for item, item_data in FOODS.items() if ('ingredients' in item_data and food in item_data['ingredients'])])

def get_time_comment(year, food):
    if 'century' in year: intyear = int(year.replace('st', '').replace('th', '').replace('nd', '').replace('rd', '').replace(' century', '').replace('BC', '').strip()) * 100
    elif year.endswith('s'): intyear = int(year[:-1])
    elif 'era' in year: intyear = 0
    else: intyear = int(year)
    if intyear < 1700:
        if all(x.isdigit() for x in year): year = f"the year {year}"
        if 'century' in year or 'era' in year: year = f"the {year}"
        return f"{year}", f"Remarkable, is it not, that people have been eating {food} for so long!"
    return None # the "modern" comment tends to be quite silly

def get_factoid(cur_entity):
    food = cur_entity.name.lower()
    talkable_food = cur_entity.talkable_name

    copula = infl('was', cur_entity.is_plural)
    have = infl('have', cur_entity.is_plural)

    if food not in FOODS: return None
    food_data = get_food_data(food)
    if 'year' in food_data and 'origin' in food_data and get_time_comment(food_data['year'], talkable_food) is not None:
        year, time_comment = get_time_comment(food_data['year'], talkable_food)
        return f"Did you know that {talkable_food} {copula} first made in {food_data['origin']} around {year}? {time_comment}"
    elif 'year' in food_data and get_time_comment(food_data['year'], talkable_food) is not None:
        year, time_comment = get_time_comment(food_data['year'], talkable_food)
        if time_comment is not None: return f"Did you know that {talkable_food} {have} been made since {year}? {time_comment}"
    elif 'origin' in food_data:
        return f"Did you know that {talkable_food} {copula} originally from {food_data['origin']}?"
    return None

def get_types_of(food_class: str) -> set:
    """Returns subtypes of a class of food"""
    food_class = food_class.lower()
    return FOODS[food_class].get('types', [])


def get_class_of(subtype: str) -> str:
    """Returns class of a given food, empty string if none"""
    subtype = subtype.lower()
    for food in FOODS:
        if subtype in FOODS[food].get('types', []):
            return food
    return ''

def get_associated_subtypes(subtype: str) -> set:
    """Returns other foods in the same class as set, empty set if none"""
    subtype = subtype.lower()
    for food in FOODS:
        if subtype in FOODS[food]['types']:
            return FOODS[food]['types'] - set([subtype])
    return set()

CUSTOM_QUESTIONS = {
    "hamburger": ("A good hamburger, particularly with melted cheese, is quite a satisfactory specimen of cookery. What is your favourite topping?",
                  "adding a fried egg, it makes it so rich and delicious"),
    "sandwich":  ("The sandwich is an admirable invention. One can introduce almost any ingredient into it. What is your favourite filling?",
                  "a simple bacon, lettuce, and tomato sandwich, it's my favorite thing for lunch"),
    "fried rice": ("Fried rice is a most versatile dish. Its ingredients invite all manner of experiments. What do you favour in yours?",
                   "mine with cabbage and teriyaki chicken, it really hits the spot for me"),
    "pizza":      ("Pizza has its attractions, particularly after a long evening in the laboratory. What is your favourite topping?",
                   "a nice mushroom pizza"),
    "salad":      ("A crisp salad is rather refreshing. I favour croutons and a good dressing. What do you like in yours?",
                   "nice cheesy croutons and a douse of olive oil"),
    "pasta":      ("Pasta offers an astonishing variety of combinations. One might spend a week investigating its sauces alone. What kind of pasta do you favour?",
                   "spaghetti carbonara – the bacon and cheese are so savory together"),
    "pastry":     ("A fine buttery pastry is a very agreeable way to begin the morning. What sort of pastry do you favour?",
                   "apple danish, so simple yet delicious"),
    "doughnut":   ("I have a weakness for sugared doughnuts, though I daresay they are not the most scientific breakfast. What kind do you prefer?",
                   "just a plain maple glazed donut"),
    "bagel":      ("A good bagel with cream cheese or preserves makes a respectable breakfast. What variety do you prefer?",
                   "I really love the everything bagel, it's everything"),
    "roast beef": ("Roast beef is a splendid dish. The aroma alone is enough to distract a man from his studies. What do you prefer to serve with it?",
                   "a side of mashed potatoes"),
    "ice cream": ("I confess an extraordinary weakness for ice cream. A most ingenious application of refrigeration, and a delicious one at that. What flavour do you prefer?",
                  "butterscotch pecan"),
    "coffee": ("Coffee is a most valuable stimulant, especially after a night of experiments. How do you take yours?",
               "mocha. The chocolate and coffee go so well together"),
    "cake": ("I am partial to cake, a weakness I have no intention of correcting. What sort do you prefer?",
             "cheesecake topped with blueberry coulis"),
    "popcorn": ("Popcorn has a curious and rather delightful texture. What seasoning do you favour upon it?",
                "kettle corn with cheese powder"),
    "ramen": ("Ramen is a rather ingenious preparation, simple and delicious. What flavour do you prefer?",
              "chicken flavored ramen"),
    "cereal": ("Cereal is a perfectly respectable breakfast. Which variety do you favour?",
               "muesli with fresh fruit and honey. It has a great crunchy texture!"),
    "bread": ("Bread is a remarkably versatile substance. What variety do you prefer?",
              "bread with anko, which is red bean paste"),
    "potato chip": ("Crisp slices of potato are a rather pleasant indulgence. What flavour do you prefer?",
                    "sea salt and pepper"),
    "burrito": ("A burrito is a rather ingenious vessel for all manner of ingredients. What do you favour in yours?",
                "adding carnitas with large amounts of salsa and cheese")
}

CUSTOM_RESPONSES = {
    "chocolate": "Quite! Chocolate has a richness and sweetness of which I am particularly fond."
}

def get_custom_response(cur_food, user_answer):
    cur_food = cur_food.lower()
    user_answer = user_answer.lower()
    if cur_food not in user_answer:
        joined_answer = user_answer + " " + cur_food
        if joined_answer in CUSTOM_RESPONSES: return CUSTOM_RESPONSES[joined_answer]
    if user_answer in CUSTOM_RESPONSES: return CUSTOM_RESPONSES[user_answer]
    return None



# If we identify a restaurant, talk about our favorite item from the restaurant.
RESTAURANTS = {
    "mcdonald's": ["Big Mac", "Filet-o-Fish"],
    "burger king": ["Whopper", "Double Whopper"],
    "subway": ["Footlong"],
    "popeye's": ["Popeye Chicken Sandwich"],
    "olive garden": ["breadstick"]
}

def get_custom_question(cur_food):
    cur_food = cur_food.lower()
    if cur_food in CUSTOM_QUESTIONS:
        return CUSTOM_QUESTIONS[cur_food][0]
    elif cur_food in RESTAURANTS:
        return f"I find it rather tempting when hunger strikes late in the evening. What do you favour from {cur_food}?"
    return None

def get_custom_question_answer(cur_food):
    cur_food = cur_food.lower()
    if cur_food in CUSTOM_QUESTIONS:
        return CUSTOM_QUESTIONS[cur_food][1]
    elif cur_food in RESTAURANTS:
        return random.choice(RESTAURANTS[cur_food])
    return None


CUSTOM_COMMENTS = {
    "cheese": "Cheese is a most fascinating product of fermentation, and a delicious one besides. Give me good cheese and freshly baked bread and I shall not complain of my supper.",
    "soup": "There are few remedies for a cold winter day as agreeable as a bowl of hot soup."
    # "Salad":
    # "Stew":

    # "Sausage":
    # "Bread":
    # "Snack":
    # "Sandwich":
    # "Pie":
}


INTRO_STATEMENTS = [
    "Ah, [FOOD] [copula] among the few culinary pleasures for which I will gladly interrupt an experiment.",
    "Indeed, [FOOD] [copula] a most excellent choice. I have a particular fondness for that."
]

def get_intro_acknowledgement(cur_food, is_plural):
    if cur_food in RESTAURANTS:
        return f"I confess a certain fondness for the fare from {cur_food}."
    cur_food = cur_food.lower()
    if cur_food in CUSTOM_COMMENTS: return CUSTOM_COMMENTS[cur_food]

    intro_statement = random.choice(INTRO_STATEMENTS)
    copula = infl('is', is_plural)
    return intro_statement.replace('[copula]', copula).replace('[FOOD]', cur_food)

CUSTOM_STATEMENTS = {
    'chocolate': "Its richness and remarkable smoothness are particularly agreeable."
}

def get_custom_comment(cur_food):
    return CUSTOM_STATEMENTS.get(cur_food, None)


CONCLUDING_STATEMENTS = ["Well, you have succeeded in whetting my appetite. Thank you for recommending {}!",
                         "A most agreeable discussion of {}. I shall have to procure some before long!"]

def get_concluding_statement(cur_food):
    return random.choice(CONCLUDING_STATEMENTS).format(cur_food)

if __name__ == "__main__":
    print(is_known_food("cheese"))
    print(is_known_food("random food"))
    print(get_foods_containing("cheese"))
    print(get_types_of("cheese"))
    print(get_class_of("cheese"))
    print(get_class_of("cheddar"))
    print(get_associated_subtypes("cheddar"))
    print(get_associated_subtypes("cheese"))
