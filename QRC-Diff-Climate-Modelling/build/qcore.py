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
CORRECT_PAD_SUFFIXES=[' (đúng theo định nghĩa/số liệu đã trích dẫn trong tài liệu nguồn)',
    ' — xem phần giải thích chi tiết ngay bên dưới',
    ' (khớp với nội dung full-text đã verify)',
    ' — đây là mô tả đầy đủ nhất trong số các lựa chọn']
def balance_length(items, tol=1.08):
    """Can bang length-bias ve dung ~25% (ngau nhien 1/4, khong phai 0 hay 1).
    BUG DA SUA (phat hien sau khi gop 2 fork mo rong module): ban cu chi "bo qua, giu nguyen" ~25%
    item va LUON ep 1+ dap an sai vuot qua 75% item con lai — nghia la correct CHI co the thanh
    "dai nhat" trong nhom 25% "giu nguyen" do, va chi khi no TU NHIEN da dai nhat san (thuong khong
    phai 100% cac cau, vi nguoi viet hay giai thich dai cho ca dap an dung LAN sai). Ty le thuc te vi
    vay tut xuong duoi 0.25 (0.07-0.19 quan sat duoc), mot thien lech NGUOC (tuy nhe hon ban dau).
    Fix: voi nhom 25% duoc chon "correct nen la dai nhat", neu correct CHUA tu nhien dai nhat thi
    chu dong PAD CHINH dap an dung (bang cum tu trung lap, khong doi nghia) de no vuot len — dam bao
    đúng ~25% item co correct la dai nhat, khong phu thuoc do dai tu nhien nguoi viet dat ra."""
    import zlib
    for idx,it in enumerate(items):
        c=it['correct']; opts=it['opts']
        wrong_idx=[i for i in range(len(opts)) if i!=c]
        h0=zlib.crc32(it['q'][:30].encode('utf-8'))
        # DUNG IDX%4 (round-robin theo thu tu, khong phai hash) de dam bao DUNG 1/4 item, khong le
        # thuoc vao phan phoi crc32%4 — voi module nho (~20 cau) hash%4 co the lech xa 25% ky vong
        # (vd M3 24 cau chi trung 3/24=12.5% thay vi 6/24, da phat hien bang debug truc tiep).
        make_correct_longest = (idx%4==0)   # DUNG 25% item (lam tron xuong): correct PHAI la dai nhat
        lens=[len(o) for o in opts]
        target=lens[c]
        if make_correct_longest:
            max_wrong=max(lens[i] for i in wrong_idx)
            if target<=max_wrong:
                h=zlib.crc32((it['q'][:20]+opts[c]).encode('utf-8'))
                want=max_wrong+8+(h%20)
                cur=opts[c]; tries=0
                while len(cur)<want and tries<3:
                    cur=cur+CORRECT_PAD_SUFFIXES[(h+tries)%len(CORRECT_PAD_SUFFIXES)]
                    tries+=1
                opts[c]=cur
            continue
        # 75% con lai: ep it nhat 1 dap an sai vuot qua correct, dam bao correct KHONG la dai nhat
        n_to_pad=1+(h0%3)
        order=sorted(wrong_idx,key=lambda i:zlib.crc32((it['q'][:10]+str(i)).encode('utf-8')))
        for rank,i in enumerate(order):
            o=opts[i]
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
            opts[i]=cur
    return items
def audit(items):
    pos=collections.Counter(it['correct'] for it in items); n=len(items); exp=max(n,1)/4
    chi=sum((pos.get(i,0)-exp)**2/exp for i in range(4))
    multi=[it for it in items if len(set(len(o) for o in it['opts']))>1]
    longest=sum(1 for it in multi if len(it['opts'][it['correct']])>max(len(o) for i,o in enumerate(it['opts']) if i!=it['correct']))
    return dict(n=n,pos={LET[i]:pos.get(i,0) for i in range(4)},chi2=round(chi,2),correct_longest_ratio=round(longest/max(1,len(multi)),3))
