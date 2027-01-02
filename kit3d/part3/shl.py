import json
tl=json.load(open('tl.json'));D=tl['D'];B=tl['B'];w={}
for x in tl['w']:w.setdefault((x[3],x[2]),x[0])
C=[('zp1',0),('w2',3.76),('w4',4.70),('w1',6.25),('zp4',7.90),('zp5',9.50),('zp6',10.92),('zp7',11.84),('zp8',12.74),('zp9',13.88),('zp10',16.12),('zp11',19.20),('zp12',21.88),('zp13',25.90),('zp14',29.30),('zp15',31.74),('zp16',34.32),('zp17',35.70),('zg5',37.14),('zg1',38.93),('zg6',40.64),('zg7',41.36),('zg8',44.64),('zp18',47.48),('zp19',50.66),('zp20',53.72),('zp21',55.33),('zp22',57.0),('zp23',58.08),('end',59.84)]
C=[(n,round(a*30)/30) for n,a in C]
SH=[(f'{i:02d}',round(a,4),round(C[i+1][1] if i+1<len(C) else D,4),n) for i,(n,a) in enumerate(C)]
GAP={'zp1':3,'w2':3.5,'w4':2.2,'w1':4,'zp4':4,'zp5':2.6,'zp6':3.2,'zp7':2.6,'zp8':3.4,'zp9':3.2,'zp10':4,'zp11':4,'zp12':6,'zp13':6,'zp14':4,'zp15':3,'zp16':5,'zp17':4.4,'zg5':6,'zg1':8,'zg6':2.8,'zg7':11,'zg8':8,'zp18':6,'zp19':4,'zp20':5,'zp21':4,'zp22':3,'zp23':4}
def keys(n,d):
    k=max(2,round(d*30/GAP[n]));t=[i/k for i in range(k+1)];return [round(x,4) for x in t]
MAN=('zp18','zp19','zp20','zp21','zp22','zp23')
if __name__=='__main__':
    K={};J=[];JM=[]
    for c,a,b,n in SH:
        if n=='end':continue
        ks=keys(n,b-a);K[n]=(ks,0);(JM if n in MAN else J).extend(f'{n} k/{n}_{t:.4f} 1080 1920 {t} 1 0' for t in ks);print(n,a,round(b-a,2),len(ks),end=' | ')
    json.dump(K,open('K.json','w'));open('jobs.txt','w').write('\n'.join(J)+'\n');open('jobsm.txt','w').write('\n'.join(JM)+'\n');print('\n',len(J),len(JM),D)
