"""Summarize only a hash-verified ordered prefix. Use store.py --verify first."""
import argparse
from collections import Counter,defaultdict
from pathlib import Path
import json
import gzip
import hashlib
from fractions import Fraction as F
import campaign as k

BUNDLE='7fa52cc645d5e825c6c2b73d754fb8154ef1813daff409ca3ecbd95c653705f9'
PLAN='09bde9cfdddc95e66c07d8d847e88f0655fa0f63bfe710c74e370c12f86ed5be'

def read(p):return json.loads(p.read_bytes())

def rows(folder):
    with gzip.open(folder/'rows.gz','rt',encoding='ascii') as inp:
        meta=json.loads(next(inp))
        k.demand(meta['identity']==read(folder/'complete.json')['body']['identity'],'identity')
        if meta['version']==1:
            for line in inp:
                I,D,V,x=json.loads(line)
                den=int(D,16)*k.tr.fact(I)
                sign=(-1)**(len(I)+1)
                yield tuple(I),dict(X=sign*k.unpair(x),Z=[F(sign*int(v,16),den) for v in V])
        else:
            k.demand(meta['version']==2,'unknown table format')
            for line in inp:
                I,bound,Q=json.loads(line)
                yield tuple(I),dict(bound=dict(bound),Z={i:([int(x,16) for x in P],int(h,16),dict(D))
                                                        for i,h,D,P in Q})

def analyze(root,smoke):
    meta=read(root/'manifests/run.json')
    rep=read(root/'output/result.json')
    plan=read(k.BASE/'plan.json')
    k.demand(k.key(plan)==PLAN==meta['source']['plan.json'] and k.key(meta['source'])==BUNDLE,'wrong revision')
    k.demand(meta['smoke']==smoke and rep['smoke']==smoke,'pilot not production')
    k.demand(rep['accepted']==len(rep['receipts']) and rep['id']==plan['id'],'receipt count')
    total=Counter()
    kinds=Counter()
    signs=defaultdict(Counter)
    signatures=Counter()
    first={}
    witnesses=[]
    depth={}
    prefix=k.key(meta)
    for j,(summary,desc) in enumerate(zip(rep['receipts'],plan['controls']+plan['blocks'])):
        d=read(root/'checkpoints'/f'{j:04d}.json')
        sha=d.pop('sha256')
        k.demand(sha==k.key(d)==summary['sha256'] and prefix==d['parent'] and d['index']==j,'lineage')
        prefix=sha
        cfg=desc['config']
        label=desc['key']
        k.demand(d['stage']['key']==label and d['stage']['config_sha256']==k.key(cfg),'job mismatch')
        a=root/'science'/f'{j:04d}'
        for name in ('complete.json','result.json'):
            k.demand(k.hashfile(a/name,lambda:None)==d['files'][name],'wrong file')
        data=read(a/'result.json')
        k.demand(data['config']==cfg and k.read_sealed(a/'complete.json',data['identity'])==d['result'],'cache')
        typ=cfg['type']
        kinds[typ]+=1
        if typ=='control':
            k.demand(d['result']['passed'],'failed control')
            continue
        total['channels']+=d['result']['projections']
        total['nodes']+=d['result']['nodes']
        depth[typ]=max(depth.get(typ,0),d['result']['max_order'])
        if typ=='spectrum':
            total['heldout']+=data['stats']['held_out']
            total['rational']+=data['stats']['channels']
            group='pencil_'+cfg['graph']['type']
            signs[group].update(data['stats'])
            for h,row in data['first'].items():
                if ('failure' in h or 'c0_-' in h or h=='common_candidate'):
                    first.setdefault(group+'_'+h,[j,label,row])
        else:
            group=typ+'_'+cfg['law']+'_'+cfg.get('c','')
            signs[group].update(data['kind'])
            for h,row in data['first'].items():
                if ('edge-' in h or 'interior-' in h):first.setdefault(group+'_'+h,[j,label,row])
            for sig in data.get('signatures',[]):
                for i,(v,bits) in sig['signs'].items():
                    test='unknown' if '?' in v else 'agree' if v==sig['by_length'] else 'differ'
                    signatures[group+'_'+i+'_'+test]+=1
                    if test=='differ':first.setdefault(group+'_pivot_'+i,[j,label,sig['mass'],v,sig['by_length']])
            for g in data.get('search',[]):
                total['gram_searches']+=1
                if g['proved']:witnesses.append([j,g['layers'],g['c'],g['degree'],g['step']])
    return dict(status=rep['status'],pilot=smoke,count=rep['accepted'],kinds=dict(kinds),depth=depth,
                totals=dict(total),summary={n:dict(q) for n,q in signs.items()},first=first,
                pivot_trials=dict(signatures),witnesses=witnesses)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('directory',type=Path)
    p.add_argument('--smoke',action='store_true')
    args=p.parse_args()
    print(json.dumps(analyze(args.directory,args.smoke),sort_keys=True,indent=2))
