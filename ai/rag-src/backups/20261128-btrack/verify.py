"""Read-only RAG artifact checks; isolated browser contexts only.

Run: python D:/0.study/ai/rag-src/verify.py
Produces qa-report.json and qa-<width>-<theme>.png beside this script.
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
REPORT = ROOT / 'qa-report.json'
RESULT = {'target': str(HTML), 'time': datetime.now(timezone.utc).isoformat(),
          'checks': [], 'screenshots': [], 'browser_errors': []}


def check(name, condition, detail=None):
    RESULT['checks'].append({'name': name, 'pass': bool(condition), 'detail': detail})


def static_checks():
    soup = BeautifulSoup(HTML.read_text(encoding='utf-8'), 'html.parser')
    lessons = soup.select('section.lesson')
    expected = [f'l{i}' for i in range(1, 13)]
    check('12 lesson IDs in order', [x.get('id') for x in lessons] == expected)
    ids = [x['id'] for x in soup.select('[id]')]
    check('unique IDs', len(ids) == len(set(ids)))
    quizzes = soup.select('.quiz')
    check('36 quizzes', len(quizzes) == 36, len(quizzes))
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
    check('12 completion buttons', len(soup.select('section.lesson .done-btn')) == 12)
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
        browser = None
        try:
            browser = p.chromium.launch(headless=True)
            RESULT['browser'] = 'Playwright Chromium'
        except Exception as first:
            RESULT['chromium_launch_error'] = str(first)
            edge = next((Path(base) / 'Microsoft/Edge/Application/msedge.exe'
                         for base in [os.environ.get('PROGRAMFILES(X86)', r'C:\Program Files (x86)'),
                                      os.environ.get('PROGRAMFILES', r'C:\Program Files')]
                         if (Path(base) / 'Microsoft/Edge/Application/msedge.exe').is_file()), None)
            if edge is None:
                check('browser launch', False, 'Chromium failed; Edge not found in default Program Files paths. No download attempted.')
                return
            try:
                browser = p.chromium.launch(headless=True, executable_path=str(edge))
                RESULT['browser'] = 'Isolated headless Edge fallback'
            except Exception as second:
                check('browser launch', False, str(second))
                return
        check('browser launch', True)
        context = browser.new_context(viewport={'width': 390, 'height': 844},
                                      color_scheme='light', reduced_motion='reduce')
        page = context.new_page()
        page.on('pageerror', lambda exc: RESULT['browser_errors'].append(str(exc)))
        try:
            page.goto(HTML.as_uri(), wait_until='load')
            page.wait_for_function("document.querySelector('#prog-n').textContent.trim() === '0/12'")
            check('fresh isolated progress is 0/12', page.locator('#prog-n').inner_text().strip() == '0/12')
            q = page.locator('.quiz').first
            q.locator('.opt:not([data-ok])').first.click()
            check('wrong option feedback', q.locator('.fb').is_visible() and
                  '오답' in q.locator('.verdict').inner_text() and not q.locator('.why').is_visible())
            q.locator('.opt[data-ok]').click()
            check('correct after wrong feedback', q.locator('.fb').is_visible() and
                  '정답' in q.locator('.verdict').inner_text() and q.locator('.why').is_visible())
            page.locator('#l1 .done-btn').click()
            check('completion changes progress to 1/12', page.locator('#prog-n').inner_text().strip() == '1/12')
            page.reload(wait_until='load')
            check('completion survives reload', page.locator('#prog-n').inner_text().strip() == '1/12'
                  and page.locator('#l1 .done-btn').get_attribute('aria-pressed') == 'true')
            # Exercise every completion control, using only this disposable context.
            for i in range(2, 13):
                page.locator(f'#l{i} .done-btn').click()
            check('all 12 completion controls work', page.locator('#prog-n').inner_text().strip() == '12/12'
                  and page.locator('section.lesson.is-done').count() == 12)
            page.locator('#menu-btn').click()
            check('menu opens', page.locator('#toc').is_visible())
            page.locator('#menu-btn').click()
            check('menu closes', not page.locator('#toc').is_visible())
            page.locator('#menu-btn').click()
            page.locator('#toc a[href="#l2"]').click()
            page.wait_for_function("location.hash === '#l2'")
            check('TOC anchor moves and closes menu', page.url.endswith('#l2')
                  and not page.locator('#toc').is_visible())
            rect = page.locator('#l2').bounding_box()
            check('anchor target is in viewport', rect is not None and 0 <= rect['y'] < 844, rect)
        except Exception as exc:
            check('functional sequence completed', False, str(exc))
        finally:
            context.close()
        for width in [390, 360, 1280]:
            for theme in ['light', 'dark']:
                ctx = browser.new_context(viewport={'width': width, 'height': 844},
                                          color_scheme=theme, reduced_motion='reduce')
                pg = ctx.new_page()
                try:
                    pg.goto(HTML.as_uri(), wait_until='load')
                    pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                    dimensions = pg.evaluate("""() => ({viewport: innerWidth,
                        document: document.documentElement.scrollWidth,
                        body: document.body.scrollWidth,
                        bg: getComputedStyle(document.body).backgroundColor,
                        overflowing: [...document.querySelectorAll('body *')]
                          .filter(e => {const r=e.getBoundingClientRect(); return r.width > 0 && (r.right > innerWidth+1 || r.left < -1)})
                          .slice(0,12).map(e => ({tag:e.tagName, cls:e.className, text:e.textContent.slice(0,70)}))})""")
                    check(f'no horizontal overflow {width} {theme}',
                          max(dimensions['document'], dimensions['body']) <= width + 1, dimensions)
                    pg.locator('#menu-btn').click()
                    menu_width = pg.evaluate('document.documentElement.scrollWidth')
                    check(f'open menu no overflow {width} {theme}', menu_width <= width + 1, menu_width)
                    pg.locator('#menu-btn').click()
                    path = ROOT / f'qa-{width}-{theme}.png'
                    pg.screenshot(path=str(path), full_page=False)
                    RESULT['screenshots'].append(str(path))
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
