"""Exact discovery kernel. Remote execution is exclusively through the guarded wrapper.

The on-disk prefix contains no executable values. Units are immutable with
respect to both the mathematical inputs and the three source file hashes.
"""
from fractions import Fraction as F
from pathlib import Path
from time import monotonic
import gzip
import hashlib
import json
import os
import zlib
import transform as tr
import observables as o
from transform import demand

BASE=Path(__file__).resolve().parent
JOURNAL_SECONDS=32.
REFERENCE='6eda6d19959e3b7493c1056dc91456ca72a4c0dd470a37ee5b045327a697b349'

def canonical(obj):
    return (json.dumps(obj,separators=(',',':'),sort_keys=True,allow_nan=False)+'\n').encode('ascii')

def key(obj):
    return hashlib.sha256(canonical(obj)).hexdigest()

def hashfile(path,beat):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):
            h.update(block)
            beat()
    return h.hexdigest()

def atomic(path,obj):
    temp=path.with_suffix(path.suffix+'.writing')
    with temp.open('wb') as f:
        f.write(canonical(obj))
        f.flush()
        os.fsync(f.fileno())
    os.replace(temp,path)

def save_sealed(path,obj):
    atomic(path,dict(body=obj,sha256=key(obj)))

def read_sealed(path,identity):
    item=json.loads(path.read_bytes())
    body=item['body']
    demand(key(body)==item['sha256'] and body['identity']==identity,'unbound or corrupt checkpoint')
    return body

def pair(x):
    return [hex(x.numerator),hex(x.denominator)]

def unpair(v):
    return F(int(v[0],16),int(v[1],16))

def material(c):
    return [[j,h,pair(v)] for (j,h),v in sorted(c.items())]

def frame(I,node,x):
    D,A,V=node
    return canonical([I,hex(D),[[hex(v) for v in row] for row in A],
                      [hex(v) for v in V],pair(x)])

class Journal:
    """Append compressed frames. Commit cursor only after the data is durable."""
    def __init__(self,root,identity,beat,prefix=''):
        self.path=root/(prefix+'nodes.part')
        self.state=root/(prefix+'cursor.pending')
        self.identity=identity
        self.beat=beat
        self.h=hashlib.sha256()
        self.offset=self.count=0

    def restore(self,nodes,S,X,c):
        if not self.state.exists():return
        d=read_sealed(self.state,self.identity)
        demand(0<d['count']<=len(nodes),'prefix length')
        with self.path.open('rb') as f:
            for j in range(d['count']):
                if not j%32:self.beat()
                sz=f.read(8)
                n=int.from_bytes(sz,'little')
                demand(len(sz)==8 and 0<n<128*1024**2 and f.tell()+n<=d['bytes'],'frame boundary')
                data=f.read(n)
                demand(len(data)==n,'truncated node')
                self.h.update(sz)
                self.h.update(data)
                I,D,A,V,x=json.loads(zlib.decompress(data))
                I=tuple(I)
                demand(I==nodes[j],'cursor node order')
                S[I]=(int(D,16),[[int(u,16) for u in row] for row in A],[int(u,16) for u in V])
                X[I]=unpair(x)
            self.offset=f.tell()
        demand(self.offset==d['bytes'] and self.h.hexdigest()==d['prefix'],'prefix corruption')
        self.count=d['count']
        c.update({(j,h):unpair(x) for j,h,x in d['material']})

    def flush(self,nodes,S,X,c):
        if self.count==len(S):return
        with self.path.open('r+b' if self.path.exists() else 'w+b') as f:
            # Bytes beyond the verified cursor are from an interrupted flush.
            f.seek(self.offset)
            f.truncate()
            for j in range(self.count,len(S)):
                if not j%16:self.beat()
                I=nodes[j]
                data=zlib.compress(frame(I,S[I],X[I]),1)
                sz=len(data).to_bytes(8,'little')
                f.write(sz)
                f.write(data)
                self.h.update(sz)
                self.h.update(data)
            f.flush()
            os.fsync(f.fileno())
            self.offset=f.tell()
        self.count=len(S)
        save_sealed(self.state,dict(identity=self.identity,count=self.count,bytes=self.offset,
                                    prefix=self.h.hexdigest(),material=material(c)))

    def retire(self):
        # Only our ephemeral power-series cache, after the compact exact rows are sealed.
        if self.state.exists():atomic(self.state,dict(complete=self.identity))
        if self.path.exists():atomic(self.path,dict(complete=self.identity))

def graph(cfg,beat):
    if cfg['type'] in ('catalog','gram'):
        return tr.mixed(cfg['mass'],cfg.get('lo',3)),None
    return o.shapes(cfg)

