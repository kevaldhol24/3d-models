import asyncio
from playwright.async_api import async_playwright
JS = """(() => { const out = {}; const sc = window.__scene; const crank = sc.getObjectByName('crank'); const bike = crank.parent;
 out.crankType = crank.type; out.children = crank.children.map(c => [c.type, c.name, c.position.toArray(), c.scale.toArray()]);
 out.crankPos = crank.position.toArray(); out.crankScale = crank.scale.toArray(); out.bikeChildren = bike.children.map(c=>c.name);
 const m = crank.isMesh ? crank : crank.children.find(c=>c.isMesh); const a = m.geometry.attributes.position; out.attr = [a.itemSize, a.normalized, a.array.constructor.name, a.count, a.isInterleavedBufferAttribute||false];
 const bb = new window.__THREE.Box3(); out.local = (m.geometry.computeBoundingBox(), [m.geometry.boundingBox.min.toArray(), m.geometry.boundingBox.max.toArray()]);
 return out; })()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        pg = await b.new_page(); await pg.goto('http://localhost:8768/test.html'); await pg.wait_for_function('window.__ready && window.__ready()', timeout=180000)
        print(await pg.evaluate(JS)); await b.close()
asyncio.run(main())
