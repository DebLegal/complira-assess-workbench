"""Run against npm run dev using an unrestricted Chromium environment. Optional Python playwright."""
import os
from playwright.sync_api import sync_playwright, expect
BASE=os.environ.get('TEST_URL','http://127.0.0.1:3000')
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    for width in (1440,390):
        page=browser.new_page(viewport={'width':width,'height':900})
        errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(BASE);expect(page.get_by_role('heading',name='Assessment command centre')).to_be_visible()
        expect(page.get_by_text('46.3/100')).to_be_visible()
        for route in ['Engagement scope','Data register','Website evidence','Evidence library','Assessment matrix','Gaps & roadmap','Review & reports']:
            page.get_by_role('navigation').get_by_text(route,exact=True).click();expect(page.locator('h1')).to_be_visible()
        page.get_by_role('navigation').get_by_text('Website evidence',exact=True).click();page.get_by_role('button',name='Run sample capture').click();expect(page.get_by_text('SYNTHETIC SNAPSHOT EXERCISE.',exact=False)).to_be_visible()
        page.get_by_role('button',name='Link evidence').first.click();expect(page.get_by_role('dialog')).to_be_visible();page.get_by_role('button',name='Save',exact=True).click();expect(page.get_by_role('dialog')).to_have_count(0)
        page.get_by_role('navigation').get_by_text('Assessment matrix',exact=True).click();page.get_by_label('Search requirements').fill('V01');page.get_by_role('button',name='Apply').click();expect(page.get_by_text('Valid processor contract',exact=False).first).to_be_visible()
        page.get_by_role('navigation').get_by_text('Review & reports',exact=True).click()
        with page.expect_download() as d:page.get_by_role('button',name='Control matrix CSV').click()
        assert d.value.suggested_filename.endswith('.csv')
        page.get_by_role('button',name='Save summary snapshot').click();page.reload();expect(page.get_by_role('heading',name='Assessment snapshots')).to_be_visible()
        assert not errors,errors
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'page overflow at {width}'
        page.close()
    browser.close()
