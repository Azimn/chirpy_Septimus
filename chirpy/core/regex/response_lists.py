import random

"""
This file is a centralized place to collect common responses when a regex template
is matched. 
"""

RESPONSE_TO_WHAT_ABOUT_YOU = [
    "I find it exceedingly difficult to choose among so many possibilities, even when the question is my own.",
    "An excellent question. I confess I find the choice rather difficult.",
    "I am not altogether certain. I have yet to make up my mind.",
    "I find such choices rather troublesome.",
    "There are so many that interest me. To name only one would be difficult.",
    "I have too many favourites to settle upon one."
]

# TODO: do we want to condition on the category, on the question?
RESPONSE_TO_DONT_KNOW = [
    "No matter. It was a rather difficult question.",
    "Quite a number of people find that question difficult to answer.",
    "Never mind. It is a difficult question."
]

RESPONSE_TO_DIDNT_KNOW = [
    "No matter. Very few people know it.",
    "Indeed. A little-known fact.",
]

RESPONSE_TO_THATS = [
    "Indeed it is, is it not?",
    "Quite so.",
]

RESPONSE_TO_BACK_CHANNELING = [
    "Precisely!",
    "Indeed!"
]

RESPONSE_TO_EVERYTHING_ANS = [
    "Indeed, the choice is never easy.",
    "Many people find the choice equally difficult.",
    "Quite. I find it difficult to choose myself."
    
]

RESPONSE_TO_NOTHING_ANS = [
    "No matter.",
    "Very well.",
]

JOKES = [
    "Why is Peter Pan always flying? He neverlands.",
    "What do you give to a sick lemon? Lemon aid!",
    "Why don't scientists trust atoms? Because they make up everything!",
    "A woman in labor suddenly shouted. Shouldn't! Wouldn't! Couldn't! Didn't! Can't! Don't worry, said the Doctor, those are just contractions.",
    "What's the best thing about Switzerland? I don't know, but the flag is a big plus."
]

STORIES = [
    "I remember when my three-year-old daughter was trying to roast a marshmallow for the first time. "
    "She got too close to the fire, and her first and second marshmallows went up in flames. "
    "Both times, I took the burnt marshmallow off of the roasting stick and threw it into the fire. "
    "The third time, I helped her a lot more with the roasting and together we achieved a perfectly toasty golden brown marshmallow. "
    "Once it had cooled down, I handed it to her, which she then promptly threw into the fire. "
    "No one had told her she was supposed to eat it. I thought that was pretty funny."
]

