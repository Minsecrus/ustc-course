"""Assign every inventory record to a course slug (resolving mixed dirs) and to a planning group.

Writes .handoff/plan_in/<group>.json (compact records for planners) and prints group stats.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from course_map import COURSES  # noqa: E402

# filename regex -> slug, applied to records whose dir mapping is "mixed"
MIXED_RULES = [
    (r'nonlinearelliptic', 'math/nonlinear-elliptic-pde'),
    (r'ODEintro', 'math/intro-differential-equations'),
    (r'CDA', 'math/categorical-data-analysis'),
    (r'Bayes', 'math/bayesian-statistics'),
    (r'nonparastat', 'math/nonparametric-statistics'),
    (r'problimit|LTmid', 'math/limit-theory-of-probability'),
    (r'convexopt', 'math/convex-optimization'),
    (r'advstat|largesample', 'math/statistics-misc'),
    (r'MSA-A-exams', 'math/multivariate-statistical-analysis'),
    (r'TSA-A-exams', 'math/time-series-analysis'),
    (r'statistics\.zip', 'math/statistics-misc'),
    (r'logic', 'cs/mathematical-logic'),
    (r'datastructure-exams', 'cs/algebraic-structures'),
    (r'数学分析\(B\)历年真题', 'math/mathematical-analysis-b1'),
    (r'全国大学生数学竞赛辅导讲座', 'math/linear-algebra-b1'),
    (r'线性代数\(B1\)', 'math/linear-algebra-b1'),
    (r'\(A1\)', 'math/linear-algebra-a1'),
    (r'\(A2\)', 'math/linear-algebra-a2'),
    (r'\(B2\)', 'math/linear-algebra-b2'),
    (r'\(B1\)', 'math/linear-algebra-b1'),
    (r'线性代数\(A\)历年真题', 'math/linear-algebra-a1'),
    (r'线性代数\(B\)历年真题', 'math/linear-algebra-b1'),
    (r'随机过程\(B\)', 'math/applied-stochastic-processes-stat'),
]

GROUPS = {
    'G01-ma-a': ['math/mathematical-analysis-a1', 'math/mathematical-analysis-a2', 'math/mathematical-analysis-a3'],
    'G02-ma-b': ['math/mathematical-analysis-b1', 'math/mathematical-analysis-b2', 'math/mathematical-analysis-b3'],
    'G04-linalg': ['math/linear-algebra-a1', 'math/linear-algebra-a2', 'math/linear-algebra-b1', 'math/linear-algebra-b2'],
    'G05-complex': ['math/complex-functions', 'math/complex-analysis'],
    'G06-real-func': ['math/real-analysis', 'math/functional-analysis', 'math/harmonic-analysis',
                      'math/advanced-real-analysis', 'math/advanced-functional-analysis'],
    'G07-equations': ['math/ode-and-pde', 'math/modern-pde', 'math/linear-elliptic-pde', 'math/nonlinear-elliptic-pde',
                      'math/intro-differential-equations', 'math/equations-of-mathematical-physics'],
    'G08-geometry': ['math/algebraic-topology', 'math/geometric-analysis', 'math/foundations-of-geometry',
                     'math/complex-geometry', 'math/several-complex-variables', 'math/differential-geometry',
                     'math/differentiable-manifolds', 'math/topology', 'math/riemannian-geometry', 'math/riemann-surfaces'],
    'G09-probability': ['math/probability-sms', 'math/probability-stat', 'math/probability-and-statistics',
                        'math/advanced-probability', 'math/limit-theory-of-probability'],
    'G10-statistics': ['math/mathematical-statistics-sms', 'math/mathematical-statistics-stat',
                       'math/regression-analysis-sms', 'math/regression-analysis-stat',
                       'math/applied-stochastic-processes-sms', 'math/applied-stochastic-processes-stat',
                       'math/stochastic-processes-sms', 'math/statistics-misc', 'math/time-series-analysis',
                       'math/multivariate-statistical-analysis', 'math/categorical-data-analysis',
                       'math/bayesian-statistics', 'math/nonparametric-statistics', 'math/sampling-survey'],
    'G11-algebra': ['math/basic-algebra', 'math/abstract-algebra', 'math/algebra', 'math/commutative-algebra',
                    'math/algebraic-geometry', 'math/algebraic-number-theory', 'math/homological-algebra',
                    'math/lie-algebras', 'math/representation-theory'],
    'G12-applied': ['math/numerical-analysis', 'math/numerical-methods', 'math/optimization-algorithms',
                    'math/convex-optimization', 'math/operations-research', 'math/combinatorics',
                    'math/graph-theory-sms', 'math/computer-graphics'],
    'G13-cmc': ['math/cmc'],
    'G14-phys-general': ['physics/mechanics', 'physics/thermal-physics', 'physics/electromagnetism',
                         'physics/optics', 'physics/atomic-physics'],
    'G15a-phys-mech-ed': ['physics/theoretical-mechanics', 'physics/electrodynamics', 'physics/computational-physics'],
    'G15b-phys-thermo-qm': ['physics/thermodynamics-statistical-physics', 'physics/quantum-mechanics',
                            'physics/solid-state-physics', 'physics/quantum-physics'],
    'G16-phys-adv': ['physics/general-relativity-cosmology', 'physics/modern-atomic-physics',
                     'physics/intro-atomic-molecular-physics', 'physics/quantum-field-theory',
                     'physics/advanced-quantum-mechanics', 'physics/frontiers-condensed-matter',
                     'physics/intro-controlled-fusion', 'physics/intro-plasma-physics', 'physics/astronomy-core',
                     'physics/astronomy-elective', 'physics/astronomy-graduate'],
    'G17-cs-sw': ['cs/programming', 'cs/data-structures', 'cs/algorithms', 'cs/algebraic-structures',
                  'cs/mathematical-logic', 'cs/graph-theory', 'cs/operating-systems', 'cs/database-systems',
                  'cs/compilers', 'cs/computer-networks', 'cs/computer-organization', 'cs/intro-computer-systems',
                  'cs/microcomputer-embedded', 'cs/computer-control', 'cs/ai-fundamentals'],
    'G18-cs-ee': ['cs/signals-and-systems', 'cs/circuit-theory', 'cs/digital-circuits', 'cs/analog-electronics'],
    'G19-entrance-misc': ['entrance/math-entrance', 'entrance/physics-entrance', 'entrance/english-entrance',
                          'entrance/cs-entrance', 'entrance/admission-tests', 'entrance/math-summer-camp',
                          'entrance/math-phd-qualifying', 'entrance/school-rules-test', 'politics/xi-thought',
                          'politics/ethics-and-law', 'politics/mao-thought', 'other/organic-chemistry',
                          'other/brain-cognitive-science'],
}


def resolve(rec):
    slug = rec.get('course_guess')
    if rec.get('course_mixed'):
        name = Path(rec['rel']).name
        for pat, s in MIXED_RULES:
            if re.search(pat, rec['rel'] if 'MSA-A' in pat or 'TSA-A' in pat else name):
                return s
        return slug
    return slug


def main():
    recs = json.load(open(ROOT / '.handoff/inventory.json', encoding='utf-8'))
    slug2group = {s: g for g, ss in GROUPS.items() for s in ss}
    missing_slugs = [s for s in COURSES if s not in slug2group]
    if missing_slugs:
        print('COURSES not in any group:', missing_slugs)
    per = defaultdict(list)
    bad = []
    for r in recs:
        s = resolve(r)
        r['course'] = s
        if s not in COURSES:
            bad.append((r['id'], r['rel'], s))
            continue
        r['group'] = r.get('group')
        r['plan_group'] = slug2group[s]
    (ROOT / '.handoff/inventory.json').write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding='utf-8')
    if bad:
        print('UNRESOLVED:', *bad, sep='\n  ')
    outd = ROOT / '.handoff/plan_in'
    outd.mkdir(parents=True, exist_ok=True)
    byid = {r['id']: r for r in recs}
    for r in recs:
        if 'plan_group' not in r:
            continue
        if 'byte_dup_of' in r:
            continue  # auto-dropped; keep out of planner input
        c = {
            'id': r['id'], 'course': r['course'], 'src': r['group'], 'path': r['rel'], 'abs': r['abs'],
            'status': r['status'], 'pages': r.get('pages', 0),
        }
        if r.get('scan_pages'):
            c['scan_pages'] = r['scan_pages'] if len(r['scan_pages']) < 40 else f"{len(r['scan_pages'])} pages"
        if r.get('toc'):
            c['toc'] = [f"p{t[2]}:{t[1]}" for t in r['toc']][:150]
        if r.get('sample'):
            c['sample'] = r['sample'][:420]
        if r.get('existing_tex'):
            c['existing_tex'] = r['existing_tex']
            c['existing_tex_unified'] = r.get('existing_unified', False)
            if r.get('existing_mode') == 'splice':
                c['existing_tex_note'] = 'SPLICE: this tex covers ONLY the scanned pages; text pages were never transcribed'
        if r.get('download_verified'):
            c['download_status'] = r['download_verified']
            c['download_compiled_pdf'] = r.get('download_pdf')
        dups = [x['id'] for x in recs if x.get('byte_dup_of') == r['id']]
        if dups:
            c['byte_identical_copies'] = [byid[d]['rel'] for d in dups]
        if r['status'] == 'DOC':
            c['docsrc'] = str(ROOT / '.handoff/docsrc' / r['id'])
        if r['status'] in ('SCAN_FULL', 'SCAN_MIXED', 'TEXT', 'ENCRYPTED', 'CORRUPT') and r['ext'] == '.pdf':
            c['text_dump'] = str(ROOT / '.handoff/text' / f"{r['id']}.txt")
        if r['group'] == 'download' and r.get('download_pdf'):
            c['text_dump'] = str(ROOT / '.handoff/text' / f"{r['id']}.txt")
        if r['status'] == 'ARCHIVE':
            import zipfile
            try:
                z = zipfile.ZipFile(r['abs'])
                names = []
                for i in z.infolist():
                    n = i.filename
                    try:
                        n = n.encode('cp437').decode('gbk')
                    except Exception:
                        pass
                    if not n.endswith('/'):
                        names.append(n)
                c['zip_contents'] = names[:60]
            except Exception as e:  # noqa
                c['zip_contents'] = [f'error {e}']
            ex_dir = Path(r['abs']).with_name(Path(r['abs']).stem + '_解压')
            c['extracted_dir_exists'] = ex_dir.exists()
            if '电磁学H期中期末' in r['rel']:
                c['extracted_to'] = str(ROOT / '.handoff/docsrc/em2025H_zip/latex源代码')
        per[r['plan_group']].append(c)
    stats = []
    for g in GROUPS:
        items = per.get(g, [])
        (outd / f'{g}.json').write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding='utf-8')
        pages = sum(i['pages'] or 0 for i in items)
        tex = sum(1 for i in items if i.get('existing_tex'))
        stats.append((g, len(items), pages, tex))
        print(f'{g:20} records={len(items):4} pages={pages:5} existing_tex={tex:4}')
    print('total', sum(s[1] for s in stats), sum(s[2] for s in stats))


if __name__ == '__main__':
    main()
