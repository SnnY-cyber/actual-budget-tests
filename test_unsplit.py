import pytest
from playwright.sync_api import Page, expect

expect.set_options(timeout=20_000)


@pytest.mark.xfail(
    reason="https://github.com/actualbudget/actual/issues/10253",
    raises=AssertionError,
    strict=True,
)
def test_unsplit_keeps_the_amount(page: Page):
    # Use a new, empty budget that only exists in this test browser
    page.goto("http://localhost:5006/config-server")
    page.get_by_role("button", name="Don't use a server").click()
    page.get_by_role("button", name="Start budgeting").click()

    page.get_by_role("button", name="Add account").click()
    page.get_by_role("textbox", name="Name:").fill("Test")
    page.get_by_role("button", name="Create", exact=True).click()

    # Add a payment of 100.00
    page.get_by_role("button", name="Add New").click()
    page.get_by_test_id("new-transaction").get_by_test_id("debit").click()
    page.keyboard.type("100")
    page.keyboard.press("Tab")
    page.get_by_test_id("add-button").click()
    page.get_by_role("button", name="Cancel").click()

    # Split it and leave both new rows at 0.00
    rows = page.get_by_test_id("row")
    rows.first.get_by_test_id("category").click()
    page.get_by_text("Split Transaction").click()
    page.get_by_text("Amount left:").wait_for()
    page.keyboard.press("Escape")

    # Change my mind and merge it back
    rows.first.get_by_test_id("select").click()
    page.get_by_role("button", name="1 transaction").click()
    page.get_by_text("Unsplit 1 transaction").click()
    page.get_by_text("Amount left:").wait_for(state="hidden")

    # The original payment should be back
    expect(rows.get_by_test_id("debit")).to_have_text(["100.00"])
