from pathlib import Path
import os, threading, functools, json
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'tests'; results=[]
# Network and file navigation are blocked in the execution environment.
# Exercise the actual HTML/CSS/JS in an isolated Chromium document instead.
html=(ROOT/'site/index.html').read_text().replace('<link rel="stylesheet" href="style.css">','<style>'+ (ROOT/'site/style.css').read_text()+'</style>').replace('<script src="content.js" defer></script><script src="app.js" defer></script>','')
scripts=(ROOT/'site/content.js').read_text()+'\n'+(ROOT/'site/app.js').read_text()
def load(page, saved='en', blocked=False):
    page.set_content(html.replace('</body>', '<script>'+ ('Object.defineProperty(window,"localStorage",{get(){throw Error("blocked")}});' if blocked else 'Object.defineProperty(window,"localStorage",{value:{getItem:()=>'+json.dumps(saved)+',setItem:(k,v)=>window.savedLanguage=v},configurable:true});')+'</script>'+'<script>'+scripts+'</script></body>'))
def check(id,desc,fn):
    try: assert fn(); results.append([id,desc,'PASS'])
    except Exception as e: results.append([id,desc,'FAIL: '+str(e)])
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900}); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
    load(page)
    check('TC01','Home loads with title',lambda:page.title()=='Student portfolio | Learning log')
    check('TC02','All anchor targets exist',lambda:page.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].every(a=>document.querySelector(a.hash))"))
    page.locator('#work').scroll_into_view_if_needed(); check('TC03','Work section reachable by scrolling',lambda:page.evaluate('document.querySelector("#work").getBoundingClientRect().bottom>0 && document.querySelector("#work").getBoundingClientRect().top<innerHeight') or page.evaluate('location.hash')=='#work')
    for i,lang,heading in [(4,'kk','Жасау арқылы үйренемін.'),(5,'ru','Учусь, создавая.'),(6,'en','Learning by building.')]:
        page.locator(f'button[data-lang={lang}]').click(); check(f'TC{i:02}','Language '+lang,lambda:page.locator('h1').inner_text()==heading and page.locator('html').get_attribute('lang')==lang and page.locator(f'button[data-lang={lang}]').get_attribute('aria-pressed')=='true')
    check('TC07','All locale keys match and are populated',lambda:page.evaluate("Object.values(copy).every(x=>Object.keys(copy.en).every(k=>typeof x[k]==='string'&&x[k].length>0)&&Object.keys(x).length===Object.keys(copy.en).length)"))
    page.locator('button[data-lang=kk]').click(); check('TC08','Language writes preference to simulated storage',lambda:page.evaluate('window.savedLanguage')=='kk'); page.locator('button[data-lang=en]').click()
    check('TC09','Desktop fits viewport',lambda:page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    page.screenshot(path=str(OUT/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844}); check('TC10','Mobile fits viewport in all languages',lambda:all((page.locator(f'button[data-lang={l}]').click() is None and page.evaluate('document.documentElement.scrollWidth<=innerWidth')) for l in ['kk','ru','en']))
    page.screenshot(path=str(OUT/'mobile.png'),full_page=True)
    page.locator('#contactForm button').click(); check('TC11','Empty form validation',lambda:page.locator('#status').inner_text()=='Please enter a message.' and page.locator('#message').get_attribute('aria-invalid')=='true')
    page.locator('#message').fill('<script>alert(1)</script>'); page.locator('#contactForm button').click(); check('TC12','Valid draft no execution or network send',lambda:page.locator('#status').inner_text()=='Draft is ready. No message was sent.' and page.locator('#message').get_attribute('aria-invalid')=='false' and not errors)
    page.locator('button[data-lang=ru]').click(); check('TC13','Status is localized after switching',lambda:page.locator('#status').inner_text()=='Черновик готов. Сообщение не отправлено.')
    keyboard_page=browser.new_page(); load(keyboard_page); keyboard_page.keyboard.press('Tab'); check('TC14','Keyboard skip link focused',lambda:keyboard_page.evaluate('document.activeElement.className')=='skip')
    check('TC15','Label and semantic landmarks',lambda:page.locator('label[for=message]').count()==1 and page.locator('main').count()==1 and page.locator('nav').count()==1)
    check('TC16','No JavaScript errors',lambda:not errors)
    check('TC17','Public GitHub contact is visible',lambda:page.locator('#contactLink').is_visible() and page.locator('#contactLink').get_attribute('href')=='https://github.com/Esimkhan0505')
    context=browser.new_context(); p=context.new_page(); load(p,blocked=True); p.locator('button[data-lang=ru]').click(); check('TC18','Unavailable storage graceful fallback',lambda:p.locator('html').get_attribute('lang')=='ru'); browser.close()
(OUT/'results.json').write_text(json.dumps(results,indent=2),encoding='utf-8'); print(*results,sep='\n')
