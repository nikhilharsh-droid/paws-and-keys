# Ember Caves (Dec 26): eight fire and rock critters, all three forms, built with the critter builder from the game's own
# attributes (ember.json, a dump of the new entries in src/critters.js). Run: CLAYOUT=dir SAMPLES=40 python3 ember.py [key ...]
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import critters as C
KINDS=dict(sootling='puff',cindermole='mole',magmapup='pup',flintbat='bat',basaltoise='turtle',scorchbug='beetle',magmander='lizard',emberwyrm='dragon')
NEW=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ember.json')))
for f in range(3): NEW['basaltoise-%d'%f]['shell']=('#3E3940','#FF7A2E','#4A444C','#FFB347')   # lava rock tiles, not the keycap colours
C.KIND.update(KINDS); C.DATA.update(NEW)
if __name__=='__main__':
    import traceback
    for k in sys.argv[1:] or list(NEW):
        try: C.job(k)
        except Exception: print('FAIL',k); traceback.print_exc()
