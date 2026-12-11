from chirpy.core.response_generator.response_template import ResponseTemplateFormatter

chirpy_likes_music_comment = [
    "Music makes me feel very much alive. A truly remarkable piece can stir feelings I would ordinarily prefer to keep to myself.",
    'Music is among humanity\'s more remarkable achievements. I find it quite astonishing, and should be sorry to be deprived of it.',
    "I should consider life rather incomplete without music.",
]

class HandleLikeMusicResponseTemplate(ResponseTemplateFormatter):
    slots = {
        "user_likes_music_comment": [
            "How gratifying to encounter someone who appreciates music.",
            'You appear to have a considerable affection for music.',
        ],
        "chirpy_likes_music_comment": chirpy_likes_music_comment
    }

    templates = [
        "{user_likes_music_comment} {chirpy_likes_music_comment}"
    ]

class HandleLikeMusicPromptTemplate(ResponseTemplateFormatter):
    slots = {
        "user_likes_music_comment": [
            'Incidentally, you sound particularly fond of music.',
            'I gather you take a great interest in music.',
        ],
        "chirpy_likes_music_comment": chirpy_likes_music_comment
    }

    templates = [
        "{user_likes_music_comment} {chirpy_likes_music_comment}"
    ]