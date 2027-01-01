"""Dry testing for scientific payloads, including interrupted journal recovery."""
import gc,hashlib,json,time,tempfile
from pathlib import Path
import psutil
import campaign as k

def replay():
    cfg=dict(type='family',r=3,zonal=3,law='branch',order=15)
    class Hold(BaseException):pass
    with tempfile.TemporaryDirectory(dir=k.BASE) as z:
        d=Path(z)
        a,b=d/'fresh',d/'resume'
        t=k.JOURNAL_SECONDS
        k.JOURNAL_SECONDS=.01
        def stop():
            if (b/'cursor.pending').exists():raise Hold()
        try:k.run_block(cfg,stop,b)
        except Hold:pass
        else:raise ValueError('failed to interrupt')
        k.JOURNAL_SECONDS=t
        u=(b/'nodes.part').read_bytes()
        assert len(u)>32
        src=json.loads((b/'cursor.pending').read_bytes())['body']
        print('interrupt',src['count'],'nodes',len(u),'bytes',flush=True)
        (b/'nodes.part').write_bytes(bytes([254])+u[1:])
        try:k.run_block(cfg,lambda:None,b)
        except ValueError as e:print('bad prefix rejected',e)
        else:raise ValueError('missed prefix corruption')
        (b/'nodes.part').write_bytes(u+b'uncommitted tail')
        one=k.run_block(cfg,lambda:None,b)
        assert one==k.run_block(cfg,lambda:None,a)==k.run_block(cfg,lambda:None,b)
        (b/'rows.gz').write_bytes(b'invalid')
        for path,other in [(b,cfg),(a,dict(cfg,order=16))]:
            try:k.run_block(other,lambda:None,path)
            except ValueError as e:print('rejected',e)
            else:raise ValueError('wrongly accepted changed data')
        print('fresh = recovered = cached',one,flush=True)

def bench(cfg):
    gc.collect()
    start=time.perf_counter()
    p=psutil.Process()
    tick=[start,start,0,0]
    def beat():
        t=time.perf_counter()
        tick[2]=max(tick[2],t-tick[1])
        tick[1]=t
        if t-tick[0]>.2:
            tick[0]=t
            tick[3]=max(tick[3],p.memory_info().rss/2**20)
    with tempfile.TemporaryDirectory(dir=k.BASE) as z:
        root=Path(z)
        out=k.run_block(cfg,beat,root)
        beat()
        ans=json.loads((root/'result.json').read_bytes())
        assert k.run_block(cfg,beat,root)==out
        print(cfg,round(time.perf_counter()-start,3),'s',
              round(tick[3],1),'MiB',round(tick[2],4),'s max gap',
              'rows',round((root/'rows.gz').stat().st_size/1024**2,3),'MiB',
              'bits',ans['stats']['max_bits'],'N',out['nodes'],
              'projections',out['projections'],'kinds',ans['kind'],flush=True)

if __name__=='__main__':
    import sys
    p=psutil.Process()
    p.cpu_affinity([min(p.cpu_affinity())])
    if hasattr(psutil,'BELOW_NORMAL_PRIORITY_CLASS'):p.nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
    if len(sys.argv)>1:
        for arg in sys.argv[1:]:bench(json.loads(arg))
    else:
        replay()
        bench(dict(type='family',r=3,zonal=1,modes=[3,4],other=2,tilt=2,order=15,law='fixed',retain=[3,4]))
        bench(dict(type='family',r=4,zonal=4,order=24,law='branch'))
        bench(dict(type='family',r=3,zonal=0,modes=[3,6],other=16,order=16,law='fixed',retain=[3,6]))
        bench(dict(type='catalog',mass=20,lo=3,r=3,law='raw'))
        print('PASS')
