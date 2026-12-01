import re, json
from sitelib import page, write, ROOT, MODULES

def load_module_bank(mid, slug):
    path = f'{ROOT}/vi/{slug}/bank.html'
    txt = open(path, encoding='utf-8').read()
    m = re.search(r'id="bank-data"[^>]*>(.*?)</script>', txt, re.S)
    data = json.loads(m.group(1))
    assert data['module'] == mid, f'module mismatch in {path}: {data["module"]} != {mid}'
    return data

def main():
    all_items = []
    all_essays = []
    module_titles = {}
    for mid, slug, title in MODULES:
        d = load_module_bank(mid, slug)
        module_titles[mid] = title
        for it in d['items']:
            it2 = dict(it)
            it2['module'] = mid
            all_items.append(it2)
        for e in d.get('essays', []):
            e2 = dict(e)
            e2['module'] = mid
            all_essays.append(e2)

    expected_total = sum(1 for mid, slug, title in MODULES for _ in load_module_bank(mid, slug)['items'])
    assert len(all_items) == expected_total, f'lost items while merging: {len(all_items)} != {expected_total}'

    bank_data = dict(module='all', moduleTitles=module_titles, items=all_items, essays=all_essays)
    per_module_counts = ', '.join(f'{module_titles[mid]}: {sum(1 for i in all_items if i["module"]==mid)} câu' for mid, _, _ in MODULES)
    body = (
        '<h1>Ngân hàng câu hỏi — Tất cả module</h1>'
        f'<p class="lead">Gom toàn bộ {len(all_items)} câu trắc nghiệm từ 7 module vào 1 nơi, lọc được theo module/nguồn/mức độ/chủ đề. '
        'Không có câu nào bị mất khi gom — số liệu từng module: ' + per_module_counts + '.</p>'
        '<div id="bank"></div>'
        '<script id="bank-data" type="application/json">' + json.dumps(bank_data, ensure_ascii=False).replace('</', '<\\/') + '</script>'
        '<p class="modnav"><a href="../index.html">&larr; Về trang chủ</a></p>'
    )
    write('bank/index.html', page('Ngân hàng câu hỏi — Tất cả module', body, depth=1,
        desc=f'{len(all_items)} câu trắc nghiệm gom từ 7 module, lọc được',
        scripts=['theme.js', 'bank-all.js']))
    print(f'bank/index.html: {len(all_items)} items merged from {len(MODULES)} modules (expected {expected_total}) — OK' if len(all_items) == expected_total else 'MISMATCH')

if __name__ == '__main__':
    main()