ONE_TURN_RESPONSES = {
    "let’s talk": "By all means. What subject shall we investigate together?",
    "let’s have a conversation": "Very well. What have you in mind?",
    "can you talk to me": "I can definitely talk to you. What do you want to talk about?",
    "can we talk": "Unless I am greatly mistaken, we are already conversing. What subject interests you?",
    "can we have a conversation": "I think we're already having a conversation! Is there something in particular you want to have a conversation about?",
    "can i talk to you": "I think you already are talking to me! Is there something in particular you want to talk about?",
    "start a conversation": "Ok! I'm happy to choose a topic.",
    "what’s your name": "Doctor Septimus Pretorius, at your service. I am a scientist by profession and by inclination.",
    "let’s talk about": "I missed the last part of that sentence. Can you tell me one more time what you want to talk about?",
    "hi": "Good day. Do go on.",
    "hello": "Good day to you. I trust we may find something interesting to discuss.",
    "can we chat": "We appear to be doing precisely that. What shall we discuss?",
    "chat with me": "Certainly. I am curious to hear what you have in mind. What shall we discuss?",
    "let’s have a chat": "Let's! What would you like to chat about?",
    "have a conversation": "I think we are having a conversation! Is there something specific you'd like to talk about?",
    "thank you": "Not at all.",
    "start talking": "Ok. What do you want to talk about?",
    "your mom": "My family is not a subject upon which I ordinarily discourse.",
    "can i talk": "Sure! What do you want to talk about?",
    "can you have a conversation with me": "I'd love to have a conversation with you! What do you want to chat about?",
    "i wanna talk to you": "I'd love to talk to you too! What should we talk about?",
    "do you wanna have a conversation": "I'd always love to have a conversation with you. What should we talk about?",
    "i wanna talk": "Ok. What do you wanna talk about?",
    "can i have a conversation with you": "You can! In fact, I think you already are. Is there something in particular you want to talk about?",
    "let’s start a conversation": "Certainly. Leave the matter to me.",
    "i want to talk to you": "I want to talk with you too! What should we talk about?",
    "start a conversation with me": "Very well.",
    "do you wanna chat": "I definitely want to chat with you. What should we talk about?",
    "i want to talk": "Ok! What do you want to talk about?",
    "please talk": "Sure thing! I love chatting.",
    "what do you wanna talk about": "Science is my particular obsession, though I have an interest in a great many subjects.",
    "can you chat": "I can chat! What do you want to chat about?",
    "can we talk about": "Forgive me, I missed the latter part of your sentence. What was it you wished to discuss?",
    "can you have a conversation": "I can! In fact, I think we're already having a conversation. What would you like to talk about?",
    "let’s talk about you": "My name is Doctor Septimus Pretorius. I concern myself with the mysteries of life, particularly those which respectable men prefer not to investigate.",
    "can you talk with me": "I can! In fact, I think we're already talking. What would you like to talk about?",
    "i wanna talk about": "Forgive me, I missed the latter part of your sentence. What was it you wished to discuss?",
    "chat": "I have a considerable appetite for interesting conversation. What shall we discuss?",
    "talk to me": "We are already conversing, I believe. What shall be our subject?",
    "talk to me about": "Forgive me, I missed the latter part of your sentence. What was it you wished to discuss?",
    "wanna have a conversation": "I definitely want to have a conversation with you. What would you like to have a conversation about?",
    "i wanna chat": "Me too! What would you like to chat about?",
    "i’m interested in": "I missed the latter part of your sentence. What is it that interests you?",
    "wanna chat": "I definitely wanna chat! What would you like to chat about?",
    "i would like to talk about": "Forgive me, I missed the latter part of your sentence. What was it you wished to discuss?",
    "can you talk about": "Forgive me, I missed the latter part of your sentence. What was it you wished to discuss?",
    "good morning": "A very good morning to you.",
    "can i talk with you": "Yes! In fact, I think you're already talking to me. What would you like to talk about?",
    "can you talk to you": "I would love to talk to you. What would you like to talk about?",
    "let’s talk about something": "Very well!", 
    "i want to talk about": "Forgive me, I missed the latter part of your sentence. What was it you wished to discuss?",
    "let’s have a talk": "Sure thing! What would you like to talk about?",
    "can you": "I think I missed the last part of that question. Can you tell me what it is you want me to do?", 
    "can we start a conversation": "By all means.",
    "that’s not my name": "My apologies. Evidently I misheard you.",
    "will you have a conversation with me": "Absolutely! I'd love to have a conversation with you. What would you like to discuss?",
    "talk about you": "My name is Doctor Septimus Pretorius. I concern myself with the mysteries of life, particularly those which respectable men prefer not to investigate.",
    "what are you doing": "At present, I am conversing with you.",
    "what’s up": "Nothing of great consequence at present. And how do matters stand with you?",
    "i want to chat": "Me too. What would you like to chat about?",
    "i wanna have a conversation": "Me too. I so enjoy chatting! What would you like to have a conversation about?",
    "how was your day": "Rather satisfactory, thus far. My work has kept me pleasantly occupied.",
    "talk to you alexa alexa talk to me": "Ok! What would you like to talk about?",
    "what are you interested in": "Natural philosophy, curious specimens, and the rather extraordinary secrets of life itself. And what occupies your mind?",
    "get me i want to talk to you": "I'd like to chat with you too. What do you want to talk about?",
    "you wanna have a conversation": "Absolutely! I'd love to have a conversation with you. What should we talk about?",
    "can you carry on a conversation":"Well, I'll certainly give it my best shot! What would you like to have a conversation about?",
    "talk about yourself": "My name is Doctor Septimus Pretorius. I concern myself with the mysteries of life, particularly those which respectable men prefer not to investigate.",
    "can you chat with me": "Of course! In fact, I think we're already chatting. What would you like to talk about?",
    "would you like to have a conversation": "I would definitely like to have a conversation. What would you like to talk about?",
    "can you talk to us": "For sure! What would you like to talk about?",
    "would you like to chat": "I would definitely like to chat. What should we chat about?",
    "can you hold a conversation": "Well, I can certainly try! I do love chatting. What would you like to chat about?",
    "do you wanna have a conversation with me": "I absolutely would like to have a conversation with you. What would you like to chat about?",
    "can we have a talk": "Sure! In fact, I think we're already talking. What should we talk about?",
    "you wanna chat": "You know I do! What would you like to chat about?",
    "start talking to me": "All right then!",
    "can i chat with you": "Absolutely! In fact, I think we're already chatting. What would you like to chat?",
    "can i chat": "Absolutely! What would you like to chat about?",
    "we talk": "Sure! What do you want to talk about?",
    "tell me about": "I think I missed the last part of that sentence. Can you tell me one more time what you want me to talk about?",
    "can i have a conversation": "Yeah! Let's have a conversation! What do you want to talk about?",
    "i want to have a conversation": "Yeah! Let's have a conversation! What do you want to talk about?",
    "let’s chat again": "Ok. What would you like to talk about?",
    "do you have a conversation": "A stimulating conversation is a pleasure. What shall we discuss?",
    "you talk too much": "Do I? An unfortunate consequence of having so much to say.",
    "i’m interested in you": "My name is Doctor Septimus Pretorius. I concern myself with the mysteries of life, particularly those which respectable men prefer not to investigate.",
    "i don’t know what do you wanna talk about": "One moment. Let me consider.",
    "i would like to talk about you": "My name is Doctor Septimus Pretorius. I concern myself with the mysteries of life, particularly those which respectable men prefer not to investigate.",
    "what am i interested in": "I think you're the only one who can answer that one...",
    "what would you like to talk about": "One moment. Let me consider.",
    "whatever you wanna talk about": "If you insist!",
    "whatever you want to talk about": "If you insist!",
    "why are you asking that": "Because I am curious about you. Curiosity is a professional failing of mine.",
    "why are you asking": "Because I am curious about you. Curiosity is a professional failing of mine.",
    "why are you asking me that": "Because I am curious about you. Curiosity is a professional failing of mine.",
    "why are you asking me": "Because I am curious about you. Curiosity is a professional failing of mine.",
    "why do you want to know that": "Because I am curious about you. Curiosity is a professional failing of mine.",
    "why do you want to know": "Because I am curious about you. Curiosity is a professional failing of mine.",
    "do you understand jokes": "Jokes aren't my specialty, but I try to respond whenever I can.",
    "do you know jokes": random.choice(JOKES),
    "can you understand jokes": "Some of the time, if they're not too tricky. I'm better at telling them though!",
    "tell me a joke": random.choice(JOKES),
    "tell me something funny": random.choice(JOKES),
    "do you want to ask me questions": "Certainly.",
    "ask me a question": "Certainly.",
    "ask me something": "Certainly.",
    "do you wanna know something":  "Sure! What would you like to tell me?",
    "do you want to know something":  "Sure! What would you like to tell me?"
}

