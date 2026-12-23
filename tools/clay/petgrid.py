from comp import *
PC=dict(kitten='#F5A65B',puppy='#C68B59',bunny='#EDE7F2',hamster='#F4C27A',turtle='#7BC47F',fox='#F07C2B',panda='#FFFFFF',owl='#A27B5C',dragon='#58C9A7',unicorn='#FFFFFF',penguin='#4A5578',lamb='#FFFFFF',monkey='#9C6B47',koala='#A9B3C4',axolotl='#FFB3D1',phoenix='#FF7043',hedgehog='#C9A27E',seal='#C5CDD8',redpanda='#D9653B',toad='#8DBF5A')
def pet(k,acc=None,col=None,form=()):
    c=None
    for n,t in [('fm_'+f,None) for f in form if f[0] in 'wh' and f!='heart']+[('pet_'+k,col or PC[k])]+([('pa_'+acc,None)] if acc else [])+[('fm_'+f,None) for f in form if f in('heart','fstar')]:
        i=make(n,t); c=c or Image.new('RGBA',i.size,(207,232,255,255)); c.alpha_composite(i)
    return c
