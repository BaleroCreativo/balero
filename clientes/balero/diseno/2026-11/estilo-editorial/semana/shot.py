import sys,os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files','--no-sandbox'])
    for nm in sys.argv[1:]:
        pg=b.new_page(viewport={'width':1080,'height':1440}); pg.goto(f'file://{os.getcwd()}/{nm}.html'); pg.wait_for_timeout(600)
        os.makedirs(nm,exist_ok=True)
        for i,s in enumerate(pg.query_selector_all('.s')): s.screenshot(path=f'{nm}/slide-{i+1}.png')
        print(nm,'ok')
    b.close()
