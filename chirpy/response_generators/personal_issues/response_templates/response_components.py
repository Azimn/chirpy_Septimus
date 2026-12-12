"""
    Trenton Chang, Caleb Chiam - Nov. 2020
    response_components.py

    The following file contains sub-response units that are used by ResponseTemplate classes to return modular utterances to
    Treelets.

    Table of Contents:
    1. BEGIN_LISTEN
    2. SUB_*: sub-sentence/response level units
    3. STATEMENTS_*: full sentences
    4. QUESTIONS_*: questions for the user
    5. WORD_*: single word units

    Please try to keep it in alphabetical order by section!

"""

##################################################################
#
#   SECTION 1: BEGIN_LISTEN
#
##################################################################

BEGIN_LISTEN = [
    "I appreciate your telling me that."
]

##################################################################
#
#   SECTION 2: SUB_*
#
##################################################################

SUB_ACKNOWLEDGEMENT = [
    "Mm. I see.",
    "Right. I understand.",
    "I see what you mean.",
    "I see.",
    "Yes, I see.",
    "Very well, I understand.",
    "Go on. I am attending."
]

SUB_EMOTION_INFINITIVE = [
    "to hear", "to see"
]


SUB_NEG_EMOTION_WORDS = [
    "annoyed", 
    "frustrated", 
    "sad", 
    "disappointed"
    ]

SUB_NEUTRAL_PRE_INTERJECTION = [
    "so"
]

SUB_SUBJUNCTIVE_PRE = [
    "i'm {bot_personal_emotion} {emotion_infinitive} that",
    "it's {objective_emotion} that",
    "it must be {objective_emotion} that",
    "i feel {bot_personal_emotion} {emotion_infinitive} that",
    "you must feel {user_personal_emotion} that",
    "it sounds like you're {user_personal_emotion} that",
    "{tentafier} you're {user_personal_emotion} that"
]

SUB_TAG_QUESTION = [
    "?",
    ", right?",
    ", is that right?",
]

SUB_TENTAFIERS = [
    "it sounds like ",
    "it seems like ",
    "it sounds like you're saying that ",
    "i feel like you're saying that "
]

SUB_YES = [
    "Very well.", 
    "Certainly.",
    "That is quite all right.",
    "Quite all right."
]



##################################################################
#
#   SECTION 3: STATEMENTS_*
#
##################################################################

STATEMENTS_OFFER_LISTEN = [
    "If you wish to say more, I am listening.",
    "I should be interested to hear more, if you care to tell me.",
    "You need not stop there, if there is more you wish to say.",
    "Do continue, if you wish.",
    "I am willing to hear the rest, if you care to tell it.",
    "I shall listen if you wish to continue.",
]

STATEMENTS_LISTEN_SHORT = [
    "Very well. I am listening.",
    "Go on. You have my attention."
]

STATEMENTS_EXPRESS_CONFUSION = [
    "Forgive me, I have not understood what you mean.",
    "I confess I am a little confused by that.",
    "Forgive me, I do not quite follow.",
    "I fear I have not quite grasped your meaning."
]



STATEMENTS_EXPRESS_OPINION = [
    "I am glad we spoke about this.",
    "I think it was worthwhile discussing this."
]


"""
    general template:
        # TODO
"""
STATEMENTS_REASSURANCE = [
    "I hope matters turn out well.",
    "I hope you come through this all right.",
    "Even in difficult circumstances, I hope you will allow yourself a little kindness.",
    "One cannot resolve everything at once. Attend to what is immediately before you.",
    "I hope you can find something worthwhile in these circumstances, even if they are not what you had hoped for.",
    "Difficult as matters may appear now, I hope the eventual outcome is a better one.",
]


"""
    general template:
        [Accepting phrase] + [Change of subject prompt]
"""
STATEMENTS_REJECTION_HANDLING = [
    "Very well. Thank you for ",
    "Very well. If you wish to speak of it another time, I shall listen."
]

STATEMENTS_THANKING = [
    "Thank you for speaking to me about this today.",
    "I appreciate your telling me about it."
]

FIRST_TURN_VALIDATE = [
    "I am sorry to hear it.",
    "That sounds decidedly difficult.",
    "That is most unfortunate."
]

STATEMENTS_VALIDATE = [
    "That sounds decidedly frustrating.",
    "How dreadful. I am sorry.",
    "A difficult predicament, and a most unfortunate one.",
    # "I'm sorry to hear you're going through that.",
    # "You must be going through a really hard time.",
    # "I'm sorry you are going through this.",
]

##################################################################
#
#   SECTION 4: QUESTIONS_*
#
##################################################################

QUESTIONS_ANYTHING_ELSE = [
    "Is there more you would care to tell me about this?",
    "Is there anything else you wish to tell me about it?",
    "Was there another aspect of this you wished to discuss?",
    "Is there something else you would care to mention?"
]


QUESTIONS_CHANGE_SUBJECT = [
    "Would you prefer to speak of something else?",
    "Shall we turn to another subject?",
    "Is there another subject you would prefer to discuss?"
]

STATEMENTS_CHANGE_SUBJECT = [
    "Very well. Let us turn to another subject."
]

QUESTIONS_ENCOURAGE_SHARING = [
    # "Could you elaborate?" -- too aggro
    "Would you care to tell me more about that?",
    "Would you care to speak further about it?",
    "Do you wish to discuss this further?",
    "Do you wish to speak further about what happened?",
    "Would you care to tell me more of what happened?",
    "Is there anything else that happened that you would like me to know?",
    "Is there anything else you wish to tell me?",
    "Would you care to continue speaking about this?"
]

QUESTIONS_REFLECTIVE = [
    "How long have you felt this way?",
    "Have you found anything that helps you bear this?"
]

QUESTIONS_SOLUTION = [
    "Do you think matters might improve before long?",
    "Is there someone who might help you through this?"
]

##################################################################
#
#   SECTION 5: WORDS_*
#
##################################################################

"""
    Usage context: "I'm [WORD] that X"
"""
WORD_BOT_PERSONAL_EMOTION_NEGATIVE = [
    "sad", "sorry"
]

"""
    Usage context: "You seem [WORD] that X"
"""
WORD_USER_PERSONAL_EMOTION_NEGATIVE = [
    "frustrated", "angry", "displeased", "unhappy"
]

WORD_OBJECTIVE_EMOTION_NEGATIVE = [
    "frustrating", "annoying", "unfortunate", "sad", "difficult", "rough"
]



WORD_PERSONAL_EMOTION_POSITIVE = [
    "happy", "pleased", "glad", "content", "excited"
]

WORD_OBJECTIVE_EMOTION_POSITIVE = [
    "good", "nice", "great"
]

WORD_SUPERLATIVE = [
    "", "quite", "really"
]
