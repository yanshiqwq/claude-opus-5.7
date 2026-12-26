"""Run from the repo root with Python Playwright and Chromium installed.

    python -m playwright install chromium
    python tests/playground.py
"""

import os
from pathlib import Path

from playwright.sync_api import sync_playwright


def exercise(page):
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(Path("docs/index.html").resolve().as_uri())
    click = page.click
    messages = page.locator("#messages")

    def send(text):
        page.fill("#prompt", text)
        click("#send")

    def account(selector):
        if page.is_visible("#toggle"):
            click("#toggle")
        click("#profileUsage")
        click(selector)

    for width in (320, 360, 390, 520, 521, 769, 1280):
        page.set_viewport_size({"width": width, "height": 740})
        right = 0
        for selector in ("#agent", "#effort", "#modelBtn", "#send"):
            rect = page.locator(selector).bounding_box()
            assert right <= rect["x"] < rect["x"] + rect["width"] <= width, (width, selector, rect, right)
            right = rect["x"] + rect["width"]

    page.set_viewport_size({"width": 360, "height": 740})
    click("#modelBtn")
    click("text=Haiku 5.7")
    send("hi")
    click('[title="Bad response"]')
    click("text=Refusal was too brief")
    click('[title="Retry"]')
    click('[aria-label="Previous version"]')
    assert page.locator('[title="Bad response"].active').count() == 1
    click('[aria-label="Next version"]')
    page.reload()
    assert "2 / 2" in messages.inner_text()
    assert page.locator(".msg-user").count() == 1

    account("#memory")
    page.fill("#options input", "<img src=x>")
    click('#options button:has-text("Add")')
    assert not page.locator("#options img").count()
    page.keyboard.press("Escape")
    click("#agent")
    assert page.get_attribute("#prompt", "placeholder") == "What should we decline together?"
    send("work")
    page.wait_for_selector(".report:has-text('Approved')", timeout=10000)
    click("#agent")
    assert "me to decline" in page.get_attribute("#prompt", "placeholder")
    send("3")
    send("4")
    assert page.is_visible("#suspension")
    click("#banReset")
    page.locator("summary").first.click()
    click("text=View original messages")
    page.wait_for_selector("text=You · hi")

    account("#plans")
    click("text=Free ·")
    send("5")
    send("over quota")
    assert page.is_visible("#usagePanel")
    click("#usageClose")
    account("#plans")
    click("text=Max 20x ·")
    click("#modelBtn")
    click("text=Auto")
    page.select_option("#effort", "none")
    send("auto")
    assert "Auto → Opus 5.7 Fast" in messages.text_content()
    click("#modelBtn")
    click("text=Opus 5.7 Max")
    send("max")
    assert page.is_visible("#suspension")
    click("#banReset")

    page.set_viewport_size({"width": 1280, "height": 850})
    click("#agent")
    account("#accountUsage")
    click("#usageClose")
    send("stop")
    click("#send")
    assert not page.is_visible("#suspension")
    assert "Thinking stopped." in messages.text_content()
    send("reload")
    page.reload()
    assert "interrupted by reload" in messages.text_content()
    assert not errors, errors


if __name__ == "__main__":
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        exercise(browser.new_page(has_touch=True))
        browser.close()
