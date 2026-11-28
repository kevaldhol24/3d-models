import sys, asyncio, json
from playwright.async_api import async_playwright
views=json.loads(sys.argv[2])
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        pg = await b.new_page(viewport={'width':1100,'height':650})
        pg.on('pageerror', lambda e: print('pageerror:', e))
        pg.on('console', lambda m: print('console:', m.text[:300]) if (m.type=='error' or m.text.startswith('pts')) else None)
        await pg.goto('http://localhost:8768/test.html'); await pg.wait_for_function('window.__ready && window.__ready()', timeout=180000)
        print(await pg.evaluate('window.__dbg()'))
        for name, js, hold in views:
            await pg.evaluate(js)
            if hold: await pg.keyboard.down('KeyW')
            await pg.wait_for_timeout(int(hold) if isinstance(hold,int) and hold>1 else 2500)
            await pg.screenshot(path=f'{sys.argv[1]}_{name}.png')
        await b.close()
asyncio.run(main())
