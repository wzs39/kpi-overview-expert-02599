"""Offline browser regressions for both locales. Only --capture writes evidence."""
import csv
import json
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
data = json.loads((root/'02_inputs/facts.json').read_bytes())
cases = [(1, 2, 0, 4, '99.963'), (2, 1, 0, 4, '99.976'),
         (3, 3, 0, 5, '99.993'), (4, 1, 1, 5, '99.969')]


def verify(page, lang):
    en = lang == 'en'
    loc = page.locator
    js = page.evaluate
    page.goto((root/'03_reference_app/index.html').as_uri())
    page.click(f'#language [lang="{lang}"]')

    def select(q=4, area=0, tier=0, metric=1, threshold=95):
        js('''([q,a,t,m,l])=>{
            [4-q,a,t].forEach((v,i)=>controls[i].selectedIndex=v)
            document.activeElement.blur();controls[3].value=l;selected=m;render();window.scrollTo(0,0)
        }''', [q, area, tier, metric, threshold])

    def shot(name, full=True):
        assert js('document.documentElement.scrollWidth<=innerWidth')
        assert not js('''[...document.querySelectorAll('button,select,dialog[open],.pair,.row,.formula')]
            .filter(e=>e.clientWidth && e.scrollWidth>e.clientWidth+1).map(e=>e.innerText)''')
        if '--capture' in sys.argv:
            page.screenshot(path=root/f'evidence/{name}-{lang}.png', full_page=full, animations='disabled')

    def export():
        with page.expect_download() as dl:
            page.click('#export')
        with dl.value.path().open(encoding='utf-8-sig') as f:
            header, *rows = csv.reader(f)
        assert header[:14] == list(data[0]) and len(header) == (16 if en else 14)
        if en:
            assert header[14:] == ['region_en', 'plan_en']
        return rows

    for w,h in [(1440,900),(768,1024),(1280,800)]:
        page.set_viewport_size(dict(width=w,height=h))
        select()
        js('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true))))')
        assert js('''[...document.querySelectorAll('button,select,[data-point] rect')].every(e=>{
            const r=e.getBoundingClientRect();return !e.getClientRects().length||Math.min(r.width,r.height)>=44})''')
        assert js('''[...document.querySelectorAll('body *')].every(e=>!e.getClientRects().length||parseFloat(getComputedStyle(e).fontSize)>=12)''')
        positions = loc('[data-metric]').evaluate_all('''els=>els.map(e=>{
            const r=e.getBoundingClientRect()
            const bottom=n=>{const a=document.createRange();a.selectNodeContents(n.firstChild);return a.getBoundingClientRect().bottom-r.top}
            return [r.height,bottom(e.querySelector('.num')),...[...e.querySelectorAll('.pair b')].map(bottom)]})''')
        spread = [max(a)-min(a) for a in zip(*positions)]
        assert spread[0] == 0 and max(spread)<=2,(lang,w,positions)
        print(lang,w,'height/value/attainment/YoY/QoQ spread px',spread)
        assert loc('.key path[stroke="#564fd4"]:not([stroke-dasharray])').count()==1
        assert loc('.key path[stroke="#bd6924"][stroke-dasharray]').count()==1
        assert js('getComputedStyle(document.querySelector("[data-metric]")).transitionDuration==="0s"')
        if w == 1280:
            assert js('''[...document.querySelectorAll('#plot text')].every(e=>e.getBoundingClientRect().bottom<=innerHeight)''')
            shot('1280x800',False)

    select(threshold=100)
    assert '5 / 6' in page.inner_text('.counts') and '1 / 12' in page.inner_text('#drivers .bad')
    assert all(x in page.inner_text('.compare') for x in ['97.8%', '105%', '107.7%', 'no causal' if en else '非因果'])
    target,x,y = loc('.axis i').evaluate_all('es=>es.map(e=>parseFloat(e.style.left))')
    assert x<target<y
    loc('#focus button').focus()
    page.keyboard.press('Enter')
    assert '409336' in page.inner_text('.formula') and '749700' in page.inner_text('.formula')
    assert loc('#drawer p.row b').all_inner_texts()==list(map(str,list(next(r for r in data if list(r.values())[:3]==['2026Q4','华南','旗舰版']).values())[3:]))
    shot('drawer',False)
    page.click('#drawer [lang="zh-CN"]' if en else '#drawer [lang="en"]')
    assert js('selected===1 && value(3)==="100" && document.activeElement.closest("dialog")!==null')
    page.keyboard.press('Escape')
    page.wait_for_selector('#focus button:focus')
    page.click(f'#language [lang="{lang}"]')
    select(1,4,3)
    assert loc('[data-metric]').count()==6 and loc('main svg:visible,.bar:visible,.axis:visible,.track:visible,[data-detail]').count()==0
    assert loc('#drivers').is_hidden() and loc('#trend').bounding_box()['width']==loc('.analysis').bounding_box()['width']
    assert [r[:14] for r in export()]==[['2026Q1','西部','轻享版']+['']*11]
    shot('empty',False)
    page.tap('#clear')
    assert loc('[data-detail]:visible').count()==12 and js('selected===1&&controls.every(c=>!c.selectedIndex)')
    for q,a,t,m,raw in cases:
        select(q,a,t,m,100)
        card=f'[data-metric="{m}"]'
        assert '100.0%' in page.inner_text(card) and loc(card+' .row .bad').count()==1
        expected=('Overall attainment · Raw ' if en else '汇总达成 · 原值 ')+raw+'% ＜ 100%'
        def check_note(scope):
            n=loc(scope+' .precision').first
            assert n.is_visible() and n.inner_text()==n.get_attribute('aria-label')==expected,(scope,expected,n.inner_text())
        for scope in (card,'#focus','#drivers'):
            check_note(scope)
        if t:
            assert loc('.axis').count()==0 and ('No valid comparison' if en else '其余样本不足') in page.inner_text('#focus')
            assert raw in loc('[data-detail] .precision').get_attribute('aria-label')
            shot('threshold')
        loc('#focus button').press('Enter')
        check_note('#drawer')
        page.keyboard.press('Escape')
        page.wait_for_selector('#focus button:focus')
    select(3,2,0,0)
    assert '1200' in page.inner_text('.goal')
    regional = [r for r in data if r['quarter']=='2026Q3' and r['area']=='华南']
    weakest = min(regional, key=lambda r:r['mrr'])
    rest = sum(r['mrr'] for r in regional if r!=weakest)*12/10000
    assert f'{rest:.1f}' in page.inner_text('.compare')
    loc('#focus button').press('Enter')
    assert loc('#drawer p.row b').all_inner_texts()==list(map(str,list(weakest.values())[3:]))
    page.keyboard.press('Escape')
    page.wait_for_selector('#focus button:focus')
    select(metric=2)
    assert loc('#plot path[stroke="#564fd4"]').get_attribute('d').count('M')==2
    assert ('Isolated dots' if en else '孤点') in page.inner_text('.gap')
    loc('[data-point="1"]').press('Enter')
    assert js('''document.activeElement.matches('[data-point]:focus-visible') && getComputedStyle(document.activeElement).outlineStyle==='none' && getComputedStyle(document.activeElement.querySelector('rect')).stroke!=='none' ''')
    shot('gap')
    select()
    heights=lambda: loc('.bar div').evaluate_all('es=>es.map(e=>e.getBoundingClientRect().height)')
    mixed=heights()
    totals=[sum(r['mrr'] or 0 for r in data if r['quarter']==f'2026Q{i}') for i in range(1,5)]
    errors=[abs(sum(mixed[i*3:i*3+3])-83*v/max(totals)) for i,v in enumerate(totals)]
    assert len(mixed)==12 and max(errors)<=1
    select(4,2,1)
    assert heights()[-3:]==[83,0,0]
    select()
    js('facts.forEach(r=>{if(r.mrr!=null)r.mrr=0});render()')
    assert heights()==[0]*12
    for limit in (90,95,100):
        for offset in (-1,0,1):
            js('''([limit,offset])=>facts.forEach(r=>{r.tickets=10000;r.met=97*limit+offset})''',[limit,offset])
            select(4,1,1,5,limit)
            assert loc('[data-metric="5"] .row .bad').count()==int(offset<0)
            assert ('⚠' in page.inner_text('[data-detail]'))==(offset<0)
    print(lang,'4 raw alerts x 4 scopes + aria, 9 boundaries, empty 0/0 reset 12, axis, keyboard, drawer, CAC OK')
    print(lang,'bars 83/0/0, zero 12/12, mixed max error px',f'{max(errors):.6f}')


with sync_playwright() as pw:
    browser=pw.chromium.launch()
    errors=[]
    for language in ['en','zh-CN']:
        page=browser.new_page(offline=True,has_touch=True,reduced_motion='reduce')
        page.set_default_timeout(4000)
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda r:errors.append(r.url) if r.url.startswith('http') else None)
        page.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
        verify(page,language)
        page.close()
    browser.close()
    assert not errors,errors