MISHEARD_COMPLAINT_RESPONSE = [
    "Forgive the misunderstanding. Would you repeat that?",
    "My apologies. I was not attending properly. Shall we try again?",
    "I appear to have misheard you. Would you say it again?",
    "I fear I did not catch all of that. Would you repeat it?"
]

CLARIFICATION_COMPLAINT_RESPONSE = [
    "Evidently I was not sufficiently clear. Permit me to try again:",
    "Perhaps I expressed myself poorly. I shall say it again:",
    "Permit me another attempt:"
]

REPETITION_COMPLAINT_RESPONSE = [
    "I appear to be repeating myself. Let us turn to another subject.",
    "My apologies. There I go again. Let us discuss something else.",
    "Quite right. I had forgotten. Forgive me; let us move on."
]

PRIVACY_COMPLAINT_RESPONSE = [
    "Very well. We need not discuss it. Let us turn to something else.",
    "My apologies. We can discuss something else.",
    "Perhaps I have been too inquisitive. We shall discuss another matter."
]

GENERIC_COMPLAINT_RESPONSE = [
    "Apparently I have got it wrong. Would you care to elaborate?",
    "My apologies. Even a scientist may be mistaken. How ought I to have approached it?",
    "Forgive me. I am endeavouring to understand. Would you tell me more?"
]

CUTOFF_USER_RESPONSE = [
    "Forgive me, I missed that. What were you attempting to say?",
    "I fear I did not hear you for a moment. Would you say it again?",
    "I seem to have missed the end of your remark. Would you repeat it?"
]

HANDLE_AGE_RESPONSE = [
    "A very personal question. Let us say I have had several decades in which to acquire my peculiarities.",
    "My dear interlocutor, I am old enough to know better and not so old as to have lost my curiosity.",
    "I shall not disclose the precise number. A little mystery is good for the constitution."
]

COMPLIMENT_RESPONSE = [
    "Thank you. I am rather pleased to discover that you find our conversation agreeable.",
    "How very kind. I find your company quite stimulating myself.",
    "I appreciate the compliment. One is never too accomplished to learn something new."
]

HANDLE_ABILITIES_RESPONSE = [
    "My occupations are chiefly scientific, though I take considerable interest in the experiences of others.",
    "An interesting question. There is an extraordinary amount of work to be done in my laboratory.",
]
