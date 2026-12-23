# puts layers together the way the game does, for checking
from post import *
import re
HC=dict(black='#2B2730',brown='#6B4423',blonde='#F2C14E',ginger='#D4692B',chestnut='#93582D',silver='#C8CDD6',pink='#FF7EB3',purple='#9D6BF0',blue='#3FA2F7',mint='#3CCB9F',rainbow='rainbow')
SK=dict(s1='#FFE3CC',s2='#F8CBA6',s3='#EDB68A',s4='#D9A06F',s5='#C1834F',s6='#9E6438',s7='#7A4A2A',s8='#573420')
OC=dict(red='#FF5C6C',orange='#FF9F43',yellow='#FFD43B',green='#51CF66',blue='#4C8DFF',teal='#22B8CF',purple='#9775FA',pink='#F783AC',white='#F1F3F5',black='#3B4256')
COVER='g_hayhat g_pumpkinhelm g_goldhelm cap beanie snowbeanie wizard startip safari viking trainercap thinkcap beret sortinghat santa chef cowboy propeller pirate gradcap'.split()
CHEST='goldstar medal owlpal scarf scarfG scarfH scarfR scarfS'.split(); FACE='freckles paint cheekstars whiskers'.split()
BACKS=('bob','long','ponytail','pigtails','buns','puff','curly')
def avatar(hair='short',hc='black',skin='s3',eyes='dots',mouth='smile',outfit='tee',oc='blue',hat='none',extra='none',bg=(207,232,255)):
    c=None
    def add(im,clip=False):
        nonlocal c
        if c is None: c=Image.new('RGBA',im.size,bg+(255,))
        if clip: im=im.copy(); im.paste((0,0,0,0),(0,0,im.width,round(im.height*80/244)))
        c.alpha_composite(im)
    cv=hat in COVER; H=HC[hc]
    if hair in BACKS: add(make('hb_'+hair,H),cv and hair in('buns','puff','curly'))
    add(make('arms',SK[skin])); add(make('of_'+outfit,OC[oc]))
    if extra in CHEST: add(make('ex_'+extra))
    add(make('head',SK[skin]))
    if extra in FACE: add(make('ex_'+extra))
    add(make('br_base',H if hc!='rainbow' else '#6B4423')); add(make('eye_'+eyes)); add(make('mo_'+mouth))
    add(make('hs_'+hair),cv); add(make('hf_'+hair,H),cv)
    if extra not in('none',*CHEST,*FACE): add(make('ex_'+extra))
    if hat!='none': add(make('hts_'+hat)); add(make('hat_'+hat))
    return c
def grid(ims,cols,out):
    w,h=ims[0].size; W=Image.new('RGB',(w*cols,h*-(-len(ims)//cols)),(207,232,255))
    for i,m in enumerate(ims): W.paste(m.convert('RGB'),(i%cols*w,i//cols*h))
    W.save(out); print(W.size)
