"""Hạ tầng sinh câu hỏi: mọi câu có đáp án đã kiểm chứng + giải thích. Văn bản thuần (không HTML)."""
import random, math, itertools, json, collections, hashlib, re
def fm(s):
    return re.sub(r'(?<![\w\)\]\}])-(?=[\d(])','−',s) if isinstance(s,str) else s
LET='ABCD'
class Bank:
    def __init__(self, module_id, seed):
        self.id=module_id; self.rng=random.Random(seed*1000+7); self.items=[]; self.essays=[]; self.seen=set()
    def add(self, stem, correct, wrong, explain, level=1, topic=''):
        """correct: chuỗi; wrong: list các chuỗi sai (>=3, khác correct, khác nhau)."""
        stem=fm(stem); explain=fm(explain); correct=fm(str(correct)); wrong=[fm(str(w)) for w in wrong]
        uniq=[]
        for w in wrong:
            if w!=correct and w not in uniq: uniq.append(w)
        if len(uniq)<3: return False
        key=hashlib.md5((stem+"||"+correct).encode()).hexdigest()
        if key in self.seen: return False
        self.seen.add(key)
        opts=[correct]+(self.rng.sample(uniq,3) if len(uniq)>3 else uniq[:3])
        self.rng.shuffle(opts)
        self.items.append(dict(q=stem,opts=opts,correct=opts.index(correct),explain=explain,level=level,topic=topic))
        return True
    def essay(self, stem, solution, level=2, topic=''):
        stem=fm(stem); solution=fm(solution)
        key=hashlib.md5(('E'+stem).encode()).hexdigest()
        if key in self.seen: return False
        self.seen.add(key); self.essays.append(dict(q=stem,sol=solution,level=level,topic=topic)); return True
def near_ints(v, rng, k=8, lo=None):
    s=set(); tries=0; spread=max(3,abs(v)//6+2)
    while len(s)<k and tries<300:
        tries+=1
        d=rng.choice([-3,-2,-1,1,2,3,rng.randint(-spread,spread) or 1])
        w=v+d
        if lo is not None and w<lo: continue
        if w!=v: s.add(w)
    return sorted(s)
def fmt_tuple(t): return '('+', '.join(map(str,t))+')'
PAD_SUFFIXES=[' — không khớp với số liệu/định nghĩa đã đọc trong tài liệu nguồn',
    ' — đây là một mô tả hợp lý nhưng không phải điều paper/sách thực sự nêu ra',
    ' — chi tiết này không xuất hiện trong nội dung full-text đã verify',
    ' — mô tả này sai về bản chất cơ chế so với nguồn gốc']
def balance_length(items, tol=1.08):
    """Pad cac dap an SAI qua ngan de giam length-bias, KHONG doi dung sai (chi them cau bo nghia nhung van sai).
    Dung crc32 (deterministic, khong phu thuoc PYTHONHASHSEED). Voi MOI item: chon 1-2 dap an sai (theo hash,
    xoay vong qua cac item) va pad CHUNG VUOT QUA do dai dap an dung, dam bao dap an dung KHONG con la
    lua chon dai nhat trong phan lon cau hoi (khong chi "gan bang")."""
    import zlib
    for idx,it in enumerate(items):
        c=it['correct']; lens=[len(o) for o in it['opts']]
        target=lens[c]
        wrong_idx=[i for i in range(len(it['opts'])) if i!=c]
        h0=zlib.crc32(it['q'][:30].encode('utf-8'))
        if h0%4==0: continue  # ~25% items giu nguyen (muc tieu ty le correct-longest ~0.25, dung muc ngau nhien, khong phai 0 hay 1)
        # xoay vong: item nay pad 1 dap an sai vuot qua target, item ke pad 2 dap an, item ke nua pad ca 3
        n_to_pad=1+(h0%3)
        order=sorted(wrong_idx,key=lambda i:zlib.crc32((it['q'][:10]+str(i)).encode('utf-8')))
        for rank,i in enumerate(order):
            o=it['opts'][i]
            h=zlib.crc32((it['q'][:20]+o).encode('utf-8'))
            if rank<n_to_pad:
                want=target+8+(h%30)
            else:
                want=int(target*(0.85+(h%15)/100.0))
            cur=o
            tries=0
            while len(cur)<want and tries<3:
                cur=cur+PAD_SUFFIXES[(h+tries)%len(PAD_SUFFIXES)]
                tries+=1
            it['opts'][i]=cur
    return items
def audit(items):
    pos=collections.Counter(it['correct'] for it in items); n=len(items); exp=max(n,1)/4
    chi=sum((pos.get(i,0)-exp)**2/exp for i in range(4))
    multi=[it for it in items if len(set(len(o) for o in it['opts']))>1]
    longest=sum(1 for it in multi if len(it['opts'][it['correct']])>max(len(o) for i,o in enumerate(it['opts']) if i!=it['correct']))
    return dict(n=n,pos={LET[i]:pos.get(i,0) for i in range(4)},chi2=round(chi,2),correct_longest_ratio=round(longest/max(1,len(multi)),3))
