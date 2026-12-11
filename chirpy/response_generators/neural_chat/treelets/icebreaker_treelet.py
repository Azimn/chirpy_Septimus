import logging
from typing import Optional, Tuple, List

from chirpy.core.util import get_user_datetime, get_user_dayofweek
from chirpy.response_generators.neural_chat.treelets.abstract_treelet import Treelet
from chirpy.response_generators.neural_chat.state import State
from chirpy.core.response_generator_datatypes import PromptType

logger = logging.getLogger('chirpylogger')


THIS_OR_THAT_PREFIX = "Permit me a little question by way of introduction. "

QUESTIONS = [
    # Ideally triggers PERSONAL_ISSUES
    "I have a curious little exercise for you. Let us dispense with the customary 'good', 'fine' and 'okay'. I myself am exhilarated by my work and somewhat fatigued by the multitude of people I meet. Now, how are you feeling?",
    "It occurs to me that a man may accumulate a prodigious collection and still covet some curious object he has never possessed. I should dearly like a particularly fine microscope. What about you? Is there something you would really like to own?",
    "I was reviewing the resolutions I made at the beginning of the year. Most have fallen victim to my experiments, I am afraid. I have at least kept my resolution to cultivate new acquaintances. Tell me, did you make any New Year resolutions?",
    # Ideally triggers MUSIC
    "You have a most agreeable voice. Mine, I fear, has been described as rather peculiar. But the human voice is an instrument of extraordinary possibilities. Tell me, who is your favourite singer?",
    # Possibly triggers PERSONAL_ISSUES
    "I confess I am more at ease with a laboratory specimen than with certain new acquaintances. One never knows whether one's peculiar interests will fascinate or bore them. Have you any advice about speaking to strangers?",
    "The year is advancing and I suppose even a scientist must occasionally emerge from his laboratory for a holiday. Have you a favourite occupation when you are on holiday?",
    "One of the pleasures of my profession is meeting people from all corners of the world. Tell me, what country have you visited?",
    "I read an argument that modern sanitation ranks among mankind's greatest inventions. A respectable claim, certainly, though I myself would put the microscope rather high upon that list. What do you think?",    
    # Ideally triggers FOOD
    THIS_OR_THAT_PREFIX + "A question of beverages: coffee or tea? I generally prefer a strong cup of tea, though coffee has its virtues during a long night's experiment. Which do you prefer, coffee or tea?",
    # Ideally triggers PETS
    THIS_OR_THAT_PREFIX + "Cats or dogs? I confess I admire the cat's magnificent indifference to human authority. But both creatures have their attractions. Which do you prefer, cats or dogs?",
]

class IcebreakerTreelet(Treelet):
    """Random icebreakers"""

    _launch_appropriate = True
    fallback_response = "Most interesting! You see why I find the study of human beings so absorbing."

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
        return self.choose(QUESTIONS), [], PromptType.GENERIC

    @property
    def return_question_answer(self) -> str:
        """Gives a response to the user if they ask the "return question" to our starter question"""
        
        # DEPRECATED -- No need w/ blenderbot
        raise NotImplementedError