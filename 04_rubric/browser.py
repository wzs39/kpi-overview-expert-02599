from playwright.sync_api import sync_playwright
from pathlib import Path
import json,csv,sys,platform,importlib.metadata
root=Path(__file__).resolve().parents[1]
truth=json.loads((root/'04_rubric/ground_truth.json').read_bytes())
data=json.loads((root/'02_inputs/facts.json').read_bytes())
print(platform.system(),platform.release(),sys.version.split()[0],'playwright',importlib.metadata.version('playwright'))
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    print('Chromium',browser.version)
    errors=[]
    for w,h in [(1440,900),(1280,720),(768,1024),(390,844)]:
        page=browser.new_page(viewport=dict(width=w,height=h),offline=True,has_touch=True,reduced_motion="reduce")
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
        page.on('request',lambda r:errors.append(r.url) if r.url.startswith('http') else None)
        page.goto((root/'03_reference_app/index.html').as_uri())
        page.set_default_timeout(3000)
        page.click('#language [lang="zh-CN"]')
        def snap(tag):
            page.evaluate("""async()=>{
              await document.fonts.ready
              await Promise.all(document.getAnimations().map(a=>a.finished.catch(()=>{})))
              await new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve(true))))
            }""")
            if tag=='drawer':
                assert page.evaluate("""()=>document.activeElement.closest('dialog')!==null &&
                    getComputedStyle(document.querySelector('[data-metric="1"]')).transform==='none'""")
            page.screenshot(animations='disabled',path=root/f'evidence/{w}{tag}.png',full_page=tag=='overview')
        def pick(i,s):
            page.locator('select').nth(i).select_option(s)
        def layout():
            assert page.evaluate("""()=>{
              const rect=e=>e.getBoundingClientRect()
              const boxes=[...document.querySelectorAll('#cards button')].map(rect)
              const ticks=[...document.querySelectorAll('#plot text')].map(rect)
              return document.documentElement.scrollWidth<=innerWidth &&
                boxes.every(b=>b.width===boxes[0].width||Math.abs(b.width-boxes[0].width)<1) &&
                boxes.filter(b=>b.top===boxes[0].top).length===(innerWidth<=980?2:3) &&
                ticks.every((a,i)=>ticks.slice(i+1).every(b=>a.right<=b.left||b.right<=a.left||a.bottom<=b.top||b.bottom<=a.top)) &&
                [...document.querySelectorAll('.pair,.stacktitle,#cards button')].every(e=>e.scrollWidth<=e.clientWidth+1)
            }"""),w
        layout()
        snap('overview')
        assert page.eval_on_selector('#focus','e=>e.getBoundingClientRect().bottom<=innerHeight')
        assert '107.7%' in page.inner_text('#focus')
        assert page.evaluate("""()=>[...document.querySelectorAll('body *')].filter(e=>e.getClientRects().length).every(e=>parseFloat(getComputedStyle(e).fontSize)>=12)""")
        assert page.evaluate("""()=>new Set([...document.querySelectorAll('.track span')].map(e=>e.style.width)).size>3""")
        page.tap('#focus button')
        assert '华南 / 旗舰版' in page.inner_text('#drawer')
        page.keyboard.press('Escape')
        page.click('[data-metric="2"]')
        assert page.locator('#plot path[stroke="#564fd4"]').get_attribute('d').count('M')==2
        for i in range(4):
            pt=page.locator('[data-point]').nth(i)
            box=pt.bounding_box()
            assert box['width']>=44 and box['height']>=44,box
            pt.tap()
            assert f'2026Q{i+1}' in page.inner_text('#inspect')
            if i==1:
                assert '新客月毛利缺报' in page.inner_text('#inspect')
                assert page.eval_on_selector('#inspect','e=>e.scrollWidth<=e.clientWidth && [...e.children].every(c=>getComputedStyle(c).whiteSpace==="nowrap")')
                if w==390: page.locator('#trend').screenshot(animations='disabled',path=root/'evidence/390CAC.png')
            pt.focus()
            page.keyboard.press('Enter')
            assert f'2026Q{i+1}' in page.inner_text('#inspect')
        pick(0,'2026Q1')
        assert '2026Q1' in page.inner_text('#focus')
        page.locator('[data-detail]').last.click()
        assert '未报送' in page.inner_text('#drawer') and '—%' not in page.inner_text('#drawer')
        page.keyboard.press('Escape')
        page.click('#reset')
        print(w,'touch keyboard Q1-Q4, missing reason, focus, drawer, font >=12 OK')
        assert page.locator('#drivers .bad').inner_text()=='预警切片 1 / 12'
        assert '华南 · 旗舰版' in page.locator('[data-detail]').first.inner_text()
        assert '52.0%' in page.locator('[data-detail]').first.inner_text()
        assert page.locator('[data-metric="2"] .pair .bad').count()==2
        assert '105' in page.inner_text('#trend')
        assert page.locator('#plot [stroke-dasharray]').count()==1
        assert page.locator('.bar div').count()==12
        page.locator('[data-point="1"]').focus()
        page.keyboard.press('Enter')
        assert '2026Q2' in page.inner_text('#inspect')
        page.locator('[data-bar="0"]').click()
        assert '旗舰版' in page.inner_text('#inspect')
        assert '4955.2' in page.locator('[data-bar]').first.inner_text()
        assert '97.8%' in page.locator('[data-metric="1"]').inner_text().replace(' ','')
        page.click('[data-metric="3"]')
        assert page.locator('#cards .row .bad').count()==2
        pick(3,'90')
        assert page.locator('#cards .row .bad').count()==0
        pick(3,'100')
        assert page.locator('#cards .row .bad').count()==5
        page.click('[data-metric="1"]')
        pick(1,'华南')
        pick(2,'旗舰版')
        layout()
        assert '⚠' in page.inner_text('#drivers')
        page.locator('[data-detail]').click()
        assert '华南 / 旗舰版' in page.inner_text('#drawer')
        assert page.locator('#drawer p.row b').all_inner_texts()==[str(v) for v in list(next(r for r in data if list(r.values())[:3]==['2026Q4','华南','旗舰版']).values())[3:]]
        if w in [390,1440]:snap('drawer')
        if w==1440:
            baseline=(root/'evidence/1440drawer.png').read_bytes()
            assert page.screenshot(animations='disabled')==baseline
            print('1440 drawer settled, independent second capture byte-identical')
        page.keyboard.press('Escape')
        with page.expect_download() as download:
            page.click('#export')
        with open(download.value.path(),encoding='utf-8-sig') as f:
            assert list(csv.DictReader(f))==[{k:str(v) for k,v in r.items()} for r in data if list(r.values())[:3]==['2026Q4','华南','旗舰版']]
        pick(0,'2026Q1')
        pick(1,'西部')
        pick(2,'轻享版')
        assert '暂无' in page.inner_text('#trend') and not page.inner_text('#drivers')
        with page.expect_download() as empty:
            page.click('#export')
        with open(empty.value.path(),encoding='utf-8-sig') as f:
            assert list(csv.reader(f))[1]==['2026Q1','西部','轻享版']+['']*11
        page.click('#reset')
        assert page.locator('[data-detail]').count()==12
        if w==1440:
            for key,expected in truth.items():
                q,a,b,lag=key.split('|')
                if lag=='4':continue
                for i,v in enumerate([q,a,b]):pick(i,v)
                actual=page.locator('#cards button').evaluate_all(r"""els=>els.map(e=>{
                  const num=s=>s.textContent.replace(/[^0-9.—-]/g,'')
                  return [num(e.querySelector('.num')),...Array.from(e.querySelectorAll('.pair b'),num)]
                })""")
                year=truth[q+'|'+a+'|'+b+'|4']
                want=[[v[0],v[3],year[i][2],v[2]] for i,v in enumerate(expected)]
                assert actual==want,(key,actual,want)
            print('80 filters x 6 cards x 4 displayed values exact')
        page.click('#reset')
        for i in range(6):
            page.locator('[data-metric]').nth(i).click()
            layout()
        page.locator('[data-point]').first.tap()
        page.set_viewport_size(dict(width=w-2,height=h))
        page.wait_for_timeout(150)
        assert '2026Q1' in page.inner_text('#inspect')
        pick(2,'旗舰版')
        page.locator('[data-bar]').first.tap()
        assert '标准版' not in page.inner_text('#inspect')
        page.click('#reset')
        page.evaluate("""()=>{
          const base=facts.at(-1)
          const edit=(tier,tickets,met)=>({...base,area:'华东',tier,tickets,met})
          facts.splice(-12,12,edit('旗舰版',1000,722),edit('标准版',100,0),edit('轻享版',0,0))
          facts.forEach(r=>{if(r.mrr!=null)r.mrr=0})
          selected=5;render()
        }""")
        assert ['标准版','旗舰版','轻享版']==[s.split(' · ')[1].split()[0] for s in page.locator('[data-detail]>span').all_inner_texts()]
        assert '72.2%' in page.inner_text('#focus')
        assert page.evaluate("""()=>!document.querySelector('.bars').innerHTML.match(/NaN|Infinity/)""")
        assert page.evaluate("""()=>{
          const [a,b]=facts.slice(-3)
          Object.assign(a,{opening:1000,closing:1200,revenue:1000,cost:200})
          Object.assign(b,{opening:1000,closing:null,revenue:1000,cost:null})
          const v=stats([a,b])
          return !isFinite(v[1].x)&&!isFinite(v[3].x)&&v[0].x===0&&isFinite(v[5].x)
        }""")
        page.evaluate("""()=>{facts[facts.length-1]=Object.fromEntries(Object.entries({...facts.at(-1),area:'北,"区'}).reverse())}""")
        with page.expect_download() as special:
            page.click('#export')
        with open(special.value.path(),encoding='utf-8-sig') as f:
            assert list(csv.reader(f))[-1][:3]==['2026Q4','北,"区','轻享版']
        print('zero rate, exclusion, partial null, zero bars, resize, empty and escaped CSV OK')
        page.evaluate("""()=>{
          const base=facts.at(-1)
          facts.splice(0,facts.length,...quarters.flatMap(q=>['旗舰版','标准版'].map((tier,j)=>({
            ...base,quarter:q,area:'华东',tier,opening:1000,spend:0,newGP:10,
            mrr:q==='2026Q4'?(j?null:100000):50000
          }))))
          selected=2;render()
        }""")
        assert '部分缺报' in page.inner_text('[data-bar="3"]')
        assert page.evaluate("""()=>[...document.querySelectorAll('.bar')].every(e=>Math.abs([...e.children].reduce((a,c)=>a+parseFloat(c.style.height),0)-100)<0.001)""")
        assert '0.0个月' in page.inner_text('#focus') and '反向达成率不可计算' in page.inner_text('#focus')
        assert '反向分母为零' in page.inner_text('[data-metric="2"]')
        page.locator('[data-detail]').first.click()
        assert '0.0个月' in page.inner_text('#drawer') and '反向达成率不可计算' in page.inner_text('#drawer')
        print('partial ARR label, heights 100/100/100/100, zero CAC summary/card/drawer OK')
        assert not errors,errors
        print(w,h,'layout trend stack alert drill export empty reset 6 metrics OK, errors',errors,flush=True)
        page.close()
    browser.close()

