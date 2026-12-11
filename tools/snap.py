import sys,asyncio,os
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    ts=sys.argv[1:]
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":1920,"height":1080})
        errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("file://"+os.path.abspath("index.html"));await pg.wait_for_timeout(1500)
        ims=[]
        for t in ts:
            await pg.evaluate(f"setTime({t})");await pg.screenshot(path="snap.jpg",type="jpeg",quality=80)
            ims.append(Image.open("snap.jpg").resize((960,540)).copy())
        print(errs[:5]); print(await pg.evaluate("TOTAL"))
        await b.close()
    rows=(len(ims)+1)//2; G=Image.new("RGB",(1920,540*rows))
    for i,im in enumerate(ims): G.paste(im,((i%2)*960,(i//2)*540))
    G.save("grid.jpg",quality=82)
asyncio.run(main())
