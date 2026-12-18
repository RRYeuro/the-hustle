from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    print(pg.evaluate("()=>Object.keys(Object.assign({},ART,ART2)).sort().join(' ')"));b.close()