def evaluate(cfg,nodes,journal,beat):
    S,X,c={},{},{}
    journal.restore(nodes,S,X,c)
    t=monotonic()
    for j in range(len(S),len(nodes)):
        I=nodes[j]
        S[I],X[I]=o.law_node(I,S,X,c,cfg,beat)
        if monotonic()-t>=JOURNAL_SECONDS:
            journal.flush(nodes,S,X,c)
            t=monotonic()
    if journal.count or cfg['type']=='gram':
        journal.flush(nodes,S,X,c)
    return S,X,c

def write_rows(path,S,X,c,keep,identity,beat):
    """One compressed JSON header and one line per exact canonical multidegree.

    With n=len(I), raw V=Vint/(D*multifactorial(I)), U=x for the seed
    and induced sectoral coordinates. Multiply both by (-1)^(n+1) for Z,X.
    The c[j,h] expansion in the X convention acquires the factor (-1)^h.
    """
    temp=path.with_suffix('.writing')
    with temp.open('wb') as f:
        with gzip.GzipFile(filename='',fileobj=f,mode='wb',mtime=0,compresslevel=3) as g:
            g.write(canonical(dict(identity=identity,material=material(c),version=1)))
            for l,(I,(D,A,V)) in enumerate(S.items()):
                if not l%64:beat()
                if keep is not None and I not in keep:continue
                g.write(canonical([I,hex(D),[hex(y) for y in V],pair(X[I])]))
        f.flush()
        os.fsync(f.fileno())
    os.replace(temp,path)

def controls(name,beat):
    if name=='harmonic':
        # Reconstruct both changes of basis on each monomial, incl. odd t.
        rows=0
        for m in (0,1,2,3,7,17,38):
            for e in (0,1):
                beat()
                (a,P),(b,Q)=tr.matrices(m,e,13)
                for j in range(14):
                    x=[int(r==j) for r in range(14)]
                    y=tr.matvec(P,x)
                    demand(tr.matvec(Q,y)==[a*b*v for v in x],'basis inverse')
                    if not e:
                        r=F(1)
                        for k in range(j):
                            r*=F(2*(m+k+1),2*(m+k)+3)
                        demand(y[0]*r.denominator==r.numerator*a,'sphere beta integral')
                    rows+=1
                if m>=3:
                    v=F(4*(m+1),(2*m+3)**2*(2*m+5))
                    for c in [F(-1,4),F(0),F(1,9),F(1,2)]:
                        demand(-(2*m+3)*v*o.slope(m)*(c-o.resonance(m))==
                               F(2*m+3,2*m+1)*(1-2*c)-1,'material normalization')
        return dict(rows=rows)
    if name=='reference':
        cases=[(-5,4,-1,0,2,-2),(-4,4,-1,1,0,0),(-3,-3,-3,3,3,3),(-6,4,3,-2,-1),
               (-3,5,3,-7),(-4,-3,0,1,1,2,3),(-7,-3,5,5),(-8,-8,5,6,7)]
        words=[tr.canon(tuple(sorted(I))) for I in cases]
        S=tr.solve(tr.closure(words),beat)
        tables=[[str(v) for v in tr.rational(I,S[I])] for I in words]
        demand(key(tables)==REFERENCE,'independent direct recursion')
        # The independently derived axial cubic is (5064-184*x)/(165*(x+9)).
        I=(-3,0,3)
        grid=[0,1,-8,-10,None]
        row=[]
        for x in grid:
            R,X,c={},{},{}
            for J in tr.closure([I]):
                R[J],X[J]=o.law_node(J,R,X,c,o.sample_config(x),beat)
            row.append(tr.rational(I,R[I])[3])
        demand(o.recover_function({3:1},row,grid)==([5064,-184],165,{3:1}),'cubic pencil')
        return dict(words=len(words),sha256=REFERENCE,axial_cubic=True)
    if name=='ellipsoid':
        # All five degree-two harmonics. No angular band truncation.
        cfg=dict(type='family',r=2,zonal=6,tilt=6,order=6,law='raw')
        S,X,c,keep=o.project(cfg,beat)
        count=0
        for I,(D,A,V) in S.items():
            s,e,H=tr.shape(I)
            for k,v in enumerate(V):
                if abs(s)+e+2*k>4:
                    demand(not v,'ellipsoid leaked')
                    count+=1
        demand(count>100,'weak ellipsoid control')
        cfg=dict(type='family',r=3,zonal=2,order=9,law='branch')
        S,X,c,keep=o.project(cfg,beat)
        demand(not any(o.all_residuals(S,X,c,cfg,beat).values()),'common law')
        demand(c[0,1]==-F(112,891) and c[1,0]==F(24320,127413) and
               X[-3,-3,-3,3]==-F(12288,17765),'detuning or generated harmonic')
        demand(tr.rational((-3,3),S[-3,3])[3]==-2,'missed axial obstruction')
        c[1,0]+=F(1,9999991)
        demand(any(o.all_residuals(S,X,c,cfg,beat).values()),'insensitive control')
        return dict(ellipsoid_zero_slots=count,mismatch_detected=True)
    if name=='obstruction':
        S=tr.solve(tr.mixed(11),beat)
        def entry(p,q):
            I=tr.canon(tr.sectoral(p,q))
            return [v*(-1)**(len(I)+1) for v in tr.rational(I,S[I])]
        P=[(3,8),(4,7),(5,6)]
        x=[3,-8,5]
        b=[sum(x[i]*x[j]*entry(p,q)[k] for i,p in enumerate(P) for j,q in enumerate(P))
           for k in range(12)]
        alphas=[]
        for j in range(9,2,-1):
            g=-b[j]/2
            demand(g>0,'lost negative zonal direction')
            alphas.append(str(g))
            for i,y in enumerate(entry((j,),(j,))):b[i]+=g*y
        demand(not any(b[3:]),'zonal obstruction')
        A=[[F(1),F(1)],[F(1),F(99999,100000)]]
        demand(o.interval_pivots(A,beat)[0]=='+-','false positive Gram test')
        return dict(multipliers=alphas)
    raise ValueError('unknown control')

