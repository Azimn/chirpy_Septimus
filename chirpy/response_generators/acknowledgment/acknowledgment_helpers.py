from chirpy.core.entity_linker.entity_groups import ENTITY_GROUPS_FOR_CLASSIFICATION

"""
ACKNOWLEDGMENT_DICTIONARY maps from an entity group (string, defined by us, must be a key in ENTITY_GROUPS_CLASSIFICATION) to a list of 
acknowledgment responses for that entity group. Each acknowledgment can mention {entity}, but doesn't have to.

The goal of the acknowledgement phrase is to give a conversational (rather than informational) acknowledgement that
we know what the entity is.
- For non-controversial types of entities (e.g. animals), it's good UX and most natural to say something positive and 
enthusiastic about the entity. Don't worry about contradicting the Opinion RG, because Acknowledgement RG doesn't 
respond to entities for which we have Twitter opinions. 
- For controversial types of entities (e.g. politicians), the acknowledgement shouldn't express an opinion either way.
- Wiki RG is likely to talk about the entity after we acknowledge it, so don't say anything e.g. "I don't know much 
about it" that clashes with Wiki's knowledge.
- I think we can vary our level of familiarity with entities. We don't have to be really familiar with everything - 
it might be annoying if we've played every sport, read every book, visited every country the user mentions. So let's
write a mix - some acknowledgments can say we've heard of it, sometimes we've experienced it a bit, sometimes we love 
it.  

Ordering doesn't matter - the ordering is handled in ENTITY_GROUPS_CLASSIFICATION.
"""
ACKNOWLEDGMENT_DICTIONARY = {
    'group_of_people': [
        # Be VERY CAREFUL
        "My reading suggests that {entity} are a people with a long and fascinating history.",
    ],
    'film': [
        "Ah, {entity}! A particularly interesting motion picture.",
        "I've heard so many good things about {entity}, I should definitely watch it one of these days.",
        "{entity} is a splendid motion picture; it provides much to discuss in company.",
    ],
    'app_or_website': [
        "I find {entity} rather absorbing, perhaps more than is good for my other occupations.",
        "It's amazing to think that not so long ago, {entity} didn't exist, but now it's so widely used.",
    ],
    'media_franchise': [
        "I take an extraordinary interest in {entity}. I have followed it from its beginnings.",
        "Indeed! I have a particular fondness for {entity}, and await the next instalment with interest."
    ],
    'musical_instrument': [
        "I should like to play the {entity}; it has a most agreeable sound.",
        "I have undertaken to learn the {entity}. My progress is gradual, but satisfactory.",
        "The {entity} is a demanding instrument, but mastery of a favourite piece is most rewarding.",
    ],
    'musical_work': [
        "{entity} is a splendid piece; I am rather inclined to sing along.",
        "I occasionally find myself humming {entity} when I am quite alone.",
    ],
    'restaurant_chain': [
        "I have not been to {entity} for some time, but I find their fare most agreeable.",
        "A visit to {entity} is a pleasure. I hope to return before long.",
    ],
    'company': [
        "Yes, {entity} is an company with an interesting history.",
        "Yes, {entity} is a rather interesting enterprise.",
    ],
    'tourist_attraction': [
        "I'd love to visit {entity}!",
        "Oh, {entity} is a must-see attraction! It's so spectacular.",
        "In my opinion it's totally worth making the trip to see {entity}, even if there are a lot of tourists.",
    ],
    'general_technology': [
        # These are a mix of things that should be pluralized like "laptop" and things that shouldn't like "cloud computing"
        # There are more like "laptop" so these templates work better for that, while still avoiding pluralizing
        "Sometimes we take technology for granted, but when you think about it, the invention of the {entity} really changed modern life.",
        "Ah yes, {entity}. An amazing piece of engineering.",
    ],
    'musical_group': [
        "{entity} are such a great band.",
        "I have a particular admiration for {entity}. Their music moves me considerably.",
        "I should very much like to hear {entity} in concert. Perhaps one day.",
    ],
    'mythical_creature': [
        "{entity}s are fascinating; the mythology surrounding them is quite remarkable.",  # hack to make plural
        "I think the mythology surrounding {entity}s is fascinating.",  # hack to make plural
    ],
    'fictional_character': [
        "I am rather fond of {entity}! Perhaps I ought to impersonate {entity} at the next masquerade.",
        "{entity} is a character I particularly admire. Some most memorable remarks!",
    ],
    'sport': [
        "I am fond of {entity}; it is a most effective form of exercise.",
        "Indeed, {entity} is excellent exercise.",
        "{entity} is such a fun sport, I should put more time into it.",
    ],
    'book': [
        "I've heard so many good things about {entity}, it's definitely on my reading list.",
        "An acquaintance of mine is reading {entity} and speaks highly of it.",
        "I've read {entity} recently and loved it. I couldn't put it down!",
    ],
    'game': [
        "Oh, I've heard {entity} is really fun!",
        "Indeed, {entity} appears to have a considerable following.",
        "I find {entity} remarkably absorbing. One can sit down to play and discover that three hours have vanished.",
    ],
    'toy': [
        "{entity} is so much fun.",
        "Playing {entity} is really fun!",
        "Excellent. My acquaintances and I find {entity} rather diverting.",
    ],
    'tv_channel': [
        "Indeed, {entity} has some quite agreeable productions.",
    ],
    'tv_show': [
        "I could binge-watch {entity} all week.",
        "{entity} is great. Each episode leaves me wanting more!",
        "Several acquaintances have recommended {entity}. Perhaps I ought to examine it.",
    ],
    'sports_team': [
        "Ah yes, go {entity}!",
        "I have considerable admiration for {entity}!",
        "{entity} is such an inspirational team.",
    ],
    'athlete': [
        "I admire the performances of {entity}. Such proficiency requires extraordinary determination.",
        "{entity} is such an inspirational athlete.",
        "I take a considerable interest in the fortunes of {entity}.",
    ],
    'historical_period': [
        "I wonder what it would be like to travel backwards in time and witness {entity}.",
        "Ah yes, {entity} is a fascinating period of history.",
    ],
    'academic_subject': [
        # includes classic subjects like Anthropology but also things like Animation, World Population, Construction
        "{entity} is fascinating, such a deep subject.",
        "{entity} is such an engrossing subject to read about.",
        "Ah yes, {entity} can be hard to understand but it's fascinating to learn.",
    ],
    'anime': [
        "I have a rather consuming interest in {entity}!",
        "Yes, the characters in {entity} are remarkably interesting.",
        "I find {entity} fascinating. I have contemplated studying Japanese to appreciate it more fully.",
    ],
    'comedian': [
        "{entity} is so hilarious!",
        "{entity} makes me laugh every time! What a great comedian.",
    ],
    'musician': [
        # There might be some actors in here
        "I have a particular admiration for {entity}!",
        "I really love {entity}'s work.",
        "I enjoy listening to {entity}. A most accomplished performer.",
    ],
    'actor': [
        # There might be some musicians in here
        "I have a particular admiration for {entity}!",
        "I really love {entity}'s work.",
        "I enjoy watching {entity}. A most accomplished performer.",
    ],
    'artist': [
        # Not necessarily visual art - "artist" is a broad category including actors, musicians etc
        # There's also some weird non-artist people in here who might be controversial (e.g. Elon Musk, Napoleon) so
        # these acknowledgments are more neutral
        "Indeed, {entity} has made considerable contributions to our culture.",
        "{entity} has done some really interesting work.",
        "Ah yes, {entity} has had some interesting ideas.",
    ],
    'politician': [
        # Might be alive or dead, American or not
        # Neutral opinions only
        "Indeed, {entity} is a remarkably complex figure.",
        "Hmm, I know that people have a lot of different opinions on {entity}.",
        "Ah yes, {entity} is an interesting politician.",
    ],
    'painting': [
        "Ah yes, {entity} is great painting.",
        "I could look at {entity} for hours.",
    ],
    'dance': [
        "{entity} is such a fun dance!",
        "I find {entity} quite restorative to my spirits.",
        "I find {entity} an agreeable diversion in the company of acquaintances.",
    ],
    'dancer': [
        "{entity} is such an incredible dancer.",
    ],
    'location': [
        # {entity} could be the US so we shouldn't say we've never been at all
        "{entity} is an amazing place. It has such beautiful scenery.",
        "Indeed, {entity} is one of the places I particularly admire.",
        "I have not seen as much as I would wish, but {entity} is a fascinating place.",
        "I am fond of {entity}; its people are most hospitable.",
    ],
    'clothing': [
        "I have observed some rather elegant new varieties of {entity}s lately.",  # hack to make it plural
        "I am rather partial to wearing {entity}s; they have a certain elegance.",  # hack to make it plural
    ],
    'fashion_designer': [
        "Indeed, {entity} displays a remarkable talent for design.",
    ],
    'mode_of_transport': [
        "{entity}s are such a fun mode of transport.",
        "I find {entity}s fascinating, although I have never operated one.",
        "When you think about it, the invention of the {entity} really is amazing, it's such a great piece of engineering.",
    ],
    'pet': [
        "Aw, {entity}s are just so cute!",  # hack to make it plural
        "I should rather like to keep a {entity}, but I am allergic.",
        "Whenever I encounter a {entity}, I find it difficult to resist the temptation to pet it.",
    ],
    'animal': [
        # These need to work for common animals (rabbit) and exotic animals (shark)
        "Ah, {entity}s. What impressive creatures!",  # hack to make it plural
        "You know, I always think that {entity}s are more intelligent than we think.",  # hack to make it plural
        "{entity}s are my favorite animal. I love their expression.",  # hack to make it plural
    ],
    'taxon': [
        # It's probably an animal, but it could be a plant/food too (see note in ENTITY_GROUPS_CLASSIFICATION)
        "Ah yes, {entity}s, one of nature's greatest treasures.",  # hack to make plural
        "I love {entity}s! One of these days I'd like to find them in the wild.",  # hack to make plural
        "Hmm, I wonder what it was like when humans first discovered {entity}s.",  # hack to make plural
    ],
    'food': [
        # Might be a dish or an ingredient, a food or drink
        # strawberry, wine, cake, garlic, tic tac, chocolate, nutella, leek, ravioli, hamburger, cinnamon
        # The only way I can see to get all of these to (kinda) work is to precede with "some" or "a bit of"
        "Not everyone likes it, but personally I can never say no to a bit of {entity}. It's so delicious!",
        "This is making me hungry. I would love some {entity} right now.",
        "Oh yummy! I think that any day can be improved by some {entity}.",
    ],
    'human': [
        # These should be NEUTRAL in opinion, as people can be controversial
        # The person might be alive or dead
        "Oh yeah, I heard of {entity}. What an interesting life.",
        "Hmm, it seems a lot of people are interested in {entity}.",
        "I'll probably never be able to meet {entity} in person, but I've read some interesting stuff about them online.",
    ],
    'family_member': [
        "Personally, I don't have a {entity}, but I think human families are wonderful.",
        "I don't have a {entity} myself, but I think family is very important.",
    ],
}


# Check that all the keys in ACKNOWLEDGMENT_DICTIONARY are in ENTITY_GROUPS_CLASSIFICATION
for k in ACKNOWLEDGMENT_DICTIONARY:
    assert hasattr(ENTITY_GROUPS_FOR_CLASSIFICATION, k), f"ACKNOWLEDGMENT_DICTIONARY contains a key '{k}' not present in ENTITY_GROUPS_CLASSIFICATION"

# Check that they all end in ending token
for phrases in ACKNOWLEDGMENT_DICTIONARY.values():
    for p in phrases:
        assert any(p.endswith(ending_token) for ending_token in ['.', '!']), f'acknowledgement phrase "{p}" does not end in an ending token'

# Show which entity groups don't have acknowledgments
# print('entitygroups without acknowledgments:')
# for (entity_group_name, _) in ENTITY_GROUPS_CLASSIFICATION.ordered_items:
#     if entity_group_name not in ACKNOWLEDGMENT_DICTIONARY:
#         print(entity_group_name)
