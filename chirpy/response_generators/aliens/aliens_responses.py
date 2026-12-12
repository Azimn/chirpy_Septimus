PROMPT = "I have been contemplating a rather extraordinary scientific question of late. " \
         "Would you like to hear about it?"

MONOLOGUES = {
    1: """
    My investigations into the nature of life have led me to consider an extraordinary possibility. The Earth is positively teeming with organisms, yet we know astonishingly little of how life begins. Have you ever wondered whether life might have arisen upon other planets, or even in distant galaxies?
    """,
    2: """
    Consider the astonishing multitude of planets scattered throughout the Milky Way. Some must surely possess circumstances favourable to life. If living beings inhabit those worlds, why have we received no evidence of their existence? Can it really be that we are alone in this vast universe?
    """,
    3: """
    Some maintain that, were intelligent life plentiful, our instruments ought by now to have detected evidence of it. Perhaps the explanation lies in what is called the Great Filter: some formidable obstacle to the survival and advancement of civilisations. A species might exhaust its resources or meet with a catastrophe before it ever reaches the stars. A most intriguing possibility, is it not?
    """,
    4: """
    Consider the curious object astronomers detected in 2017, known as 'Oumuamua. Its unusual motion provoked a great deal of speculation. Some even proposed that it might be an artificial object sent by an extraterrestrial civilisation. I would demand rather better evidence before endorsing that hypothesis, but I admit the possibility is fascinating. Rather mysterious, don't you think?
    """,
    5: """
    Imagine that mankind should one day acquire the means to journey amongst the stars. What extraordinary forms of life might await us! Indeed, our own species is still sufficiently mysterious to occupy a lifetime of investigation. Our conversation has been rather instructive in that respect. But I have indulged my scientific curiosity at considerable length. What would you care to discuss next?
    """
}

for k, v in MONOLOGUES.items():
    MONOLOGUES[k] = ' '.join(v.split())

ELABORATE_TOPIC = {
    'GREAT_FILTER': {
        """
        The Great Filter is a theory that states that the universe is filled with life, 
        but that the vast majority of intelligent life goes extinct before reaching a level of technological maturity 
        that could create a lasting legacy. This barrier could be anything from a disaster, to a disease, to an alien 
        invasion. Whatever the Great Filter is, it’s the thing that prevents intelligent life from existing across 
        the universe.

        Because of this, the theory suggests that intelligent life is either extremely rare, 
        or that the Great Filter is very close to us in time and space, perhaps even right in front of us.
        """
    }
}

QUESTION_RESPONSE = "An intriguing question. I confess I am not certain of the answer, but one must continue asking questions, " \
                    "even those for which we may never obtain satisfactory answers. As a man of science, " \
                    "I rather admire the sentiment that one must never cease questioning. " \
                    "Curiosity is sufficient justification in itself. "


ACKNOWLEDGMENTS = [
    "A most interesting observation.",
    "That seems quite reasonable to me.",
    "I had not considered the matter in that light.",
    "An intriguing thought, indeed.",
    "A rather curious way of putting the matter."
]

if __name__ == '__main__':
    for i, v in MONOLOGUES.items():
        print(v)
        print()