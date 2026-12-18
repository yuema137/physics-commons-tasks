import numpy as np, sys, hashlib
D={k:dict(np.load(f'data/derived/{k}.npz')) for k in ['ER','NR500','RN']}
names=['pT0','pA','pH','pHT','pL','pL90','pRMSW','pHTL']
for k,d in D.items():
    p1,p2=d['ppeakS1'],d['ppeakS2']
    print('==',k,len(p1))
    for j,n in enumerate(names):
        print(f' S1 {n:6s}',np.percentile(p1[:,j],[1,10,50,90,99]).round(3), f' S2 {n:6s}',np.percentile(p2[:,j],[1,10,50,90,99]).round(3))
    dt=p2[:,0]-p1[:,0]; print(' dt',np.percentile(dt,[0,1,50,99,100]).round(1))
    l1=np.diff(d['s1_off']); l2=np.diff(d['s2_off']); print(' len s1',np.percentile(l1,[0,50,100]),' len s2',np.percentile(l2,[0,50,100]))
    print(' nzero hb',np.mean((d['hits_bot']==0).sum(1)),' nzero ht',np.mean((d['hits_top']==0).sum(1)))
    print(' s1 raw-hits diff', np.mean(np.abs(d['s1_raw']-d['s1_hits'])), ' raw min',d['s1_raw'].min())
    # wave sum vs pA
    s1sum=np.add.reduceat(d['s1_hits'],d['s1_off'][:-1]); print(' s1_hits sum / pA', np.percentile(s1sum/p1[:,1],[1,50,99]).round(4))
    h=[hashlib.md5(d['hits_bot'][i].tobytes()+d['hits_top'][i].tobytes()).hexdigest() for i in range(len(p1))]
    print(' duplicate events within', len(h)-len(set(h)))
    D[k]['h']=set(h)
print('cross dup ER-NR', len(D['ER']['h']&D['NR500']['h']), 'ER-RN',len(D['ER']['h']&D['RN']['h']))
