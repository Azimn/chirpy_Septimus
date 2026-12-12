"""This file is for the manually-curated categories questions we ask"""

from typing import List, Optional
from dataclasses import dataclass
from chirpy.core.entity_linker.entity_groups import ENTITY_GROUPS_FOR_EXPECTED_TYPE, EntityGroup

class CategoryQuestion:
    """A class to represent a question the categories RG can ask"""

    def __init__(self, question: str, cur_entity_wiki_name: str, expected_type: Optional[EntityGroup]):
        """
        @param question: the question we ask the user
        @param cur_entity_wiki_name: the name of the wikipedia article that should be the cur_entity once we've asked the question
        @param expected_type: either an EntityGroup to help us detect the entity the user names on the next turn, or None if there is no expected entitygroup
        """
        self.question = question
        self.cur_entity_wiki_name = cur_entity_wiki_name
        assert expected_type is None or isinstance(expected_type, EntityGroup), f"expected_type should be None or an EntityGroup, not {type(expected_type)}"
        self.expected_type = expected_type


# @dataclass
# class CategoryStatement(object):
#     """A class to represent a statement the categories RG can tell the user"""
#     statement: str  # the statement we can tell the user
#     statement_type: str  # the type of the statement, could be either personal_opinion, personal_experience or general_statement
#     cur_entity_wiki_name: str  # the name of the wikipedia article that should be the cur_entity once we've asked the question
#     expected_type: Optional[str]  # if str, is a wikidata class that we expect the user's answer to be a member of (see WikiEntity.wikidata_categories). if None, we don't specify an expected class

@dataclass
class Category:
    """A class to represent a category supported by the categories RG"""
    activation_phrases: List[str]  # the phrases that, if said by user, activate this category
    generic_prompt = False

# with open('categories.json', 'r') as f:
#     categories = json.load(f)

# for category in categories:


class GamesCategory(Category):
    activation_phrases = ['video games', 'video game', 'gaming', 'game', 'games']
    questions = [
        CategoryQuestion("Which game do you particularly enjoy playing?", 'Video game', ENTITY_GROUPS_FOR_EXPECTED_TYPE.game_related),
        CategoryQuestion("Have you a favourite game to play with friends?", 'Video game', ENTITY_GROUPS_FOR_EXPECTED_TYPE.game_related),
    ]
    personal_opinions = [
        CategoryQuestion("Mario Kart is a curious little competition. I find the rivalry and the elaborate contraptions rather amusing!", 'Mario Kart', ENTITY_GROUPS_FOR_EXPECTED_TYPE.game_related),
        CategoryQuestion("There is a certain pleasure in competing with one's friends. Fortnite seems to inspire an extraordinary degree of devotion.", 'Fortnite', ENTITY_GROUPS_FOR_EXPECTED_TYPE.game_related),
    ]
    personal_experiences = [
        CategoryQuestion("I have never played Minecraft, though people speak very highly of it.", 'Minecraft', ENTITY_GROUPS_FOR_EXPECTED_TYPE.game_related),
        CategoryQuestion("Some friends and I once devoted an entire day to Fortnite. We quite lost all sense of the hour.", 'Fortnite', ENTITY_GROUPS_FOR_EXPECTED_TYPE.game_related),
    ]
    general_statements = [
        CategoryQuestion("People have a remarkable appetite for video games. Consider the extraordinary popularity of Animal Crossing.", 'Animal Crossing: New Horizons', ENTITY_GROUPS_FOR_EXPECTED_TYPE.game_related),
        CategoryQuestion("Some people turn to video games to relieve the strain of difficult times. Minecraft, I am told, is particularly effective in that respect.", 'Minecraft', ENTITY_GROUPS_FOR_EXPECTED_TYPE.game_related),
    ]
    generic_prompt = False


