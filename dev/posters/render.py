# python3 dev/posters/render.py v232  -> dev/posters/v232.jpg (needs the local server on 8765)
import sys;from playwright.sync_api import sync_playwright
from PIL import Image
v=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350});g.goto(f'http://127.0.0.1:8765/dev/posters/{v}.html');g.wait_for_timeout(900);g.screenshot(path='/tmp/p.png');b.close()
Image.open('/tmp/p.png').convert('RGB').save(f'dev/posters/{v}.jpg',quality=92)
