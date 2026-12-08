from pathlib import Path
from playwright.sync_api import sync_playwright
import base64
import json
root=Path(__file__).resolve().parent
out=root/"browser-review"
out.mkdir(exist_ok=True)
def capture(page,name):
    assert page.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth+2")
    path=out/(name+".jpg")
    page.screenshot(path=str(path),type="jpeg",quality=82,full_page=True)
    encoded=base64.b64encode(path.read_bytes()).decode()
    for i in range(0,len(encoded),6000): print(f"PREVIEW_B64 {name} {i} {encoded[i:i+6000]}")
with sync_playwright() as p:
    browser=p.chromium.launch()
    page=browser.new_page(viewport={"width":1440,"height":900})
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.route("http**/*",lambda route:route.abort())
    page.goto((root/"results/cardiovascular.html").as_uri())
    audit=json.loads((root/"results/summary.json").read_text())
    assert int(page.locator("#n").inner_text().replace(",",""))==audit["base_rows"]
    capture(page,"measurements")
    page.locator("#f0").select_option("2")
    assert 0<int(page.locator("#n").inner_text().replace(",",""))<audit["base_rows"]
    page.locator("#tab-compare").click()
    page.locator("#group").select_option("3")
    assert page.locator("#groups tr").count()==4
    assert page.locator("#stratified tbody tr").count()==4
    assert page.locator("#stratified tbody tr").first.locator("td").count()==5
    assert page.locator("#comparison-bars .comp-row").count()==4
    capture(page,"comparison")
    page.locator("#tab-quality").click()
    assert "matched ids" in page.locator("#audit").inner_text()
    capture(page,"quality")
    page.locator("#reset").click()
    assert int(page.locator("#n").inner_text().replace(",",""))==audit["base_rows"]
    page.set_viewport_size({"width":390,"height":844})
    page.locator("#filter-panel summary").click()
    assert not page.locator("#filter-panel").evaluate("(el)=>el.open")
    page.locator("#tab-profile").click()
    capture(page,"mobile")
    assert not errors,errors
    browser.close()
print("BROWSER_CHECK passed offline filters, grouping, reset, desktop and mobile")
