import sys,glob
from paint import *
from multiprocessing import Pool
def one(n):
    cv2.setNumThreads(1)
    try:
        bg=n[:2]=='bg';paint('cut/'+n,seed=1,transparent=not bg,ref=1.32,S=1.,out=D+'cut/'+n+'.png',final=1. if not bg else .625,**(dict(lines=D+'cut/'+n+'_l.png',only_lines=True) if '--l' in sys.argv else {}))
        return None
    except Exception as e:
        import traceback;return n+' '+traceback.format_exc()[-300:]
if __name__=='__main__':
    N=[a for a in sys.argv[1:] if a!='--l'] or [k for k in json.load(open(D+'cut/meta.json'))['box']]
    big=[n for n in N if n[:2]=='bg'];N=[n for n in N if n not in big]
    with Pool(4) as p:
        for r in p.imap_unordered(one,N,chunksize=1):
            if r:print(r,flush=True)
    with Pool(2) as p:
        for r in p.imap_unordered(one,big):
            if r:print(r,flush=True)
