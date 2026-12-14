"""Read-only RAG artifact checks; isolated browser contexts only.

Run: python D:/0.study/ai/rag-src/verify.py
Produces qa-btrack-report.json and qa-btrack-*.png beside this script.
Never installs browsers or reads an existing browser profile.
"""
from __future__ import annotations

import json
import os
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent
HTML = ROOT.parent / 'rag.html'
REPORT = ROOT / 'qa-btrack-report.json'
RESULT = {'target': str(HTML), 'time': datetime.now(timezone.utc).isoformat(),
          'checks': [], 'screenshots': [], 'browser_errors': []}


def check(name, condition, detail=None):
    RESULT['checks'].append({'name': name, 'pass': bool(condition), 'detail': detail})


def static_checks():
    soup = BeautifulSoup(HTML.read_text(encoding='utf-8'), 'html.parser')
    lessons = soup.select('section.lesson')
    expected = [f'l{i}' for i in range(1, 16)]
    check('15 lesson IDs in order', [x.get('id') for x in lessons] == expected)
    ids = [x['id'] for x in soup.select('[id]')]
    check('unique IDs', len(ids) == len(set(ids)))
    quizzes = soup.select('.quiz')
    check('45 quizzes', len(quizzes) == 45, len(quizzes))
    positions = []
    for lesson in lessons:
        lid = lesson.get('id')
        check(f'{lid}: 3 quizzes', len(lesson.select('.quiz')) == 3)
        for selector in ['.hook', '.why-box', '.analogy', 'ol.key', '.ex',
                         'ol.chain', '.case .src', '.practice', '.memo',
                         '.mission', '.link', 'button.done-btn']:
            check(f'{lid}: {selector}', bool(lesson.select_one(selector)))
        check(f'{lid}: at most 3 concepts', 1 <= len(lesson.select('ol.key > li')) <= 3)
        check(f'{lid}: 3–6 history links', 3 <= len(lesson.select('ol.chain > li')) <= 6)
        for label in ['쉬운 예시', '꼬리에 꼬리를 무는 역사', '실제 사례',
                      '따라 하는 실습', '외우는 법']:
            check(f'{lid}: label {label}', label in [x.get_text(strip=True) for x in lesson.select('.lab')])
        practice = lesson.select_one('.practice')
        if practice:
            check(f'{lid}: 3–6 practice steps', 3 <= len(practice.select('ol.steps > li')) <= 6)
            for selector in ['.pt', '.pm', '.try', 'details > summary']:
                check(f'{lid}: practice {selector}', bool(practice.select_one(selector)))
            check(f'{lid}: result disclosure', any('결과 확인' in x.get_text() for x in practice.select('summary')))
        mission = lesson.select_one('.mission')
        if mission:
            summaries = [x.get_text(' ', strip=True) for x in mission.select('summary')]
            check(f'{lid}: two hints', any('힌트 1' in x or '힌트1' in x for x in summaries)
                  and any('힌트 2' in x or '힌트2' in x for x in summaries))
            check(f'{lid}: model answer', bool(mission.select_one('details.ans')))
    for i, quiz in enumerate(quizzes, 1):
        opts = quiz.select('.opt')
        correct = [j for j, x in enumerate(opts) if x.has_attr('data-ok')]
        check(f'quiz {i}: exactly one correct', len(correct) == 1)
        check(f'quiz {i}: explained wrong options', len(opts) >= 2 and
              all(x.get('data-why', '').strip() for x in opts if not x.has_attr('data-ok')))
        check(f'quiz {i}: feedback and explanation', bool(quiz.select_one('.fb .verdict'))
              and bool(quiz.select_one('.fb .why')))
        positions.extend(j + 1 for j in correct)
    distribution = dict(sorted(Counter(positions).items()))
    RESULT['correct_position_distribution'] = distribution
    check('correct positions distributed', len(distribution) >= 2 and
          max(distribution.values(), default=0) <= max(1, len(quizzes) * .6), distribution)
    nav = soup.select_one('#toc')
    check('TOC and menu controls', nav is not None and bool(soup.select_one('#menu-btn')))
    check('TOC covers all lessons', nav is not None and
          all(nav.select_one(f'a[href="#{lid}"]') for lid in expected))
    check('15 completion buttons', len(soup.select('section.lesson .done-btn')) == 15)
    broken = []
    for tag in soup.select('a[href]'):
        href = tag['href']
        url = urlsplit(href)
        if url.scheme or url.netloc:
            continue
        target = (HTML.parent / unquote(url.path)).resolve() if url.path else HTML
        if not target.exists():
            broken.append(href)
        elif url.fragment:
            target_soup = soup if target == HTML else BeautifulSoup(target.read_text(encoding='utf-8'), 'html.parser')
            if target_soup.find(id=unquote(url.fragment)) is None:
                broken.append(href)
    check('internal and relative links exist', not broken, broken)


