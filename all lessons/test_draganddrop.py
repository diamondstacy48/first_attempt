def test_draganddrop(page):
    page.goto('https://zimaev.github.io/draganddrop/')
    page.drag_and_drop('#drag', '#drop')
