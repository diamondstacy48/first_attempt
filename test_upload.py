def test_upload(page):
    page.goto('https://zimaev.github.io/upload/')
    page.set_input_files("#formFile", "hello.txt")
    page.locator("#file-submit").click()


def test_select_multiple(page):
    page.goto('https://zimaev.github.io/upload/')
    page.on("filechooser", lambda file_chooser: file_chooser.set_files("hello.txt"))   # использовать filechooser
    page.locator("#formFile").click()



# os.path.abspath(pathlib.Path('rut_project', 'file.pdf')) путь до файла