def run_block(config,heartbeat,run_folder):
    """Return a deterministic receipt. Timing and worker identity are kept by the wrapper."""
    beat=heartbeat
    beat()
    root=Path(run_folder)
    root.mkdir(parents=True,exist_ok=True)
    source={s:hashfile(BASE/s,beat) for s in ('campaign.py','transform.py','observables.py')}
    identity=key(dict(science=source,config=config))
    journal=Journal(root,identity,beat)
    done=root/'complete.json'
    if done.exists():
        ans=read_sealed(done,identity)
        demand(set(ans['files'])==({'result.json'} if config['type']=='control' else {'rows.gz','result.json'}),
               'wrong complete inventory')
        for s,h in ans['files'].items():
            demand(hashfile(root/s,beat)==h,'altered result')
        journal.retire()
        if config['type']=='spectrum':retire_grid(root,identity)
        return ans
    tr.matrices.cache_clear()
    typ=config['type']
    out=dict(config=config,identity=identity,source=source)
    ans=dict(identity=identity,passed=True,files={})
    if typ=='spectrum':
        ans.update(spectrum(config,root,identity,beat,out))
        ans['files']['rows.gz']=hashfile(root/'rows.gz',beat)
    elif typ=='control':
        out['control']=controls(config['name'],beat)
        ans['control']=config['name']
    else:
        nodes,keep=graph(config,beat)
        demand(len(nodes)>0 and len(nodes)==len(set(nodes)),'empty or duplicate multidegree')
        S,X,c=evaluate(config,nodes,journal,beat)
        out['closure']=len(S)
        out.update(o.coefficient_tests(config,S,X,c,keep,beat))
        demand(out['stats']['nodes']==(len(nodes) if keep is None else len(keep)),'coverage gap')
        if typ=='catalog':
            lo=config.get('lo',3)
            out['signatures']=[o.signatures(S,j,lo,beat) for j in range(lo,config['mass']+1)]
        if typ=='gram':
            out['search']=[]
            for d,value,steps in config['tests']:
                c0=None if value is None else F(value)
                out['search'].append(o.gram_search(S,config['mass'],d,c0,steps,beat))
            ans['certified']=sum(q['proved'] for q in out['search'])
        ans.update(nodes=out['stats']['nodes'],max_order=out['stats']['max_order'],
                   projections=out['stats']['projections'])
        write_rows(root/'rows.gz',S,X,c,keep,identity,beat)
        ans['files']['rows.gz']=hashfile(root/'rows.gz',beat)
    atomic(root/'result.json',out)
    ans['files']['result.json']=hashfile(root/'result.json',beat)
    save_sealed(done,ans)
    journal.retire()
    if typ=='spectrum':
        retire_grid(root,identity)
    tr.matrices.cache_clear()
    return ans

def retire_grid(root,identity):
    for name in ('grid.part','grid.pending'):
        if (root/name).exists():atomic(root/name,dict(complete=identity))

def spectrum_nodes(cfg,beat):
    nodes,keep=graph(cfg['graph'],beat)
    target={}
    for I in nodes:
        if keep is not None and I not in keep:continue
        s,e,H=tr.shape(I)
        top=H+2-len(I)
        if len(I)<2 or top<0:continue
        if cfg.get('selector')=='balanced' and (s or e):continue
        if cfg.get('selector')=='tilt' and not (e or any(abs(t)==1 for t in I)):continue
        # Never infer a zero in the solver from this selection.
        # A separate check rejects leaks above the proven maximum.
        slots=[i for i in range(top+1) if i in cfg['indices'] or i==top]
        if slots:target[I]=slots
    demand(target,'empty spectral selection')
    return nodes,target

