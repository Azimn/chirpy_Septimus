POSITIVE_ACKNOWLEDGEMENTS = [
    'yes',
    'i agree',
    'that makes sense',
    'wow',
    'that\'s impressive',
    'impressive',
    'amazing',
    'cool',
    'super',
    'i didn\'t know',
]

GENERAL_BOT_ACKNOWLEDGEMENTS = [
    "Excellent",
    "Certainly",
    "Sure",
    "Remarkable",
    "By all means",
    "Very well",
    "Splendid",
    "Alright"
]

POS_ONE_WORD_ACKNOWLEDGEMENTS = [
    "Remarkable", "How remarkable", "Very good", "Splendid", "Curious", "most curious", "Good heavens", "Alright!"
]

BASIC_ACKNOWLEDGEMENTS = [
    "Sure", "Alright", "Okay then", "So then", "Well", "I see", "In any case", "Anyway", "Anyhow"
]

POST_SHARING_ACK = [
    "I trust you found that of some interest!",
    "In any case, I trust you found that instructive.",
    "Well then, I trust you learned something from it!"
]

DISCUSS_FURTHER_QUESTION = [
    "Do you still wish to discuss {}?",
    "Does the subject of {} still interest you?",
    "Would you care to continue discussing {}?"
]

OFFER_TIL = [
    "I made a curious discovery the other day:",
    "A rather surprising observation, which I confess surprised me also:",
    "I was rather astonished to discover recently that",
    "I read recently that",
    "I recently discovered that"
]

COMMISERATION_ACKNOWLEDGEMENTS = [ # for commiserating
    "Yeah, that is rather disheartening.",
    "That does sound very unfortunate.",
    "Mm, it is a real shame.",
    "Yes, it is a bit disappointing."
]


ERROR_ADMISSION = [
    "I may have made an error in my explanation. My apologies. In any case,",
    "You may well be right. I appear to have confused the matter. In any case,",
    "You may be right. I shall have to investigate it more closely. That aside,",
    "Perhaps you are right. I may have misunderstood the account I read. In any case,"
]
MADE_MISTAKE_ACKNOWLEDGEMENTS = [
    "I may have made an error in my explanation. My apologies.",
    "You may well be right. I appear to have confused the matter."
]

BOT_CHANGE_WIKI_TOPIC_RESPONSES = [
    "A fascinating subject, certainly, but I have exhausted my present knowledge of it.",
    "An interesting subject, though I have little further to offer upon it.",
    "Unfortunately, my knowledge of this subject goes little further"
]

STATEMENT_ACKNOWLEDGEMENT_TEMPLATES = [
    "I think you're right that <mask>.",
    "Yeah, what you're saying about <mask> makes sense.",
    "I also [verb] [thing].",
    "I also feel [thing] is [adjective].",
    "I do think [thing] is a [adjective] [noun]."
]

STATEMENT_DEFAULT_ACKNOWLEDGEMENTS = [
    "Good heavens, that is an interesting observation.",
    "I am quite in agreement."
]

APPRECIATION_ACKNOWLEDGEMENT_TEMPLATES = [
    "I'm glad you learned about <mask>.",
    "I see that <mask>.",
    "Yeah, I think <mask> is really cool.",
    "Yes, <mask> really is [adjective].",
    "I also [verb] [thing].",
    "I'm also passionate about [thing]."
]

APPRECIATION_DEFAULT_ACKNOWLEDGEMENTS = [
    "I'm glad you found that interesting.",
    "Rather remarkable, is it not?",
    "I am pleased that it interested you!"
]

POS_OPINION_RESPONSES = [
    "Quite remarkable!",
    "Yes, I understand your meaning.",
    "Precisely!"
]

NEUTRAL_OPINION_SHARING_RESPONSES = [
    "I see. Thank you for telling me.",
    "Most interesting. Thank you for telling me."
]

RESPONSES_TO_USER_AGREEMENT = [
    "I am pleased we are in agreement!",
    "Precisely!",
    "I am pleased to hear it!"
]

RESPONSES_TO_USER_DISAGREEMENT = [
    "A fair observation, I think.",
    "Yes, that is quite reasonable."
]

ENTITY_INTRODUCTION_TEMPLATES = [
    "To return to an earlier subject, I recall you mentioned {entity_name}. Would you care to discuss it further?",
    "Earlier you appeared to take an interest in {entity_name}. Would you care to discuss it?",
    "Now, to return to an earlier matter. Do you recall our discussion of {entity_name}? Shall we continue it?",
]