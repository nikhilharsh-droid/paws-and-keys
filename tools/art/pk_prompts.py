import json
def critter_prompt(x):
    a = x['a']; extra = []
    if x['stage'] >= 1: extra.append('a small gem on its forehead if the reference shows one')
    if a.get('crown'): extra.append('its little crown')
    feats = ', '.join(extra)
    return ("Repaint this exact cute creature as a polished illustration for a children's game. Keep it the SAME creature: same body shape and proportions, "
            "same ears, tail, wings, horns and markings, same colours (main colour %s, belly %s%s), same friendly face and eyes, same front-facing pose%s. "
            "Make it richer: soft painted shading, a little gentle texture, bright catchlights in the eyes, and a thick dark navy (#22305A) outline around the whole creature. "
            "Plain flat pure white background with nothing else: no ground, no shadow, no sparkles around it, no text, no border. Centre the creature and let it fill most of the square. "
            "This is an original character: it must not look like any creature from an existing game, show or film." %
            (a.get('c'), a.get('b', 'lighter'), (', pattern colour ' + a['pc']) if a.get('pc') else '', (', with ' + feats) if feats else ''))
NIGHT = {'glimmer-caves', 'castle-night', 'starry-night', 'outer-space', 'chalkboard', 'city-lights', 'great-hall', 'keyboard-city', 'northern-lights', 'shooting-stars', 'quiz-show'}
def backdrop_prompt(name):
    return ("Repaint this picture as a polished, original storybook illustration for a children's typing game, wide 16:9. Keep the same place and layout: the same "
            "horizon, main shapes and landmarks, the same time of day, colours and mood%s. Soft painterly light and rich but calm detail; keep the lower middle simple, "
            "without adding bare patches or clearings. No people, animals or characters, no text, letters, logos or signs, and nothing recognisable from existing "
            "films, books or games: a generic, original place." % (' (it is a dark night scene)' if name in NIGHT else ''))
