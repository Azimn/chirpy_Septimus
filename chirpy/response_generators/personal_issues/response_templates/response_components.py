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
    "Thank you for speaking so frankly."
]

##################################################################
#
#   SECTION 2: SUB_*
#
##################################################################

SUB_ACKNOWLEDGEMENT = [
    "Yes, I see.",
    "Right, I see.",
    "Ah, I understand.",
    "I see.",
    "I follow you.",
    "Very well, I see.",
    "I am attending to what you say."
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
    "That's fine.",
    "That is quite all right."
]



##################################################################
#
#   SECTION 3: STATEMENTS_*
#
##################################################################

STATEMENTS_OFFER_LISTEN = [
    "I shall listen if you care to tell me more.",
    "I should be interested to hear more, if you care to speak of it.",
    "Do continue, if you wish.",
    "By all means, continue if you wish.",
    "I am willing to hear more of the matter, should you care to tell me.",
    "If you wish to continue, I shall listen.",
]

STATEMENTS_LISTEN_SHORT = [
    "Very well. I am listening.",
    "Do go on. I am listening."
]

STATEMENTS_EXPRESS_CONFUSION = [
    "Forgive me, I do not quite understand what you are telling me.",
    "I confess I am somewhat puzzled by that.",
    "Forgive me, I do not see what you mean.",
    "I am not quite certain I follow your meaning."
]



STATEMENTS_EXPRESS_OPINION = [
    "I am glad we have discussed the matter.",
    "I am pleased we had occasion to discuss this."
]


"""
    general template:
        # TODO
"""
STATEMENTS_REASSURANCE = [
    "I hope matters will turn out well.",
    "I hope you will be all right.",
    "I hope you will not be too severe with yourself in difficult circumstances.",
    "As with all things, we can only take it one step at a time.",
    "I hope that you'll be able to find a way to make the best of this situation, even if it's not what you wanted.",
    "I hope things will turn out alright in the end, no matter how difficult they may seem now.",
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
    "Thank you for talking to me about this today.",
    "Thank you for your candour."
]

FIRST_TURN_VALIDATE = [
    "I'm sorry to hear that.",
    "That sounds difficult.",
    "That is most unfortunate."
]

STATEMENTS_VALIDATE = [
    "That sounds frustrating.",
    "How dreadful. I am sorry.",
    "A difficult and most unfortunate predicament.",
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
    "Would you like to tell me more about this?",
    "Is there anything else you would like to tell me about this?",
    "Was there something else you would like to talk about regarding this?",
    "Is there anything else you would like to bring up?"
]


QUESTIONS_CHANGE_SUBJECT = [
    "Would you prefer to discuss another subject?",
    "Shall we talk about something else?",
    "Is there another topic you'd like to discuss?"
]

STATEMENTS_CHANGE_SUBJECT = [
    "Let us turn to another subject, then."
]

QUESTIONS_ENCOURAGE_SHARING = [
    # "Could you elaborate?" -- too aggro
    "Would you like to tell me more about that?",
    "Would you like to talk more about that?",
    "Would you care to discuss this further?",
    "Would you care to speak further of what happened?",
    "Would you like to tell me more about what happened?",
    "Is there anything else that happened which you wish me to know?",
    "Is there anything else you care to tell me?",
    "Shall we discuss the matter further?"
]

QUESTIONS_REFLECTIVE = [
    "How long have you been feeling this way?",
    "Is there anything you've been doing to help cope with this?"
]

QUESTIONS_SOLUTION = [
    "Do you think the situation might improve soon?",
    "Is there anyone who might be able to help you get through this?"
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
