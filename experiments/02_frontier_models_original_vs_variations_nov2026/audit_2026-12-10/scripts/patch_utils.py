import sys,re
blk_eq=open('<workdir>/work/block_isequiv.py').read()
blk_norm=open('<workdir>/work/block_norm.py').read()
for f in sys.argv[1:]:
    s=open(f).read()
    if 'normalize_final_answer_minerva' in s: print('skip',f); continue
    i=s.index('def is_equiv'); j=s.index('def get_unnormalized_answer')
    legacy=s[i:j].replace('def is_equiv(','def is_equiv_minerva(',1).replace('x1 and x2 are normalized latex string','Original (Minerva-era) comparison, kept only to reproduce old scores. x1 and x2 are normalized latex string')
    s=s[:i]+blk_eq.rstrip()+'\n\n\n'+legacy.rstrip()+'\n\n\n'+s[j:]
    k=s.index('def normalize_final_answer')
    s=s[:k]+blk_norm.rstrip()+'\n'
    open(f,'w').write(s); print('patched',f)
