import logging
import random
from typing import Optional, Tuple, List
from chirpy.response_generators.neural_chat.treelets.abstract_treelet import Treelet
from chirpy.response_generators.neural_chat.state import State
from chirpy.response_generators.neural_chat.treelets.emotions.classify_mood import classify_utterance_mood, UserMood
from chirpy.core.response_generator_datatypes import PromptType

logger = logging.getLogger('chirpylogger')

HOW_ARE_YOU_FEELING_WITH_NAME = "Permit me a personal question, {name}. How are you feeling?"
HOW_ARE_YOU_FEELING_WITHOUT_NAME = "Permit me a personal question. How are you feeling?"

STARTER_QUESTIONS = {
    'NO_SHARE': "There is something else I meant to ask you.",
    'POS_OTHERS': "On another matter, people seem to be in remarkably good spirits today.",
    'POS_BOT': "On another matter, I find myself in exceptionally good spirits today!",
    'POS_BOT_STORY': "On another matter, I am in exceptionally good spirits today. I took a walk outside just now. Extraordinary what a little fresh air can do!",
    'NEG_OTHERS': "On another matter, I have noticed a certain despondency among people lately.",
    'NEG_BOT': "On another matter, I confess I have been rather low in spirits of late.",
    'NEG_BOT_STORY': "On another matter, I confess I have been rather low in spirits of late. I miss the company of certain friends, and my concentration has suffered for it.",
    'NEGOPT_OTHERS': "On another matter, I have noticed a certain despondency among people lately. One must remember that present circumstances need not be permanent.",
    'NEGOPT_BOT': "On another matter, I confess I have been rather low in spirits of late. Still, I have reason to believe matters will improve.",
    'NEGOPT_BOT_STORY': "On another matter, I confess I have been rather low in spirits of late. Still, I have reason to believe matters will improve. I took a walk earlier today, and the fresh air put things in rather better perspective.",
}

# Strategies for when the user says they're feeling good without elaborating further
GOOD_NO_ELAB_RESPONSE = "Excellent. I am pleased to hear it."
GOOD_NO_ELAB_STRATEGIES = {
    'PROBE_POS_TIPS': "I should be curious to know your method. What has helped you keep your spirits up in these difficult times?",
    'PROBE_POS_EVENTS': "What has been happening?",
    'PROBE_POS_LIFE': "Tell me, what are the particular pleasures in your life at present?",
    # 'MUSE': "Taking care of our emotions is so important.",
    # 'TRANSITION': '',
}

# Strategies for when the user says they're feeling neutral without elaborating further
NEUTRAL_NO_ELAB_RESPONSE = "I am pleased to hear you are managing."
NEUTRAL_NO_ELAB_STRATEGIES = {
    'PROBE_POS_TIPS': "I should be curious to know. What have you found helpful in managing these difficult times?",
    # 'PROBE_NEG': "But if there's anything troubling you, you can tell me about it.",
    # 'MUSE': "Taking care of our emotions is so important.",
    # 'TRANSITION': '',
}

# Response for when the user says they're feeling bad without elaborating further
BAD_NO_ELAB_RESPONSE = "I am sorry things have been difficult for you."
BAD_NO_ELAB_STRATEGIES = {
    'WHATS_GOING_ON': "What has been troubling you?",
}

class EmotionsTreelet(Treelet):
    """Talks about user's current/recent emotions"""

    _launch_appropriate = False
    fallback_response = "I appreciate your speaking so frankly."

    def get_starter_question_and_labels(self, state: State, for_response: bool = False, for_launch: bool = False) -> Tuple[Optional[str], List[str]]:
        """
        Inputs:
            response: if True, the provided starter question will be used to make a response. Otherwise, used to make a prompt.

        Returns a tuple of:
            - A starter question (str), or None (if it's not appropriate for this treelet to ask a starter question at this time).
            - Labels for the starter question, that should go in the state.
            - priority: ResponsePriority or PromptType
        """
        if for_response:
            return None, [], None

        # Get user name
        user_name = getattr(self.state_manager.user_attributes, 'name', None)  # str or None
        user_name_presence = 'USER_NAME_PRESENT' if user_name is not None else 'USER_NAME_NOT_PRESENT'  # 'USER_NAME_PRESENT' or 'USER_NAME_NOT_PRESENT'

        # Sample whether to use user's name
        use_name = random.choice(['USE_NAME', 'DONT_USE_NAME']) if user_name_presence == 'USER_NAME_PRESENT' else 'DONT_USE_NAME'

        # Sample which strategy to use
        strategy = random.choice(list(STARTER_QUESTIONS.keys()))

        # Compose starter question
        starter_question = "{} {}".format(STARTER_QUESTIONS[strategy], HOW_ARE_YOU_FEELING_WITH_NAME.format(name=user_name) if use_name=='USE_NAME' else HOW_ARE_YOU_FEELING_WITHOUT_NAME)
        logger.primary_info(f'Given that user_name_presence={user_name_presence}, we sampled strategy={strategy} and use_name={use_name}, so starter_question="{starter_question}"')
        return starter_question, [strategy, use_name, user_name_presence], PromptType.GENERIC


    @property
    def return_question_answer(self) -> str:
        """Gives a response to the user if they ask the "return question" to our starter question
                
        DEPRECATED -- No need w/ blenderbot"""
        return "As for myself, there are days of exhilaration and days I would rather forget."


    def optionally_get_nonneural_response(self, history: List[str]):
        """
        If we should give a non-neural response instead of calling remote module, give the response here.

        Inputs:
            history: odd-length list of strings, starting and ending with user utterances

        Returns:
            non_neural_response: str or None.
            user_labels: any additional labels that should be applied to the user utterance on this turn
            bot_labels: any additional labels that should be applied to the bot utterance on this turn
        """
        # If the user isn't responding to the starter_q on this turn, return None
        if len(history) != 3:  # ['', starter_q, user_response]
            return None, [], []

        # Classify user mood
        user_utterance = history[-1]
        user_mood = classify_utterance_mood(user_utterance)

        # Give a response according to user mood and strategy
        if user_mood == UserMood.GOOD_NO_ELAB:
            strategy, response = random.choice(list(GOOD_NO_ELAB_STRATEGIES.items()))
            logger.primary_info(f'User gave {user_mood} response. Sampled strategy {strategy}.')
            return "{} {}".format(GOOD_NO_ELAB_RESPONSE, response), [user_mood], [strategy]
        elif user_mood == UserMood.NEUTRAL_NO_ELAB:
            strategy, response = random.choice(list(NEUTRAL_NO_ELAB_STRATEGIES.items()))
            logger.primary_info(f'User gave {user_mood} response. Sampled strategy {strategy}.')
            return "{} {}".format(NEUTRAL_NO_ELAB_RESPONSE, response), [user_mood], [strategy]
        elif user_mood == UserMood.BAD_NO_ELAB:
            strategy, response = random.choice(list(BAD_NO_ELAB_STRATEGIES.items()))
            logger.primary_info(f'User gave {user_mood} response. Sampled strategy {strategy}.')
            return "{} {}".format(BAD_NO_ELAB_RESPONSE, response), [user_mood], [strategy]
        elif user_mood == UserMood.OTHER:
            logger.primary_info(f'User gave {user_mood} response, so using DialoGPT to respond.')
            return None, [user_mood], []
        else:
            raise ValueError(user_mood)
