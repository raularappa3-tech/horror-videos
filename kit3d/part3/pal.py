# colours for part 3
import gd,pv
F=gd.FURY;C=gd.C
CUT=dict(F,ex=1.25,k=C(1.06,1.0,.92),r=C(2.1,.30,.12),f=C(.20,.28,.46),fd=0)
for k in('zp1',):gd.P[k]=CUT
gd.P['zp12']=dict(CUT,r=C(1.6,.9,.5),ex=1.2)
gd.P['zp18']=dict(CUT,k=C(1.10,1.0,.84),r=C(1.5,1.2,.75),ex=1.2)
for k in('zp21','zp22','zp23'):gd.P[k]=dict(CUT,k=C(1.25,.72,.40),r=C(2.4,.90,.20),f=C(.20,.18,.26),ex=1.25)
gd.P['zp21']=dict(gd.P['zp21'],ex=1.1)
for k in('zp4','zp5','zp6','zp7','zp8','zp9'):gd.P[k]=F
for k in('zp10','zp11'):gd.P[k]=dict(F,k=C(.98,1.0,1.0),ex=1.3)
for k in('zp13','zp14'):gd.P[k]=dict(gd.CALM,ex=1.3,r=C(1.0,.75,.55))
gd.P['zp15']=dict(gd.CALM,ex=1.25,k=C(.95,.95,.90),fd=.35)
gd.P['zp16']=dict(pv.DK,ex=.80)
gd.P['zp17']=dict(gd.CALM,ex=1.15)
for k in('zp19','zp20'):gd.P[k]=dict(gd.CALM,k=C(1.10,1.0,.86),ex=1.3,r=C(.9,.85,.7))
for k in('zg5','zg6','zg7','zg8'):gd.P[k]=pv.GT;gd.DOF[k]=0
gd.P['zg8']=dict(pv.GT,ex=.95)
for k,v in dict(zp4=.9,zp5=.35,zp6=.5,zp7=.35,zp8=.6,zp9=.4,zp10=.9,zp11=.3,zp13=.25,zp14=.2,zp15=0,zp16=.3,zp17=.4,zp19=.7,zp20=1.0).items():gd.DOF[k]=v
CUTS=('zp1','zp12','zp18','zp21','zp22','zp23','zf1')
gd.P['zf1']=dict(CUT,k=C(1,1,1),r=C(1.5,1.5,1.5),f=C(.16,.16,.16),ex=1.15);gd.DOF['zf1']=0