def browser_checks():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        edge = next((Path(base) / 'Microsoft/Edge/Application/msedge.exe'
                     for base in [os.environ.get('PROGRAMFILES(X86)', r'C:\Program Files (x86)'),
                                  os.environ.get('PROGRAMFILES', r'C:\Program Files')]
                     if (Path(base) / 'Microsoft/Edge/Application/msedge.exe').is_file()), None)
        if edge is None:
            check('isolated Edge launch', False, 'Edge not found; no browser download attempted.')
            return
        browser = p.chromium.launch(headless=True, executable_path=str(edge))
        RESULT['browser'] = 'Isolated headless Edge'
        check('isolated Edge launch', True)
        context = browser.new_context(viewport={'width': 390, 'height': 844},
                                      color_scheme='light', reduced_motion='reduce')
        # No persistent context, user profile or source repository execution.
        context.route('http://**/*', lambda route: route.abort())
        context.route('https://**/*', lambda route: route.abort())
        page = context.new_page()
        page.on('pageerror', lambda exc: RESULT['browser_errors'].append(str(exc)))
        try:
            page.goto(HTML.as_uri(), wait_until='load')
            page.wait_for_function("document.querySelector('#prog-n').textContent.trim() === '0/15'")
            check('fresh isolated progress is 0/15', page.locator('#prog-n').inner_text().strip() == '0/15')
            check('storage key unchanged', page.locator('body').get_attribute('data-key') == 'rag-study-v1')
            # Legacy format observed in shared script and assembled HTML:
            # rag-study-v1 -> {"l1":true, ... "l12":true}.
            page.evaluate("""() => localStorage.setItem('rag-study-v1',
                JSON.stringify(Object.fromEntries(Array.from({length:12}, (_,i)=>['l'+(i+1),true]))))""")
            page.reload(wait_until='load')
            page.wait_for_function("document.querySelector('#prog-n').textContent.trim() === '12/15'")
            check('legacy 12 completions preserved with new denominator',
                  all(page.locator(f'#l{i} .done-btn').get_attribute('aria-pressed') == 'true'
                      for i in range(1, 13)) and page.locator('#prog-n').inner_text().strip() == '12/15')
            check('new lessons initially incomplete',
                  all(page.locator(f'#l{i} .done-btn').get_attribute('aria-pressed') == 'false'
                      for i in range(13, 16)))
            for lid in ['l13', 'l14', 'l15']:
                for idx in range(3):
                    q = page.locator(f'#{lid} .quiz').nth(idx)
                    q.locator('.opt:not([data-ok])').first.click()
                    check(f'{lid} quiz {idx+1}: wrong feedback',
                          q.locator('.fb').is_visible() and '오답' in q.locator('.verdict').inner_text()
                          and not q.locator('.why').is_visible())
                    q.locator('.opt[data-ok]').click()
                    check(f'{lid} quiz {idx+1}: correct after wrong',
                          q.locator('.fb').is_visible() and '정답' in q.locator('.verdict').inner_text()
                          and q.locator('.why').is_visible())
                page.locator('#menu-btn').click()
                check(f'{lid}: menu opens', page.locator('#toc').is_visible())
                page.locator(f'#toc a[href="#{lid}"]').click()
                page.wait_for_function(f"location.hash === '#{lid}'")
                check(f'{lid}: TOC navigates and closes', page.url.endswith('#'+lid)
                      and not page.locator('#toc').is_visible())
                rect = page.locator('#'+lid).bounding_box()
                check(f'{lid}: target in viewport', rect is not None and 0 <= rect['y'] < 844, rect)
                page.locator(f'#{lid} .done-btn').click()
                expected = f'{int(lid[1:])}/15'
                check(f'{lid}: new completion advances progress',
                      page.locator('#prog-n').inner_text().strip() == expected)
            page.reload(wait_until='load')
            check('all 15 completions survive reload',
                  page.locator('#prog-n').inner_text().strip() == '15/15'
                  and page.locator('section.lesson.is-done').count() == 15)
            saved = page.evaluate("JSON.parse(localStorage.getItem('rag-study-v1'))")
            check('legacy and new stored flags all preserved', all(saved.get(f'l{i}') is True for i in range(1,16)))
        except Exception as exc:
            check('functional sequence completed', False, str(exc))
        finally:
            context.close()
        for width in [390, 360, 1280]:
            for theme in ['light', 'dark']:
                ctx = browser.new_context(viewport={'width': width, 'height': 844},
                                          color_scheme=theme, reduced_motion='reduce')
                ctx.route('http://**/*', lambda route: route.abort())
                ctx.route('https://**/*', lambda route: route.abort())
                pg = ctx.new_page()
                pg.on('pageerror', lambda exc: RESULT['browser_errors'].append(str(exc)))
                try:
                    pg.goto(HTML.as_uri(), wait_until='load')
                    pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                    dimensions = pg.evaluate("""() => ({viewport: innerWidth,
                        document: document.documentElement.scrollWidth,
                        body: document.body.scrollWidth,
                        bg: getComputedStyle(document.body).backgroundColor})""")
                    check(f'no horizontal overflow {width} {theme}',
                          max(dimensions['document'], dimensions['body']) <= width + 1, dimensions)
                    pg.locator('#menu-btn').click()
                    menu_width = pg.evaluate('document.documentElement.scrollWidth')
                    check(f'open menu no overflow {width} {theme}', menu_width <= width + 1, menu_width)
                    pg.locator('#menu-btn').click()
                    path = ROOT / f'qa-btrack-{width}-{theme}.png'
                    pg.screenshot(path=str(path), full_page=False)
                    RESULT['screenshots'].append(str(path))
                    if width == 390:
                        for lid in ['l13', 'l14', 'l15']:
                            pg.locator('#menu-btn').click()
                            pg.locator(f'#toc a[href="#{lid}"]').click()
                            pg.wait_for_function(f"location.hash === '#{lid}'")
                            pg.wait_for_timeout(250)
                            shot = ROOT / f'qa-btrack-{lid}-390-{theme}.png'
                            pg.screenshot(path=str(shot), full_page=False)
                            RESULT['screenshots'].append(str(shot))
                except Exception as exc:
                    check(f'layout {width} {theme}', False, str(exc))
                finally:
                    ctx.close()
        check('no JavaScript runtime errors', not RESULT['browser_errors'], RESULT['browser_errors'])
        browser.close()


def main():
    if not HTML.exists():
        RESULT['status'] = 'pending_html'
        check('target exists', False, 'HTML not present; rerun after assembly.')
    else:
        check('target exists', True)
        try:
            static_checks()
        except Exception as exc:
            check('static checks completed', False, str(exc))
        try:
            browser_checks()
        except Exception as exc:
            check('browser checks completed', False, str(exc))
        RESULT['status'] = 'pass' if all(x['pass'] for x in RESULT['checks']) else 'fail'
    REPORT.write_text(json.dumps(RESULT, ensure_ascii=False, indent=2), encoding='utf-8')
    failures = [x for x in RESULT['checks'] if not x['pass']]
    print(json.dumps({'status': RESULT['status'], 'checks': len(RESULT['checks']),
                      'failures': failures, 'report': str(REPORT),
                      'screenshots': len(RESULT['screenshots'])}, ensure_ascii=False, indent=2))
    return 0 if RESULT['status'] in ['pass', 'pending_html'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
