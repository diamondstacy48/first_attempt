from playwright.sync_api import expect


def test_new_tab(page):
    page.goto("https://demo.playwright.dev/todomvc/#/")
    expect(page).to_have_url("https://demo.playwright.dev/todomvc/#/")
    page.pause()
    input_field = page.get_by_placeholder('What needs to be done?')
    expect(input_field).to_be_empty()
    input_field.fill("текст задачи")
    input_field.press('Enter')
    input_field.fill("Добавить в резюме, что умею автоматизировать")
    input_field.press('Enter')
    to_do_item = page.get_by_test_id('todo-item')
    expect(to_do_item).to_have_count(2)
    to_do_item.get_by_role('checkbox').nth(0).click()
    expect(to_do_item.nth(0)).to_have_class("completed")


def test_new_taby(page):
    page.goto("https://demo.playwright.dev/todomvc/#/")
    expect(page).to_have_url("https://demo.playwright.dev/todomvc/#/")
    input_field = page.get_by_placeholder('What needs to be done?')
    expect(input_field).to_be_empty()
    input_field.fill("текст задачи")
    input_field.press('Enter')
    to_do_item = page.get_by_test_id('todo-item')
    expect(to_do_item, "Колличество задач не равно двум").to_have_count(2)
