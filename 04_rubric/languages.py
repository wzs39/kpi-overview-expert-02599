from playwright.sync_api import sync_playwright
from pathlib import Path
import json,csv,re
root=Path(__file__).resolve().parents[1]
url=(root/'03_reference_app/index.html').as_uri()
truth=json.loads((root/'04_rubric/ground_truth.json').read_bytes())
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    errors=[]
    p=browser.new_page(offline=True,has_touch=True)
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.on('request',lambda r: errors.append(r.url) if r.url.startswith('http') else None)
    p.set_default_timeout(3000)
    p.goto(url)
    assert p.locator('html').get_attribute('lang')=='en'
    def switch(lang,scope='#language'):
        p.locator(f'{scope} [data-lang="{lang}"]').click()
        assert p.locator('html').get_attribute('lang')==lang
    def resize(w,h):
        p.set_viewport_size(dict(width=w,height=h))
        p.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(1))))')
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),w
        rects=p.locator('[data-point] rect').evaluate_all("""els=>els.map(e=>e.getBoundingClientRect().toJSON())""")
        assert len(rects)==4 and all(min(r['width'],r['height'])>=44 for r in rects),rects
        assert all(x['right']<=y['left'] for x,y in zip(rects,rects[1:]))
        return min(r['width'] for r in rects)
    def check():
        overflow=p.evaluate("""()=>[...document.querySelectorAll('#cards button,#drivers button,#inspect,.summary,.bars,.stacktitle,nav,dialog[open],#filters')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>[e.className,e.innerText])""")
        assert not overflow,(p.viewport_size,overflow)
        if p.locator('html').get_attribute('lang')=='en':
            text=p.inner_text('body')+p.evaluate("""()=>Array.from(document.querySelectorAll('[aria-label]'),e=>e.getAttribute('aria-label')).join(' ')""")
            assert not re.search('[一-鿿]',text.replace('简体中文','')),text[-700:]
    def geometry():
        rows=p.locator('.track').evaluate_all("""els=>els.map(e=>{
          const r=e.getBoundingClientRect()
          return [r.left,r.width,r.left+parseFloat(getComputedStyle(e,'::after').left),
                  e.firstChild.getBoundingClientRect().right,e.nextElementSibling.innerText]
        })""")
        assert len(rows)==12
        for j in range(3):
            values=[a[j] for a in rows]
            assert min(values)>0 and max(values)-min(values)<0.01,rows
        pair=[r for r in rows if r[-1]=='101.5%']
        assert len(pair)==2 and abs(pair[0][3]-pair[1][3])<0.1,pair
        return [round(r[3],3) for r in pair],round(pair[0][2],3)
    for lang in ['en','zh-CN']:
        switch(lang)
        p.reload()
        assert p.locator('html').get_attribute('lang')==lang
        for w,h in [(1440,900),(1280,720),(768,1024),(390,844),(320,700),(360,700),(361,700),(620,800),(621,800),(700,800),(701,800),(980,800),(981,800),(1161,800)]:
            p.click('#reset')
            resize(w,h)
            check()
            ends,marker=geometry()
            switch('en' if lang=='zh-CN' else 'zh-CN')
            geometry()
            switch(lang)
            assert geometry()==(ends,marker)
            if w in [1440,1280,768,390,320]:
                print(lang,w,'ends',ends,'target',marker,'axis spread 0')
            p.click('[data-metric="0"]')
            check()
            if lang=='en':assert 'Actual (CNY 10,000)' in p.inner_text('#trend')
            p.click('#reset')
            if lang=='en' and w in [1440,1280,768,390]:
                p.screenshot(animations='disabled',path=root/f'evidence/{w}en.png',full_page=True)
            p.click('[data-metric="2"]')
            p.locator('select').first.select_option('2026Q2')
            check()
            missing=p.locator('#drivers .missing')
            assert missing.count()==1 and missing.evaluate('e=>e.scrollWidth<=e.clientWidth && e.scrollHeight<=e.clientHeight')
            if lang=='en':
                assert missing.inner_text()=='Monthly gross profit for new customers is missing'
                if w==320:p.locator('#drivers').screenshot(animations='disabled',path=root/'evidence/320enMissing.png')
            p.locator('select').first.select_option('2026Q4')
            p.tap('[data-point="1"]')
            check()
            assert ('Monthly gross profit for new customers is missing' if lang=='en' else '新客月毛利') in p.inner_text('#inspect')
            if w in [1440,1280,768,390]:
                p.tap('[data-bar="0"]')
                assert ('Enterprise' if lang=='en' else '旗舰版') in p.inner_text('#inspect')
                for i,v in enumerate(['2026Q3','华南','旗舰版','100']):
                    p.locator('select').nth(i).select_option(v)
                p.tap('[data-point="2"]')
                p.tap('[data-detail]')
                check()
                if lang=='en' and w==390:p.screenshot(animations='disabled',path=root/'evidence/390enDrawer.png')
                switch('en' if lang!='en' else 'zh-CN','#drawer')
                switch(lang,'#drawer')
                assert p.locator('#drawer').is_visible()
                assert p.evaluate('controls.map(c=>c.value)')==['2026Q3','华南','旗舰版','100']
                assert p.evaluate('selected===2&&checkpoint===2')
                if w==1440:
                    for x,y in [(390,844),(844,390),(320,700),(1440,900)]:
                        print(lang,x,'drawer open min hit px',resize(x,y))
                        assert p.evaluate('document.activeElement.closest("dialog")!==null')
                p.keyboard.press('Escape')
                resize(w,h)
                assert p.evaluate("document.activeElement.hasAttribute('data-detail')")
                with p.expect_download() as dl:p.click('#export')
                with open(dl.value.path(),encoding='utf-8-sig') as f:
                    rows=list(csv.DictReader(f))
                    assert len(rows)==1 and rows[0]['area']=='华南'
                    if lang=='en':assert rows[0]['plan_en']=='Enterprise' and 'South' in dl.value.suggested_filename
        p.click('#reset')
        resize(1440,900)
        p.click('[data-metric="2"]')
        p.locator('[data-point="1"]').focus()
        resize(390,844)
        assert p.evaluate("document.activeElement.dataset.point==='1'&&checkpoint===1")
        p.tap('[data-detail="0"]')
        resize(844,390)
        switch(lang,'#drawer')
        resize(390,844)
        assert p.evaluate("checkpoint===1 && document.querySelectorAll('[data-point]')[1].textContent.length>0")
        p.keyboard.press('Escape')
        resize(1440,900)
        p.click('#reset')
        p.locator('select').nth(3).select_option('100')
        assert p.locator('#cards .row .bad').count()==5
        p.tap('[data-point="3"]')
        assert '97.8%' in p.inner_text('#inspect')
        p.locator('select').nth(1).select_option('华南')
        p.locator('select').nth(2).select_option('旗舰版')
        assert '52.0%' in p.inner_text('#drivers')
        p.tap('[data-detail]')
        record=next(r for r in json.loads((root/'02_inputs/facts.json').read_bytes()) if list(r.values())[:3]==['2026Q4','华南','旗舰版'])
        assert p.locator('#drawer p.row b').all_inner_texts()==list(map(str,list(record.values())[3:]))
        p.keyboard.press('Escape')
        with p.expect_download() as dl:p.click('#export')
        with open(dl.value.path(),encoding='utf-8-sig') as f:
            exported=list(csv.DictReader(f))
            assert len(exported)==1 and all(exported[0][k]==str(v) for k,v in record.items())
        p.click('#reset')
        assert '107.7%' in p.inner_text('#focus')
        print(lang,'Q4 alert > chart > South Enterprise > 11 measures > CSV exact > reset OK')
        tiny=0
        for key,expected in truth.items():
            q,a,b,lag=key.split('|')
            if lag=='4':continue
            p.evaluate("""v=>{v.forEach((s,i)=>controls[i].value=s);render()}""",[q,a,b])
            actual=p.evaluate("""()=>Array.from(document.querySelectorAll('#cards button'),e=>[e.querySelector('.num').firstChild.textContent,...Array.from(e.querySelectorAll('.pair b'),b=>b.innerText.match(/-?[0-9]+[.][0-9]|—/)[0])])""")
            year=truth[q+'|'+a+'|'+b+'|4']
            assert actual==[[v[0],v[3],year[i][2],v[2]] for i,v in enumerate(expected)],(key,actual)
            tiny+=p.locator('.pair b[title]:not([title=""])').count()
            if key=='2026Q1|全部|全部|1':
                for idx,cls in [(2,'good'),(3,'bad'),(5,'good')]:
                    badge=p.locator('[data-metric]').nth(idx).locator('.pair b').last
                    assert badge.get_attribute('class')==cls and '0.0' in badge.inner_text()
            check()
        print(lang,'1920 exact, tiny',tiny,'14 widths OK')
        assert tiny==16
    p.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error('blocked')}})")
    p.reload()
    switch('zh-CN')
    switch('en')
    assert not errors,errors
    print('Storage blocked fallback OK')
    browser.close()
