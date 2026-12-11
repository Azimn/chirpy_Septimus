import logging
import random

from chirpy.core.response_generator import Treelet
from chirpy.core.response_priority import ResponsePriority
from chirpy.core.response_generator_datatypes import ResponseGeneratorResult, PromptResult, PromptType, AnswerType
from chirpy.response_generators.music.response_templates import handle_opinion_template
from chirpy.response_generators.music.music_helpers import ResponseType
from chirpy.response_generators.music.state import ConditionalState

logger = logging.getLogger('chirpylogger')


class HandleOpinionTreelet(Treelet):
    def __init__(self, rg):
        super().__init__(rg)
        self.name = 'music_handle_opinion'
        self.can_prompt = True

    def get_trigger_response(self, **kwargs):
        # Triggered by KEYWORD_MUSIC
        logger.primary_info(f'{self.name} - Triggered')
        state, utterance, response_types = self.get_state_utterance_response_types()
        if ResponseType.YES in response_types:
            priority = ResponsePriority.CAN_START
            response = handle_opinion_template.HandleLikeMusicResponseTemplate().sample()
            next_treelet_str, question = self.get_next_treelet()
            return ResponseGeneratorResult(
                text=response+question, needs_prompt=False, cur_entity=None,
                priority=priority,
                state=self.rg.state, conditional_state=ConditionalState(
                    prev_treelet_str=self.name,
                    next_treelet_str=next_treelet_str,
                ),
                answer_type=AnswerType.QUESTION_SELFHANDLING
            )

    def get_response(self, priority=ResponsePriority.STRONG_CONTINUE, **kwargs):
        logger.primary_info(f'{self.name} - Get response')
        state, utterance, response_types = self.get_state_utterance_response_types()
        needs_prompt = False
        if ResponseType.FREQ in response_types:
            if 'everyday' in utterance:
                response = 'So do I. A little music every day is an excellent habit.'
            else:
                response = 'I make a point of listening to music every day, myself.'
            next_treelet_str, question = self.get_next_treelet()
            response += ' ' + question
            answer_type = AnswerType.QUESTION_SELFHANDLING
        elif (ResponseType.NO in response_types or ResponseType.NEGATIVE in response_types) and not ResponseType.DONT_KNOW in response_types:
            response = 'Very well. Not everyone is susceptible to the charms of music, apparently.'
            response, needs_prompt, next_treelet_str = self.rg.try_talking_about_fav_song_else_exit(response)
            answer_type = AnswerType.NONE
        elif ResponseType.DONT_KNOW in response_types:
            response = 'I am not always certain what to make of music myself. Nevertheless, ' \
                       'music is a fascinating phenomenon. The vibration of air molecules gives rise to ' \
                       'activity in the nervous system, and ultimately to feeling. But enough of my philosophising. '
            next_treelet_str, question = self.get_next_treelet()
            response += ' ' + question
            answer_type = AnswerType.QUESTION_SELFHANDLING
        elif ResponseType.YES in response_types or ResponseType.POSITIVE in response_types or ResponseType.MUSIC_RESPONSE in response_types:
            response = handle_opinion_template.HandleLikeMusicResponseTemplate().sample()
            next_treelet_str, question = self.get_next_treelet()
            response += ' ' + question
            answer_type = AnswerType.QUESTION_SELFHANDLING
        else: # For now we only recognize yes/no/idk replies
            response = 'Very well.'
            needs_prompt = True
            next_treelet_str = 'exit'
            answer_type = AnswerType.NONE
            
        conditional_state = ConditionalState(prev_treelet_str=self.name,
                                             next_treelet_str=next_treelet_str)
        return ResponseGeneratorResult(text=response, priority=priority, needs_prompt=needs_prompt, state=state,
                                       cur_entity=None,
                                       conditional_state=conditional_state,
                                       answer_type=answer_type)

    def get_prompt(self, **kwargs):
        state, utterance, response_types = self.get_state_utterance_response_types()
        if state.have_prompted:
            return None
        if ResponseType.MUSIC_KEYWORD in response_types and \
           ResponseType.POSITIVE in response_types:
            prompt_type = PromptType.CONTEXTUAL
            prompt_text = handle_opinion_template.HandleLikeMusicPromptTemplate().sample()
            next_treelet_str, question = self.get_next_treelet()
            return PromptResult(text=prompt_text+question, prompt_type=prompt_type, state=state, cur_entity=None,
                            conditional_state=ConditionalState(
                                have_prompted=True,
                                prev_treelet_str=self.name,
                                next_treelet_str=next_treelet_str
                            ))

    def get_next_treelet(self):
        next_treelet_str, question = random.choice([
            [self.rg.get_instrument_treelet.name, ' The variety of musical instruments is remarkable. Which is your favourite?'],
            [self.rg.get_singer_treelet.name, ' Have you a favourite singer? Who is it?'],
            [self.rg.get_song_treelet.name, ' What song do you particularly enjoy listening to?'],
        ])
        return next_treelet_str, question
