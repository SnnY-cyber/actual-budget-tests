import pytest
from playwright.sync_api import Page, expect

expect.set_options(timeout=20_000)


@pytest.mark.xfail(
    reason="https://github.com/actualbudget/actual/issues/10240",
    raises=AssertionError,
    strict=True,
)
def test_payment_and_deposit_round_the_same(page: Page):
    # Use a new, empty budget that only exists in this test browser
    page.goto("http://localhost:5006/config-server")
    page.get_by_role("button", name="Don't use a server").click()
    page.get_by_role("button", name="Start budgeting").click()

    page.get_by_role("button", name="Add account").click()
    page.get_by_role("textbox", name="Name:").fill("Test")
    page.get_by_role("button", name="Create", exact=True).click()

    # Enter the same calculation as a payment and then as a deposit
    page.get_by_role("button", name="Add New").click()
    new_row = page.get_by_test_id("new-transaction")
    for field in ["debit", "credit"]:
        new_row.get_by_test_id(field).click()
        page.keyboard.type("25.50/4")
        page.keyboard.press("Tab")
        expect(new_row.get_by_test_id(field)).to_contain_text("6.3")
        page.get_by_test_id("add-button").click()
        expect(new_row.get_by_test_id("debit")).to_have_text("0.00")

    # They should cancel each other out
    expect(page.get_by_test_id("account-balance")).to_have_text("0.00")
