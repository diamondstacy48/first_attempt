def test_alert(page):
    page.goto('https://zimaev.github.io/dialog/')
    page.on("dialog", lambda dialog: dialog.accept())
    page.get_by_text("Диалог Confirmation").click()


def test_dialogs(page):
    page.goto("https://zimaev.github.io/dialog/")
    page.on("dialog", lambda dialog: dialog.dismiss())
    page.get_by_text("Диалог Confirmation").click()


def test_dialog(page):
    page.goto("https://zimaev.github.io/dialog/")
    page.on("dialog", lambda dialog: dialog.accept())
    page.on("dialog", lambda dialog: print(dialog.message))
    page.get_by_role("button", name="Диалог Confirmation").click()


# dialog.accept() - закрыть диалоговое окно нажав кнопку «OK»
# ialog.default_value - возвращает значение подсказки по умолчанию, в случае если тип диалога prompt
# dialog.dismiss() - закрыть диалоговое окно нажав кнопку «Отмена/Cancel»
# dialog.message - возвращает сообщение отображаемое в диалоговом окне.
# dialog.type - возвращает тип диалогового окна
