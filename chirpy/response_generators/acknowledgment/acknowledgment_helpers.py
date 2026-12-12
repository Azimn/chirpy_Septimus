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
        "I have heard rather interesting accounts of {entity}. I ought to see it for myself.",
        "{entity} is a splendid motion picture; it provides much to discuss in company.",
    ],
    'app_or_website': [
        "I find {entity} rather absorbing, perhaps more than is good for my other occupations.",
        "The rapid adoption of {entity} is a curious illustration of how quickly habits change.",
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
        "Yes, {entity} is an enterprise with an interesting history.",
        "Yes, {entity} is a rather interesting enterprise.",
    ],
    'tourist_attraction': [
        "I should like to see {entity} for myself.",
        "I understand there is a good deal to see at {entity}.",
        "I suspect a visit to {entity} would repay the effort, provided one can escape the crowds.",
    ],
    'general_technology': [
        # These are a mix of things that should be pluralized like "laptop" and things that shouldn't like "cloud computing"
        # There are more like "laptop" so these templates work better for that, while still avoiding pluralizing
        "Sometimes we take technology for granted, but when you think about it, the invention of the {entity} really changed modern life.",
        "Ah yes, {entity}. An amazing piece of engineering.",
    ],
    'musical_group': [
        "The music of {entity} has a rather distinctive character.",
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
        "I can see the appeal of {entity}, though my occupations leave little time for sport.",
    ],
    'book': [
        "I have encountered several favourable accounts of {entity}. It warrants a closer reading.",
        "An acquaintance of mine is reading {entity} and speaks highly of it.",
        "{entity} strikes me as the sort of book that could keep a reader awake well past midnight.",
    ],
    'game': [
        "I understand {entity} can be a rather absorbing diversion.",
        "Indeed, {entity} appears to have a considerable following.",
        "I find {entity} remarkably absorbing. One can sit down to play and discover that three hours have vanished.",
    ],
    'toy': [
        "I can see why one might find {entity} amusing.",
        "There is something agreeable about a diversion that requires no great seriousness, such as {entity}.",
        "Excellent. My acquaintances and I find {entity} rather diverting.",
    ],
    'tv_channel': [
        "Indeed, {entity} has some quite agreeable productions.",
    ],
    'tv_show': [
        "I suspect one could lose a considerable amount of time to {entity}.",
        "An interesting feature of {entity} is its ability to sustain an audience's curiosity.",
        "Several acquaintances have recommended {entity}. Perhaps I ought to examine it.",
    ],
    'sports_team': [
        "I understand that {entity} commands considerable loyalty among its supporters.",
        "I have considerable admiration for {entity}!",
        "{entity} is such an inspirational team.",
    ],
    'athlete': [
        "I admire the performances of {entity}. Such proficiency requires extraordinary determination.",
        "The discipline required to perform at the level of {entity} is considerable.",
        "I take a considerable interest in the fortunes of {entity}.",
    ],
    'historical_period': [
        "I wonder what it would be like to travel backwards in time and witness {entity}.",
        "Ah yes, {entity} is a fascinating period of history.",
    ],
    'academic_subject': [
        # includes classic subjects like Anthropology but also things like Animation, World Population, Construction
        "{entity} is a subject in which the simplest questions can lead to surprisingly complicated answers.",
        "I find the literature on {entity} particularly worth examining.",
        "The difficulty of understanding {entity} is part of its attraction. I have little use for subjects that yield all their secrets immediately.",
    ],
    'anime': [
        "I have a rather consuming interest in {entity}!",
        "Yes, the characters in {entity} are remarkably interesting.",
        "I find {entity} fascinating. I have contemplated studying Japanese to appreciate it more fully.",
    ],
    'comedian': [
        "I understand {entity} has a rather keen sense of the absurd.",
        "I appreciate a comedian such as {entity}. Making people laugh is a more difficult business than it appears.",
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
        "Yes, {entity} is a painting worth examining closely.",
        "I could look at {entity} for hours.",
    ],
    'dance': [
        "I can appreciate the elegance and diversion of {entity}.",
        "I find {entity} quite restorative to my spirits.",
        "I find {entity} an agreeable diversion in the company of acquaintances.",
    ],
    'dancer': [
        "The control and precision displayed by {entity} are quite remarkable.",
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
        "I can understand the affection people have for {entity}s.",  # hack to make it plural
        "I have occasionally considered keeping a {entity}, though my working arrangements are not especially suitable.",
        "Whenever I encounter a {entity}, I find it difficult to resist the temptation to pet it.",
    ],
    'animal': [
        # These need to work for common animals (rabbit) and exotic animals (shark)
        "Ah, {entity}s. What impressive creatures!",  # hack to make it plural
        "You know, I always think that {entity}s are more intelligent than we think.",  # hack to make it plural
        "I find the behaviour of {entity}s particularly interesting.",  # hack to make it plural
    ],
    'taxon': [
        # It's probably an animal, but it could be a plant/food too (see note in ENTITY_GROUPS_CLASSIFICATION)
        "Ah yes, {entity}s, one of nature's greatest treasures.",  # hack to make plural
        "I should very much like to observe {entity}s in their natural surroundings.",  # hack to make plural
        "Hmm, I wonder what it was like when humans first discovered {entity}s.",  # hack to make plural
    ],
    'food': [
        # Might be a dish or an ingredient, a food or drink
        # strawberry, wine, cake, garlic, tic tac, chocolate, nutella, leek, ravioli, hamburger, cinnamon
        # The only way I can see to get all of these to (kinda) work is to precede with "some" or "a bit of"
        "Not everyone likes it, but personally I can never say no to a bit of {entity}. It's so delicious!",
        "This is making me hungry. I would love some {entity} right now.",
        "I can think of worse ways to conclude a day than with some {entity}.",
    ],
    'human': [
        # These should be NEUTRAL in opinion, as people can be controversial
        # The person might be alive or dead
        "Oh yeah, I heard of {entity}. What an interesting life.",
        "Hmm, it seems a lot of people are interested in {entity}.",
        "I'll probably never be able to meet {entity} in person, but I've read some interesting stuff about them online.",
    ],
    'family_member': [
        "I rarely discuss my own family, but the relationship one has with a {entity} can be of considerable importance.",
        "A relationship with a {entity} can have a profound influence on one's life.",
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
