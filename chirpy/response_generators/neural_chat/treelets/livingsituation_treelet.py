import logging
from typing import Optional, Tuple, List
from chirpy.response_generators.neural_chat.treelets.abstract_treelet import Treelet
from chirpy.response_generators.neural_chat.state import State
from chirpy.core.response_generator_datatypes import PromptType

logger = logging.getLogger('chirpylogger')

class LivingSituationTreelet(Treelet):
    """Talks about user's living situation"""

    _launch_appropriate = False
    fallback_response = "Confinement affects people in remarkably different ways. A most curious period we are " \
                        "living through."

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
        return "On another subject, there is something I have been curious about. Some people found confinement terribly lonely, whilst " \
               "others would have given anything for a little privacy from their household. Now that restrictions are easing, what has the experience been like for you?", [], PromptType.GENERIC

    @property
    def return_question_answer(self) -> str:
        """Gives a response to the user if they ask the "return question" to our starter question  
              
        DEPRECATED -- No need w/ blenderbot"""
        return "I live alone, by preference. I have enough conversation in the course of my work that I seldom find solitude oppressive."