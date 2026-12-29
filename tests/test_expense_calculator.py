"""Browser regression tests for the rupee expense calculator.

From the repository root, run
    python -m pip install pytest playwright
    python -m playwright install chromium
    python -m pytest -q tests/test_expense_calculator.py
"""

import os
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    # Use an isolated origin and storage for each test. No development server required.
    app = Path(__file__).resolve().parents[1] / "index.html"
    page = browser.new_page(viewport={"width": 1150, "height": 850})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("https://app.test/", lambda route: route.fulfill(path=app))
    page.goto("https://app.test/")
    yield page
    page.close()
    assert not errors, errors


def test_mobile_widths_keyboard_validation_and_reset(page):
    p = page
    for w in [320, 375, 1280]:
        p.set_viewport_size({"width": w, "height": 750})
        assert p.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
        p.click("label[for=food]")
        assert p.evaluate("document.activeElement.id") == "food"
        p.fill("#food", "123456.70")
        p.fill("#travel", "10.05")
        p.press("#travel", "Enter")
        assert p.inner_text("#result") == "Total: ₹1,23,466.75"
        p.fill("#travel", "-1")
        p.click("[type=submit]")
        assert p.locator("#travel:invalid").count() == 1
        p.click("[type=reset]")
        assert p.inner_text("#result") == "Total: ₹0"


def test_single_amount_and_stale_totals(page):
    page.fill("#travel", "0.20")
    page.click("[type=submit]")
    assert page.inner_text("#result") == "Total: ₹0.2"
    page.fill("#food", "0.10")
    assert "Calculate" in page.inner_text("#result")
    page.press("#food", "Enter")
    assert page.inner_text("#result") == "Total: ₹0.3"
    page.fill("#travel", "0.001")
    assert page.locator("#travel:invalid").count() == 1
    page.click("[type=reset]")
    assert not page.input_value("#travel")
    assert not page.input_value("#food")


def test_budget_comparison_uses_paise_and_zero_is_a_real_limit(page):
    page.fill("#food", "0.1")
    page.fill("#travel", "0.2")
    for budget, suffix in [
        ("0.30", "On budget"),
        ("0", "Over budget: ₹0.3"),
        ("30.35", "Remaining: ₹30.05"),
    ]:
        page.fill("#budget", budget)
        page.press("#budget", "Enter")
        assert page.inner_text("#result") == "Total: ₹0.3 · " + suffix
    page.click("[type=reset]")
    assert page.input_value("#budget") == ""
    assert page.inner_text("#result") == "Total: ₹0"


def test_bill_split_assigns_remainders_and_preserves_budget(page):
    page.fill("#food", "99.8")
    page.fill("#travel", "0.2")
    page.fill("#budget", "110")
    for count, split in [("3", "1 × ₹33.34 + 2 × ₹33.33"), ("4", "4 × ₹25")]:
        page.fill("#people", count)
        page.press("#people", "Enter")
        assert (
            page.inner_text("#result")
            == "Total: ₹100 · Remaining: ₹10 · Split: " + split
        )
    page.fill("#food", "0.01")
    page.fill("#travel", "")
    page.fill("#budget", "")
    page.click("[type=submit]")
    assert page.inner_text("#result") == "Total: ₹0.01 · Split: 1 × ₹0.01 + 3 × ₹0"
    for count in ["0", "1.5", "-1"]:
        page.fill("#people", count)
        page.click("[type=submit]")
        assert page.locator("#people:invalid").count() == 1
        assert "Split" not in page.inner_text("#result")
    page.click("[type=reset]")
    assert page.input_value("#people") == ""
    assert page.inner_text("#result") == "Total: ₹0"
