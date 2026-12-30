from playwright.sync_api import Page, expect

expect.set_options(timeout=20_000)


def test_login_page_opens(page: Page):
    page.goto("http://localhost:5006")
    expect(page.get_by_role("button", name="Sign in")).to_be_visible()


def test_wrong_password_shows_error(page: Page):
    page.goto("http://localhost:5006")
    page.get_by_role("textbox", name="Password").fill("wrong-password")
    page.get_by_role("button", name="Sign in").click()
    expect(page.get_by_text("Invalid password")).to_be_visible()
