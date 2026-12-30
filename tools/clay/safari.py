# Safari Zone (Dec 30): eight water and sky critters, all three forms, built with the critter builder from the game's own
# attributes (safari.json, a dump of the entries in safari.js). Run: CLAYOUT=dir SAMPLES=40 python3 safari.py [key ...]
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import critters as C
KINDS=dict(splashpup='pup',reedwader='bird',gustling='puff',skimfin='fish',mistotter='otter',skyswift='bird',glideray='fish',tempestwing='dragon')
NEW=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'safari.json')))
C.KIND.update(KINDS); C.DATA.update(NEW)
if __name__=='__main__':
    import traceback
    for k in sys.argv[1:] or list(NEW):
        try: C.job(k)
        except Exception: print('FAIL',k); traceback.print_exc()
