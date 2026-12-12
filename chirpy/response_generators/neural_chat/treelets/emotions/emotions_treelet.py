import logging
import random
from typing import Optional, Tuple, List
from chirpy.response_generators.neural_chat.treelets.abstract_treelet import Treelet
from chirpy.response_generators.neural_chat.state import State
from chirpy.response_generators.neural_chat.treelets.emotions.classify_mood import classify_utterance_mood, UserMood
from chirpy.core.response_generator_datatypes import PromptType

logger = logging.getLogger('chirpylogger')

HOW_ARE_YOU_FEELING_WITH_NAME = "If you will permit a personal question, how are you feeling, {name}?"
HOW_ARE_YOU_FEELING_WITHOUT_NAME = "If you will permit a personal question, how are you feeling?"

STARTER_QUESTIONS = {
    'NO_SHARE': "There is something I have been meaning to ask you.",
    'POS_OTHERS': "On another subject, I have noticed a rather gratifying improvement in people's spirits today!",
    'POS_BOT': "On another matter, I am in remarkably good spirits today!",
    'POS_BOT_STORY': "On another matter, I am in extraordinarily good spirits today! A walk in the fresh air has done wonders for my constitution.",
    'NEG_OTHERS': "On another subject, I have noticed a certain melancholy among my acquaintances of late.",
    'NEG_BOT': "On another matter, I confess I have been rather melancholy of late.",
    'NEG_BOT_STORY': "I confess I have been rather despondent of late. I miss certain acquaintances, and even my work has failed to hold my attention.",
    'NEGOPT_OTHERS': "On another subject, a number of people seem rather dispirited of late. Nevertheless, present circumstances need not remain so indefinitely.",
    'NEGOPT_BOT': "I have been somewhat dispirited of late. Still, I remind myself that even the most disagreeable circumstances may improve.",
    'NEGOPT_BOT_STORY': "My spirits have been rather low of late. Still, one must not assume that present difficulties are permanent. A walk in the fresh air today helped me put matters in perspective.",
}

# Strategies for when the user says they're feeling good without elaborating further
GOOD_NO_ELAB_RESPONSE = "Excellent! I am pleased to hear that your spirits are good."
GOOD_NO_ELAB_STRATEGIES = {
    'PROBE_POS_TIPS': "I should be interested in your methods. What has helped you maintain your good spirits in difficult circumstances?",
    'PROBE_POS_EVENTS': "What has been happening?",
    'PROBE_POS_LIFE': "Do tell me, what agreeable things are happening in your life at present?",
    # 'MUSE': "Taking care of our emotions is so important.",
    # 'TRANSITION': '',
}

# Strategies for when the user says they're feeling neutral without elaborating further
NEUTRAL_NO_ELAB_RESPONSE = "I am pleased to hear that you are reasonably well."
NEUTRAL_NO_ELAB_STRATEGIES = {
    'PROBE_POS_TIPS': "I should be curious to know your methods. What has helped you manage these difficulties?",
    # 'PROBE_NEG': "But if there's anything troubling you, you can tell me about it.",
    # 'MUSE': "Taking care of our emotions is so important.",
    # 'TRANSITION': '',
}

# Response for when the user says they're feeling bad without elaborating further
BAD_NO_ELAB_RESPONSE = "I am sorry to hear that matters have been difficult for you."
BAD_NO_ELAB_STRATEGIES = {
    'WHATS_GOING_ON': "What has happened?",
}

class EmotionsTreelet(Treelet):
    """Talks about user's current/recent emotions"""

    _launch_appropriate = False
    fallback_response = "Thank you for speaking so candidly with me."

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
        return "My own spirits fluctuate considerably. There are splendid days and thoroughly wretched ones."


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