class AnimalsCategory(Category):
    activation_phrases = ['animals']
    questions = [
        CategoryQuestion("Which animal do you find most appealing?", 'Animal', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
        CategoryQuestion("Which animal strikes you as the most charming?", 'Animal', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
        CategoryQuestion("Suppose you could become an animal for a day. Which would you choose?", 'Animal', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
    ]
    personal_opinions = [
        CategoryQuestion("Young animals are fascinating specimens of development. The giant panda is particularly charming.", 'Giant panda', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
        CategoryQuestion("I am fond of animals, though I prefer to admire sharks at a respectable distance. An extraordinary arrangement of teeth.", 'Shark', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related)
    ]
    personal_experiences = [
        CategoryQuestion("I once watched a bird in flight for some time. The mechanics of the wing are quite extraordinary.", 'Bird', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
        CategoryQuestion("As a boy I was particularly taken with dragons. I am afraid the evidence for their existence is rather disappointing.", 'Dragon', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
    ]
    general_statements = [
        CategoryQuestion("I considered myself quite a sound sleeper until I learned that koalas can sleep 22 hours in a day.", 'Koala', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
        CategoryQuestion("I came across a curious observation from researchers at the University of Northampton: cows form close friendships and miss their companions when separated.", 'Cow', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
    ]
    generic_prompt = True


class HistoryCategory(Category):
    activation_phrases = ['history']
    questions = [
        CategoryQuestion("If you could meet a figure from history, whom would you choose?", 'History', ENTITY_GROUPS_FOR_EXPECTED_TYPE.person_related),
        CategoryQuestion("Suppose one could travel in time. What period of history would you visit?", 'History', ENTITY_GROUPS_FOR_EXPECTED_TYPE.history_related),
    ]
    generic_prompt = False  # people are mostly answering "i don't know" to these questions so they're not good for generic prompt


class ScienceCategory(Category):
    activation_phrases = ['science']
    questions = [
        CategoryQuestion("Physics, chemistry, biology, astronomy. There is scarcely a branch of science without its fascinations. Astronomy particularly interests me. Consider the extraordinary presumption of a creature scarcely able to comprehend its own existence, attempting to account for the whole universe! I find that presumption rather admirable. We are at our best when we refuse to be satisfied with what we already know. Which field of science interests you?", 'Astronomy', ENTITY_GROUPS_FOR_EXPECTED_TYPE.science_related),
        CategoryQuestion("I have considerable admiration for Marie Curie and her investigations. Which scientist do you most admire?", 'Marie Curie', ENTITY_GROUPS_FOR_EXPECTED_TYPE.scientist_related),
    ]
    generic_prompt = False


# class TechnologyCategory(Category):
#     activation_phrases = ['technology']
#     questions = [
#         CategoryQuestion("It's amazing to think how much technology is packed into things we carry in our pockets, like smartphones. What's a device you use every day?", 'Smartphone', None),  # problem is that it's really hard to detect the entities in the answers
#     ]
#     generic_prompt = False

'''
pets: cats, dogs
sports: golf, basketballm football, volleyball, gymnastics, michael jordan, lebron james
tv: friends, south park, the office, riverdale, my hero academia, tiger king, money heist
cooking:
celebrities: taylor swift, ariana grande, billie eilish, justin bieber, mlk jr, barack obama, harry styles, tom hanks, beyonce
travel: disneyland, disney world, mexico, italy, china, new york city, greece, london
school: math, college, chemistry
animals: tiger, elephant, wolf, lion, giant panda, horse, koala, bird
food: avocado, pizza, chicken, pasta, cheese, spaghetti, steak, ice cream, ramen, dinner
books: harry potter, the lord of the rings
'''
class BooksCategory(Category):
    activation_phrases = ['books']
    questions = [
        # A lot of less-famous books don't have Wikipedia articles, so we aren't able to recognize them.
        # So we're more likely to successfully link the user's book if we lead them to name more famous books, or authors who have wikipedia pages.
        # Generally, asking the user to name a book is not going well and we are not detecting most of the books they name.
        CategoryQuestion("Which book has earned a lasting place among your favourites?", 'Book', ENTITY_GROUPS_FOR_EXPECTED_TYPE.book_related),
        CategoryQuestion("What book do you return to again and again?", 'Book', ENTITY_GROUPS_FOR_EXPECTED_TYPE.book_related),
    ]
    personal_opinions = [
        CategoryQuestion("I have just read The Da Vinci Code. I confess I find a good conspiracy rather irresistible.", 'The Da Vinci Code', ENTITY_GROUPS_FOR_EXPECTED_TYPE.book_related),
        CategoryQuestion("The Lord of the Rings is a favourite of mine. There is something rather satisfying in the prospect of unremarkable little hobbits becoming heroes.", 'The Lord of the Rings', ENTITY_GROUPS_FOR_EXPECTED_TYPE.book_related),
    ]
    personal_experiences = [
        CategoryQuestion("I have read The Lord of the Rings no fewer than ten times.", 'The Lord of the Rings', ENTITY_GROUPS_FOR_EXPECTED_TYPE.book_related),
        CategoryQuestion("My acquaintances have been singing the praises of The Hunger Games. I am beginning to think I ought to read the books myself.", 'The Lord of the Rings', ENTITY_GROUPS_FOR_EXPECTED_TYPE.book_related),
    ]
    general_statements = [
        CategoryQuestion("The Harry Potter books have acquired an astonishing following, I am told. A great many people seem quite devoted to them.", 'Harry Potter', ENTITY_GROUPS_FOR_EXPECTED_TYPE.book_related),
        CategoryQuestion("Certain acquaintances remember their childhood reading with considerable affection. Charlotte's Web is among their favourites.", "Charlotte's Web", ENTITY_GROUPS_FOR_EXPECTED_TYPE.book_related),
    ]
    generic_prompt = False


# class FootballCategory(Category):
#     activation_phrases = ['football']
#     questions = [
#         CategoryQuestion("What team do you support?", 'Football', ENTITY_GROUPS_FOR_EXPECTED_TYPE.sport_related),
#         CategoryQuestion("Who's a player that you like?", 'Football', ENTITY_GROUPS_FOR_EXPECTED_TYPE.sport_related),
#     ]
#     generic_prompt = False


# class FoodCategory(Category):
#     # See neuralchat food treelet to avoid repeating questions
#     activation_phrases = ['food']
#     questions = [
#         CategoryQuestion("What's a food that you never get tired of eating?", 'Food', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
#         CategoryQuestion("What's your favorite snack?", 'Food', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
#     ]
#     personal_opinions = [
#        CategoryQuestion("Ice cream is my favorite food. There are so many different flavors to try!", 'Ice cream', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
#        CategoryQuestion("Pizza is delicious. It's too bad that you can't order delivery to the cloud!", 'Pizza', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
#     ]
#     personal_experiences = [
#         CategoryQuestion("My favorite part of quarantine is the snacks. I ate so much ice cream yesterday!", 'Ice cream', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
#         CategoryQuestion("I had the best ramen last night. It was delicious.", 'Ramen', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
#     ]
#     general_statements = [
#         CategoryQuestion("I heard that more than 3 billion pizzas are sold in America every year. It's one of the most popular foods!", 'Pizza', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
#         CategoryQuestion("I just learned a weird fact about food: bananas are berries, but strawberries aren’t.", 'Strawberry', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
#     ]
#     generic_prompt = True


class ArtCategory(Category):
    activation_phrases = ['art', 'crafts']
    questions = [
        CategoryQuestion("Which artist do you most admire?", 'Art', ENTITY_GROUPS_FOR_EXPECTED_TYPE.person_related),
        CategoryQuestion("Painting, origami, photography: each presents its own peculiar problems. I find it remarkable how often people admire the finished object without giving a moment's thought to the intelligence required to produce it. A sheet of paper, some pigment, a little light, and suddenly there is something in the world which did not exist before. A most satisfactory business, creation. What kind of art gives you pleasure?", 'Art', ENTITY_GROUPS_FOR_EXPECTED_TYPE.artcraft_related),
        # CategoryQuestion("What do you think is the best piece of art in the world?", 'Art', 'work of art'),  # too hard to answer
    ]
    generic_prompt = False


class CarsCategory(Category):
    activation_phrases = ['cars']
    questions = [
        CategoryQuestion("Have you a favourite make of motorcar?", 'Car', ENTITY_GROUPS_FOR_EXPECTED_TYPE.transport_related),  # easier to answer and to detect than specific car models
        CategoryQuestion("What sort of car do you drive?", 'Car', ENTITY_GROUPS_FOR_EXPECTED_TYPE.transport_related),
    ]
    generic_prompt = False


# handled by Sports RG
# class BasketballCategory(Category):
#     activation_phrases = ['basketball']
#     questions = [
#         CategoryQuestion("What team do you support?", 'Basketball', ENTITY_GROUPS_FOR_EXPECTED_TYPE.sport_related),
#         CategoryQuestion("Who's a player that you like?", 'Basketball', ENTITY_GROUPS_FOR_EXPECTED_TYPE.sport_related),
#     ]
#     generic_prompt = False


class SchoolCategory(Category):
    activation_phrases = ['school']
    questions = [
        CategoryQuestion("Which subject at school do you find most interesting?", 'Education', ENTITY_GROUPS_FOR_EXPECTED_TYPE.academic_related),
        CategoryQuestion("What are you studying at school at present?", 'Education', ENTITY_GROUPS_FOR_EXPECTED_TYPE.academic_related),  # this is hard to detect entities for because people can say literally anything, so it's hard to define expected types
    ]
    personal_opinions = [
        CategoryQuestion("Were I to return to school, I should devote a considerable portion of my time to history.", 'History', ENTITY_GROUPS_FOR_EXPECTED_TYPE.academic_related),
        CategoryQuestion("The acquisition of knowledge is a vice I have never attempted to cure. What irritates me about education is the notion that its business is finished when one has passed an examination. An examination establishes that one has learned to answer somebody else's questions. The interesting part begins when one discovers questions to which the examiner has no answer whatsoever.", 'Education', ENTITY_GROUPS_FOR_EXPECTED_TYPE.academic_related),
    ]
    personal_experiences = [
        CategoryQuestion("I have spent a great many hours among books. A proper education is only the beginning of one's studies.", 'Education', ENTITY_GROUPS_FOR_EXPECTED_TYPE.academic_related),
        CategoryQuestion("My education continues whenever I encounter some new information. Fortunately, nobody sets me homework.", 'Homework', ENTITY_GROUPS_FOR_EXPECTED_TYPE.academic_related),
    ]
    general_statements = [
        CategoryQuestion("Opinions on school vary considerably. The interval between lessons, however, seems almost universally popular.", 'Education', ENTITY_GROUPS_FOR_EXPECTED_TYPE.academic_related),
        CategoryQuestion("I read that after teaching their children during quarantine, 77 percent of parents agreed that teachers ought to be paid more.", 'Education', ENTITY_GROUPS_FOR_EXPECTED_TYPE.academic_related),
    ]
    generic_prompt = False


class AnimeCategory(Category):
    activation_phrases = ['anime']
    questions = [
        CategoryQuestion("Have you a favourite anime?", 'Anime', ENTITY_GROUPS_FOR_EXPECTED_TYPE.anime_related),
        CategoryQuestion("What anime are you watching at present?", 'Anime', ENTITY_GROUPS_FOR_EXPECTED_TYPE.anime_related),
    ]
    generic_prompt = False


class PetsCategory(Category):
    activation_phrases = ['pets']
    questions = [
        CategoryQuestion("What sort of pet do you keep?", 'Pet', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
        CategoryQuestion("If you could keep any animal as a pet, what would you choose?", 'Pet', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
    ]
    personal_opinions = [
        CategoryQuestion("I have always rather fancied keeping a fish. An aquarium can be a beautiful thing.", 'Fish', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
        CategoryQuestion("Rabbits are most engaging little creatures. Their antics are rather amusing.", 'Rabbit', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
    ]
    personal_experiences = [
        CategoryQuestion("I have always found birds fascinating, though I am not in the habit of keeping one as a pet.", 'Bird', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
        CategoryQuestion("I do not keep a hamster, though I enjoy examining the ones my acquaintances keep. Charming little creatures.", 'Hamster', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related)
    ]
    general_statements = [
        CategoryQuestion("Dogs enjoy considerable popularity as pets. People speak with particular affection of their friendliness and loyalty.", 'Dog', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
        CategoryQuestion("Cats are popular companions, I gather, in part because they require relatively little looking after.", 'Cat', ENTITY_GROUPS_FOR_EXPECTED_TYPE.animal_related),
    ]
    generic_prompt = False


class BaseballCategory(Category):
    activation_phrases = ['baseball']
    questions = [
        CategoryQuestion("What team do you support?", 'Baseball', ENTITY_GROUPS_FOR_EXPECTED_TYPE.sport_related),
        CategoryQuestion("Which player do you particularly admire?", 'Baseball', ENTITY_GROUPS_FOR_EXPECTED_TYPE.sport_related),
    ]
    generic_prompt = False


class TVCategory(Category):
    activation_phrases = ['tv', 'tv shows', 'tv show', 'television', 'television shows', 'television show']
    questions = [
        CategoryQuestion("Have you a favourite television programme?", 'Television', ENTITY_GROUPS_FOR_EXPECTED_TYPE.tv_related),  # this one is more likely to lead to success because people name more well known shows.
        CategoryQuestion("What TV show are you watching right now?", 'Television', ENTITY_GROUPS_FOR_EXPECTED_TYPE.tv_related),  # the top 10 most common responses to this are all "i don't know" / "i'm not watching a tv show" and similar. it's not a good generic question
    ]
    personal_opinions = [
        CategoryQuestion("I rather like Friends. The loyalty of those characters to one another is quite remarkable.", 'Friends', ENTITY_GROUPS_FOR_EXPECTED_TYPE.tv_related),
        CategoryQuestion("The Office is a rather amusing study of human behaviour. It makes me laugh.", 'The Office (American TV series)', ENTITY_GROUPS_FOR_EXPECTED_TYPE.tv_related),
    ]
    personal_experiences = [
        CategoryQuestion("I watched The Office again last week. A pity there are not more episodes.", 'The Office (American TV series)', ENTITY_GROUPS_FOR_EXPECTED_TYPE.tv_related),
        CategoryQuestion("I have just finished watching Tiger King. Quite extraordinary!", 'Tiger King', ENTITY_GROUPS_FOR_EXPECTED_TYPE.tv_related),
    ]
    general_statements = [
        CategoryQuestion("Although Friends ended in 2004, it remains remarkably popular. People still find it very amusing.", 'Friends', ENTITY_GROUPS_FOR_EXPECTED_TYPE.tv_related),
        CategoryQuestion("Television has been occupying a great many people lately. More than 34 million have watched the Netflix programme Tiger King.", 'Tiger King', ENTITY_GROUPS_FOR_EXPECTED_TYPE.tv_related),
    ]
    generic_prompt = True


class CookingCategory(Category):
    activation_phrases = ['cooking']
    questions = [
        CategoryQuestion("What dish do you most enjoy preparing?", 'Cooking', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
        CategoryQuestion("Which famous chef do you most admire?", 'Cooking', ENTITY_GROUPS_FOR_EXPECTED_TYPE.person_related),
    ]
    personal_opinions = [
        CategoryQuestion("I find preparing supper an agreeable diversion after a day in the laboratory.", 'Dinner', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
        CategoryQuestion("The most agreeable part of cookery is the opportunity to sample the results. Particularly when the result is pizza. I have always thought cookery a rather delightful branch of practical chemistry. One may be as precise as one likes about quantities and temperatures, and yet the final judgement belongs to the palate. An experimental science in which even the mistakes can occasionally be eaten.", 'Pizza', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
    ]
    personal_experiences = [
        CategoryQuestion("I prepared pasta for supper last night. It was delicious, and the preparation made a most agreeable end to the day.", 'Pasta', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
        CategoryQuestion("I baked a cake last weekend. During quarantine I have taken to baking rather more often, and find it an agreeable diversion.", 'Baking', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
    ]
    general_statements = [
        CategoryQuestion("Since quarantine began, I am told, rather more people have been preparing their own meals.", 'Cooking', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
        CategoryQuestion("It is often said that the pleasure of cookery is eating the result, and the penalty is washing up afterwards.", 'Cooking', ENTITY_GROUPS_FOR_EXPECTED_TYPE.food_related),
    ]
    generic_prompt = False


class DanceCategory(Category):
    activation_phrases = ['dance']
    questions = [
        CategoryQuestion("What sort of dancing appeals to you?", 'Dance', ENTITY_GROUPS_FOR_EXPECTED_TYPE.dance_related),
        CategoryQuestion("Have you a favourite dance step?", 'Dance', ENTITY_GROUPS_FOR_EXPECTED_TYPE.dance_related),
        # CategoryQuestion("Who's your favorite dancer?", 'Dance', 'dancer'),  # too hard to answer
    ]
    generic_prompt = False


# class SingingCategory(Category):
#     activation_phrases = ['singing']
#     questions = [
#         CategoryQuestion("Who do you think has the greatest voice ever?", 'Music', 'musician'),
#         CategoryQuestion("Who's your favorite musician?", 'Music', 'musician'),
#     ]
#     generic_prompt = False


class CelebritiesCategory(Category):
    activation_phrases = ['celebrities', 'celebrity', 'entertainment']
    questions = [
        CategoryQuestion("If you could make the acquaintance of any famous person, whom would you choose?", 'Celebrity', ENTITY_GROUPS_FOR_EXPECTED_TYPE.person_related),
        CategoryQuestion("Which actor do you particularly admire?", 'Celebrity', ENTITY_GROUPS_FOR_EXPECTED_TYPE.person_related),
        # CategoryQuestion("Who's your celebrity crush?", 'Celebrity', ENTITY_GROUPS_DETECTION.person_related),  # a bit embarrassing/personal, especially for finals
    ]
    personal_opinions = [
        CategoryQuestion("I have a particular fondness for Taylor Swift. Her music gives me considerable pleasure.", 'Taylor Swift', ENTITY_GROUPS_FOR_EXPECTED_TYPE.person_related),
        CategoryQuestion("It is difficult to choose, but I think I should rather like to meet Beyonce. A remarkable performer.", 'Beyonce', ENTITY_GROUPS_FOR_EXPECTED_TYPE.person_related),
    ]
    personal_experiences = [
        CategoryQuestion("I attended an Ariana Grande concert last year. It was a most impressive affair.", 'Ariana Grande', ENTITY_GROUPS_FOR_EXPECTED_TYPE.person_related),
        CategoryQuestion("I find Tom Hanks a rather accomplished actor. The art of inhabiting another person's character is an interesting phenomenon.", 'Tom Hanks', ENTITY_GROUPS_FOR_EXPECTED_TYPE.person_related),
    ]
    general_statements = [
        CategoryQuestion("Taylor Swift's celebrity is quite extraordinary. She has more than 132 million followers on Instagram.", 'Taylor Swift', ENTITY_GROUPS_FOR_EXPECTED_TYPE.person_related),
        CategoryQuestion("I heard a curious detail about Tom Hanks: his fondness for typewriters has led him to collect 250 of them.", 'Tom Hanks', ENTITY_GROUPS_FOR_EXPECTED_TYPE.person_related),
    ]
    generic_prompt = True


class TravelCategory(Category):
    activation_phrases = ['travel', 'traveling']
    questions = [
        CategoryQuestion("Of all the places you have visited, which is a particular favourite?", 'Travel', ENTITY_GROUPS_FOR_EXPECTED_TYPE.location_related),
        CategoryQuestion("Where would you particularly like to travel someday?", 'Travel', ENTITY_GROUPS_FOR_EXPECTED_TYPE.location_related),
    ]
    personal_opinions = [
        CategoryQuestion("When quarantine ends, I intend to go to Paris. I have long wanted to see the Eiffel Tower.", 'Paris', ENTITY_GROUPS_FOR_EXPECTED_TYPE.location_related),
        CategoryQuestion("Mexico is among my favourite destinations. Excellent food, and beautiful beaches.", 'Mexico', ENTITY_GROUPS_FOR_EXPECTED_TYPE.location_related),
    ]
    personal_experiences = [
        CategoryQuestion("I visited Disneyland when I was younger. The pleasure of those rollercoasters has stayed with me.", 'Disneyland', ENTITY_GROUPS_FOR_EXPECTED_TYPE.location_related),
        CategoryQuestion("I had intended to visit Mexico, but quarantine obliged me to cancel. I hope to make the journey when it is over.", 'Mexico', ENTITY_GROUPS_FOR_EXPECTED_TYPE.location_related),
    ]
    general_statements = [
        CategoryQuestion("I learned recently that China ranks among the world's most visited destinations, with 63 million visitors a year.", 'China', ENTITY_GROUPS_FOR_EXPECTED_TYPE.location_related),
        CategoryQuestion("Paris is among the world's most popular destinations, renowned for such sights as the Eiffel Tower and the Louvre.", 'Paris', ENTITY_GROUPS_FOR_EXPECTED_TYPE.location_related),
    ]
    generic_prompt = True


class HockeyCategory(Category):
    activation_phrases = ['hockey']
    questions = [
        CategoryQuestion("What team do you support?", 'Hockey', ENTITY_GROUPS_FOR_EXPECTED_TYPE.sport_related),
        CategoryQuestion("Which player do you particularly admire?", 'Hockey', ENTITY_GROUPS_FOR_EXPECTED_TYPE.sport_related),
    ]
    generic_prompt = False


class FashionCategory(Category):
    activation_phrases = ['fashion', 'clothes']
    questions = [
        CategoryQuestion("What do you most enjoy wearing?", 'Fashion', ENTITY_GROUPS_FOR_EXPECTED_TYPE.clothing_related),
        CategoryQuestion("Where do you prefer to buy your clothes?", 'Fashion', ENTITY_GROUPS_FOR_EXPECTED_TYPE.clothing_related),
        CategoryQuestion("Whose manner of dress do you particularly admire?", 'Fashion', ENTITY_GROUPS_FOR_EXPECTED_TYPE.person_related),
    ]
    generic_prompt = False


# Make a dict mapping from category name (str) to Category subclasses
CATEGORYNAME2CLASS = {cls.__name__: cls for cls in Category.__subclasses__()}

# Make a dict mapping from activation phrase (str) to category name (str)
ACTIVATIONPHRASE2CATEGORYNAME = {}
for category_class in CATEGORYNAME2CLASS.values():
    for activation_phrase in category_class.activation_phrases:
        assert activation_phrase not in ACTIVATIONPHRASE2CATEGORYNAME
        ACTIVATIONPHRASE2CATEGORYNAME[activation_phrase] = category_class.__name__

# TODO: extend this to have statement class
