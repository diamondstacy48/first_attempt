def test_auth(page):
    page.goto("https://zimaev.github.io/text_input/")
    page.get_by_label("Email address").fill("abcdefg@fhf.ru")
    page.get_by_placeholder("Username").fill("nastyakotik")
    page.get_by_role("textbox", name="Password").fill("1234567qwerty")
    page.get_by_text("Check me out", exact=True).click()
    page.get_by_role("button", name="Submit").click()
