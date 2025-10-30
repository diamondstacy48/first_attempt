def test_select(page):
    page.goto('https://zimaev.github.io/select/')
    page.select_option('#floatingSelect', value="2")  # по значению value page.select_option('#floatingSelect',
    page.select_option('#floatingSelect', index=0)  # по индексу (от 0, 0 это первый)
    page.select_option('#floatingSelect', label="У меня лапки")  # по тексту label


def test_select_multiple(page):
    page.goto('https://zimaev.github.io/select/')
    page.select_option('#skills', value=["playwright", "python"])  # массив опций