def sample_once(nodes,T,x,j,root,identity,beat):
    cfg=o.sample_config(x)
    jr=Journal(root,key([identity,x,j]),beat,f'grid{j}_')
    S,X,c=evaluate(cfg,nodes,jr,beat)
    if x!=0:
        errs=o.all_residuals(S,X,c,cfg,beat)
        demand(all(len(I)==1 or not v for I,v in errs.items()),'nonlinear material error')
    rows=[]
    for r,(I,slots) in enumerate(T.items()):
        if r%48==0:beat()
        D,A,V=S[I]
        s,e,H=tr.shape(I)
        demand(not any(V[H+3-len(I):]),'spectrum degree leak')
        f=D*tr.fact(I)
        rows.append([pair(F(V[i]*(-1)**(len(I)+1),f)) for i in slots])
    tr.matrices.cache_clear()
    return rows,jr

def spectral_grid(nodes,T,grid,root,identity,beat):
    path=root/'grid.part'
    cur=root/'grid.pending'
    h=hashlib.sha256()
    data=[[] for _ in T]
    def ingest(rows):
        demand(len(rows)==len(T),'grid size')
        for i,(slots,row) in enumerate(zip(T.values(),rows)):
            if not i%64:beat()
            demand(len(slots)==len(row),'missing channel')
            data[i].append([unpair(a) for a in row])
    offset=count=0
    if cur.exists():
        d=read_sealed(cur,identity)
        demand(0<d['count']<=len(grid),'grid cursor')
        with path.open('rb') as f:
            for j in range(d['count']):
                beat()
                sz=f.read(8)
                n=int.from_bytes(sz,'little')
                demand(len(sz)==8 and 0<n<128*1024**2 and f.tell()+n<=d['bytes'],'grid frame')
                buf=f.read(n)
                h.update(sz)
                h.update(buf)
                x,rows=json.loads(zlib.decompress(buf))
                demand(x==grid[j],'wrong grid point')
                ingest(rows)
            offset=f.tell()
        demand(offset==d['bytes'] and h.hexdigest()==d['prefix'],'bad grid prefix')
        count=d['count']
    for j in range(count,len(grid)):
        x=grid[j]
        rows,jr=sample_once(nodes,T,x,j,root,identity,beat)
        ingest(rows)
        beat()
        buf=zlib.compress(canonical([x,rows]),1)
        sz=len(buf).to_bytes(8,'little')
        with path.open('r+b' if path.exists() else 'w+b') as f:
            f.seek(offset)
            f.truncate()
            f.write(sz)
            f.write(buf)
            f.flush()
            os.fsync(f.fileno())
            offset=f.tell()
        h.update(sz)
        h.update(buf)
        save_sealed(cur,dict(identity=identity,bytes=offset,count=j+1,prefix=h.hexdigest()))
        jr.retire()
        beat()
    return data

def spectrum(cfg,root,identity,beat,out):
    from collections import Counter
    nodes,T=spectrum_nodes(cfg,beat)
    table=o.pole_forest(nodes,beat)
    upper={I:table[I] for I in T}
    del table
    deg=max(sum(v.values()) for v in upper.values())
    grid=list(range(deg+1))+[-8,-10,None]
    data=spectral_grid(nodes,T,grid,root,identity,beat)
    stats=Counter()
    first={}
    target=root/'rows.gz'
    temp=root/'rows.writing'
    with temp.open('wb') as file:
        with gzip.GzipFile(filename='',fileobj=file,mode='wb',mtime=0,compresslevel=3) as f:
            f.write(canonical(dict(version=2,identity=identity,grid=grid)))
            for j,(I,slots) in enumerate(T.items()):
                beat()
                vals=[]
                d=sum(upper[I].values())
                for i,seq in zip(slots,zip(*data[j])):
                    P,h,D=o.recover_function(upper[I],seq,grid)
                    vals.append((i,(P,h,D)))
                    stats['held_out']+=len(seq)-d-1
                    stats['bound_factors']+=d
                o.spectrum_summary(I,vals,upper[I],stats,first)
                f.write(canonical([I,sorted(upper[I].items()),
                    [[i,hex(h),sorted(D.items()),[hex(x) for x in P]] for i,(P,h,D) in vals]]))
        file.flush()
        os.fsync(file.fileno())
    os.replace(temp,target)
    out.update(stats=dict(stats),first=first,grid=grid,closure=len(nodes),bound=deg,
               max_order=max(map(len,T)),targets=len(T))
    return dict(nodes=len(T),max_order=out['max_order'],projections=stats['channels'],
                max_degree=deg,samples=len(grid),checks=stats['held_out'])
