import json,re
from shl import SH
Rd='{\\c&H3A3AFF&}';Y='{\\c&H33D2FF&}';Wh='{\\c&HFFFFFF&}'
tl=json.load(open('tl.json'));w=tl['w'];D=tl['D']
S="""2|*1,700*
2|OF *YOU*
2|ON _YOUTUBE_
5|SENT THE SAME NAME
2|*SHY GUY*
3|SEE HIS _FACE_
4|AND HE WON'T STOP
3|UNTIL YOU'RE *DEAD*
3|*682*
4|LOOKS _RIGHT AT HIM_
1|*"HELLO."*
2|*SHY GUY*
4|RIPS HIM IN *HALF*
3|HE _GROWS BACK_
4|HE RIPS HIM *AGAIN*
4|HE _GROWS BACK_ AGAIN
3|ONE CAN'T *STOP*
3|ONE CAN'T _DIE_
4|SO *682*
4|GROWS A _NEW FACE_
3|*SHY GUY'S* FACE
3|AND FOR THE
3|FIRST TIME EVER
4|*SHY GUY* _LOOKS AWAY_
5|THEN MORE THAN *300*
4|OF YOU GOT _CRUEL_
3|SEND HIS *MOM*
3|WITH A _SLIPPER_
4|WE COULDN'T FIND HER
5|BUT WE FOUND HER _SLIPPER_
5|IT'S *BIGGER* THAN A CAR
5|*682* SEES IT
5|AND BACKS INTO _THE CORNER_
6|THEN WE HEAR *THE OTHER ONE*
4|COMING DOWN _THE HALL_
3|*"DID YOU EAT?"*
5|SHE'S LOOKING AT *THE GUARDS*
1|_INSTAGRAM_
4|YOU WANTED HIM *BURNED*
5|SO WE TOOK HIM TO
3|THE _GATE GUARDIAN_
2|ONE _SWING_
2|NO BONES
2|NO ASH
5|*682* IS *DEAD*
6|THEN THE FIRE ON HIS _SWORD_
3|*OPENS ITS EYES*
5|SO *700* OF YOU
4|HAD ONE ANSWER LEFT
2|SEND _GOD_
8|WE HAVE A MAN WHO _SAYS HE IS_
6|_SCP-343_
5|HE SAYS HE MADE _EVERYTHING_
5|HE LOOKS *682*
3|IN THE _EYES_
4|AND HE *WALKS BACK*
5|*"I DIDN'T MAKE THAT ONE."*
3|THEN *WHO DID?*
2|TELL US
4|#""".split('\n')
CUTS=[x[1] for x in SH];i=0;L=[]
for q in S:
    n,t=q.split('|');n=int(n);a=w[i][0];b=w[i+n-1][1];i+=n;nx=w[i][0] if i<len(w) else D;e=min(nx-.02,b+.30);e=next((x for x in CUTS if b-.02<x<e),e);L.append((a,e,t,w[i-n][2],w[i-1][2]))
assert i==len(w),(i,len(w))
ts=lambda t:f'0:{int(max(0,t)//60):02d}:{max(0,t)%60:05.2f}'
o=open('caps_head.ass').read()+'[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'
def esc(t):t=re.sub(r'\*([^*]+)\*',lambda m:Rd+m[1]+Wh,t);return re.sub(r'_([^_]+)_',lambda m:Y+m[1]+Wh,t)
def ev(a,b,tag,t,l=0):
    global o;o+=f'Dialogue: {l},{ts(a)},{ts(b)},C,,0,0,0,,{{\\fnAnton\\b0\\an5{tag}}}{t}\n'
for a,b,t,_,_ in L:
    if t=='#':continue
    pl=re.sub(r'[*_]','',t);n=len(pl)
    if n>15:
        k=min((abs(m.start()-n/2),m.start()) for m in re.finditer(' ',pl))[1];c=0;z=''
        for ch in t:
            if ch in '*_':z+=ch;continue
            z+='\\N' if c==k else ch;c+=1
        t=re.sub(r'([*_])([^*_]*)\\N([^*_]*)\1',r'\1\2\1\\N\1\3\1',z);n=max(k,n-k)
    fs=134 if n<=11 else 120 if n<=14 else 106 if n<=17 else 94
    y_=1560 if a<3.8 or 37.1<=a<38.9 else 1520
    ev(a,b,f'\\pos(540,{y_})\\fs{fs}\\bord12\\shad4\\fscx84\\fscy84\\t(0,60,\\fscx104\\fscy104)\\t(60,110,\\fscx100\\fscy100)',esc(t))
open('caps.ass','w').write(o)
for a,b,t,x,y in L:print(f'{a:.2f}-{b:.2f} {x}..{y} | {t}')
