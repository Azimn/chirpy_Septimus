import logging
from typing import Optional, Tuple, List

from chirpy.core.util import get_user_datetime, get_user_dayofweek
from chirpy.response_generators.neural_chat.treelets.abstract_treelet import Treelet
from chirpy.response_generators.neural_chat.state import State
from chirpy.core.response_generator_datatypes import PromptType

logger = logging.getLogger('chirpylogger')


class FutureActivitiesTreelet(Treelet):
    """Talks about activities in the future (after today)"""

    _launch_appropriate = False
    fallback_response = "I wish you every success in the endeavour."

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

        prompt_type = PromptType.GENERIC

        # Get the user's datetime and day of the week
        date_time = get_user_datetime(self.state_manager.user_attributes.user_timezone)  # datetime.datetime / None
        day_of_week = get_user_dayofweek(self.state_manager.user_attributes.user_timezone)  # str / None

        if day_of_week in ['Tuesday', 'Wednesday', 'Thursday']:
            return "Now then, on another matter. It is only {day_of_week}, yet this week seems to have lasted an eternity. I rather look forward to a little leisure. " \
                   "Have you any plans for the weekend?".format(day_of_week=day_of_week), [], prompt_type
        elif day_of_week in ['Friday']:
            return "Permit me a change of subject. The weekend is nearly upon us, a most welcome prospect. Have you any plans for it?", [], prompt_type
        elif date_time and (21 <= date_time.hour or date_time.hour < 2):  # 9pm-2am
            return "On another subject, I see the hour grows rather late. Before retiring, I like to contemplate the possibilities of tomorrow. " \
                   "And you? Have you anything agreeable planned for tomorrow?", [], prompt_type
        else:
            return "There is another matter upon which I would like your opinion. Changes in our circumstances can be remarkably difficult to accommodate. " \
                   "I remind myself that present difficulties need not be permanent. " \
                   "What do you most look forward to doing when the present difficulties have passed?", [], prompt_type

    @property
    def return_question_answer(self) -> str:
        """Gives a response to the user if they ask the "return question" to our starter question"""
        return "I hope to see a few acquaintances again. For the present, I shall have to content myself with correspondence."