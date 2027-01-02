# Egg hatchery (Jan 2): ten egg-only critters, all three forms, built with the critter builder from the game's own
# attributes (eggs.json). Run: CLAYOUT=dir SAMPLES=40 python3 eggs.py [key ...]
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import critters as C
HERE=os.path.dirname(os.path.abspath(__file__))
KINDS=json.load(open(os.path.join(HERE,'eggs_kinds.json')))
NEW=json.load(open(os.path.join(HERE,'eggs.json')))
C.KIND.update(KINDS); C.DATA.update(NEW)
if __name__=='__main__':
    import traceback
    for k in sys.argv[1:] or list(NEW):
        try: C.job(k)
        except Exception: print('FAIL',k); traceback.print_exc()
