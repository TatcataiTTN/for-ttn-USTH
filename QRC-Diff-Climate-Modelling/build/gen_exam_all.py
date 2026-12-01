import random, json
from gen_bank_all import load_module_bank
from sitelib import page, write, MODULES

PER_MODULE = 6          # 6 * 7 modules = 42 câu — an toàn vì module ít câu nhất (M4) có 9 câu
TIME_SEC = 60 * 60       # 60 phút cho 42 câu

def build_set(seed):
    rng = random.Random(seed)
    picked = []
    module_titles = {}
    for mid, slug, title in MODULES:
        d = load_module_bank(mid, slug)
        module_titles[mid] = title
        items = list(d['items'])
        rng.shuffle(items)
        for it in items[:PER_MODULE]:
            it2 = dict(it)
            it2['module'] = mid
            picked.append(it2)
    rng.shuffle(picked)
    return picked, module_titles

def main():
    exam_set, module_titles = build_set(seed=2026)
    assert len(exam_set) == PER_MODULE * len(MODULES), f'expected {PER_MODULE*len(MODULES)} got {len(exam_set)}'
    exam_data = dict(timeSec=TIME_SEC, moduleTitles=module_titles, sets=[exam_set])
    body = (
        '<h1>Luyện đề tổng hợp — QRC-Diff-Climate-Modelling</h1>'
        f'<p class="lead">1 đề {len(exam_set)} câu rút đều ({PER_MODULE} câu/module) từ cả 7 module, '
        f'{TIME_SEC//60} phút, không xem lại được đáp án cho tới khi nộp bài. '
        'Đề cố định (không đổi mỗi lần tải lại) để luyện lại được chính đề đã làm.</p>'
        '<div id="exam"></div>'
        '<script id="exam-data" type="application/json">' + json.dumps(exam_data, ensure_ascii=False).replace('</', '<\\/') + '</script>'
        '<p class="modnav"><a href="../index.html">&larr; Về trang chủ</a> &middot; <a href="../bank/index.html">Ngân hàng câu hỏi đầy đủ</a></p>'
    )
    write('exam/index.html', page('Luyện đề tổng hợp', body, depth=1,
        desc=f'{len(exam_set)} câu, {TIME_SEC//60} phút, rút đều từ 7 module',
        scripts=['theme.js', 'exam-all.js']))
    print(f'exam/index.html: {len(exam_set)} questions, {TIME_SEC//60} min — OK')

if __name__ == '__main__':
    main()
