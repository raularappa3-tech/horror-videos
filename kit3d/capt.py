R='{\\c&H3030FF&}';Y='{\\c&H33D2FF&}';W_='{\\c&HFFFFFF&}'
# phrase start, phrase end, chunks ( | splits the screen text, *red*, _yellow_ )
PH=[(0.0,1.90,'_SCP-682_'),(1.97,3.20,'*HATES*|EVERYTHING|*ALIVE*'),(3.45,4.10,'AND TONIGHT'),(4.35,5.72,'THEY LOCKED|A _BABY_ IN|WITH IT'),(6.08,7.10,'*ON PURPOSE*'),
(7.22,9.30,'THEY TRIED|TO *KILL IT*|_100 TIMES_'),(9.54,10.05,'*BURN IT*'),(10.14,11.60,'ITS SKIN TURNS|TO _STONE_'),(11.77,12.36,'*SHOOT IT*'),(12.46,13.40,'IT GROWS|_ARMOR_'),(13.58,15.50,'EVERY ATTACK|MAKES IT|*STRONGER*'),
(15.72,17.45,'SO ONE DOCTOR|HAS AN _IDEA_'),(17.66,20.0,'SEND IN SOMETHING|THAT _CAN\'T HURT IT_|AT ALL'),(20.26,21.0,'AN _ORPHAN_'),(21.26,22.15,'_8 MONTHS_ OLD'),(22.38,23.68,'THEY PUSH|THE CRIB INSIDE'),(23.75,24.75,'AND *LOCK*|*THE DOOR*'),
(24.92,26.0,'IT LEANS|OVER HER'),(26.2,27.4,'IT SAYS|ONE WORD'),(27.62,28.85,'*"DISGUSTING."*'),(29.0,30.35,'IT RAISES|ITS *CLAW*'),(30.55,32.20,'SUBSCRIBE IF YOU|WANT HER TO _LIVE_'),(32.40,33.42,'THE BABY|_LAUGHS_'),(33.49,34.6,'AND _GRABS_|_THE CLAW_'),
(34.80,35.65,'IT *STOPS*'),(35.82,37.0,'NOTHING HERE|TO _FIGHT_'),(37.18,38.62,'SO THE ARMOR|_FALLS OFF_'),(38.80,40.1,'THE CLAWS|_PULL BACK_'),(40.28,41.68,'THE SKIN|GOES _SOFT_'),(41.85,42.98,'AND IT|_PICKS HER UP_'),
(43.10,44.60,'THAT WAS THE PLAN|*ALL ALONG*'),(44.77,45.48,'"IT\'S _SOFT_."'),(45.52,46.10,'"*SHOOT IT*."'),(46.13,46.80,'"*NOW*."'),(46.94,48.05,'*20 GUNS*'),(48.23,50.50,'IT TURNS|ITS BACK|AND _CURLS_|_AROUND HER_'),(50.66,52.38,'NOT ONE BULLET|_TOUCHES HER_'),
(52.55,53.95,'THE BABY|STARTS *CRYING*'),(54.1,56.62,'AND 682 _ADAPTS_|ONE LAST TIME'),(56.82,57.90,'NOT TO|*SURVIVE*'),(58.07,59.02,'TO _PROTECT_|_HER_'),(59.18,60.90,'NOBODY IN THAT ROOM|*WALKS OUT*'),
(61.1,62.55,'NOW SHE LIVES|IN _ITS CELL_'),(62.72,65.32,'AND EVERY TIME|SHE *CRIES*|IT GETS|*STRONGER*'),(65.49,67.58,'SO THE FOUNDATION HAS|_ONE NEW RULE_'),(69.62,70.65,"IT'S *3 AM*"),(70.81,72.30,'AND SHE JUST|STARTED *CRYING*')]
import re
L=[]
for a,b,s in PH:
    c=s.split('|');n=[max(3,len(re.sub(r'[*_"]','',x)))+2 for x in c];T=a
    for x,k in zip(c,n):
        d=(b-a)*k/sum(n);pl=re.sub(r'[*_]','',x);y=1500
        t=re.sub(r'\*([^*]+)\*',lambda m:R+m[1]+W_,x);t=re.sub(r'_([^_]+)_',lambda m:Y+m[1]+W_,t)
        ln=len(pl);fs=124 if ln<=13 else 108 if ln<=16 else 94 if ln<=19 else 84
        L.append((T,T+d-.02,'{\\an5\\pos(540,%d)\\fs%d\\bord11\\shad4\\fscx88\\fscy88\\t(0,70,\\fscx100\\fscy100)}'%(y,fs)+t));T+=d
L.append((0.0,3.24,'{\\an5\\pos(540,215)\\fs72\\bord9\\shad3}WHAT IF YOU LEFT A BABY'));L.append((0.0,3.24,'{\\an5\\pos(540,300)\\fs84\\bord10\\shad3}ALONE WITH '+Y+'SCP-682?'))
ts=lambda t:f'0:{int(t//60):02d}:{t%60:05.2f}'
o=open('caps_head.ass').read()+'[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'
for a,b,s in L: o+=f'Dialogue: 0,{ts(a)},{ts(b)},C,,0,0,0,,{s}\n'
open('caps.ass','w').write(o)
