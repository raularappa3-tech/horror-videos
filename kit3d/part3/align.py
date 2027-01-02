import subprocess,json,re
from pocketsphinx import Decoder
S={'n':[l.strip().split('|') for l in open('script.txt') if l.split('|')[1]=='N'],'mon':[l.strip().split('|') for l in open('script.txt') if l.split('|')[1]!='N']}
PR={'youtube':'Y UW T UW B','instagram':'IH N S T AH G R AE M','slipper':'S L IH P ER'}
def sp(x):
    x=x.lower();x=re.sub(r"[^a-z0-9' -]",'',x);o=[]
    for p in x.replace('-',' ').split():
        o+={'682':['six','eighty','two'],'scp':['s','c','p'],'343':['three','forty','three'],'1700':['seventeen','hundred'],'300':['three','hundred'],'700':['seven','hundred']}.get(p,[p])
    return o
def al(f):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'a/{f}.mp3','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    d=Decoder(samprate=16000,lm=None,loglevel='ERROR',beam=1e-80,pbeam=1e-80,wbeam=1e-60)
    for k,v in PR.items():
        if d.lookup_word(k) is None:d.add_word(k,v,True)
    W=[];K=[]
    for k,_,t in S[f]:
        for x in t.split():
            for y in sp(x):W.append(y);K.append((k,x))
    ms=[x for x in set(W) if d.lookup_word(x) is None];print('missing',ms)
    d.set_align_text(' '.join(W));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt()
    r=[[round(s.start_frame/100,2),round((s.end_frame+1)/100,2),s.word] for s in d.seg() if not s.word.startswith(('<','[')) and s.word!='(NULL)'];print(f,len(raw)/32000,len(W),len(r))
    o=[]
    for (a,b,_),(k,x),y in zip(r,K,W):o.append([a,b,y,k])
    json.dump(o,open(f'w_{f}.json','w'));cur=None
    for a,b,y,k in o:
        if k!=cur:print(f'\n{k}:',end=' ');cur=k
        print(f'{y}@{a:.2f}-{b:.2f}',end=' ')
    print()
al('mon')
