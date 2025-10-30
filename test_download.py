import os


def test_download(page):
    page.goto("https://demoqa.com/upload-download", wait_until="commit")
    with page.expect_download() as dl_info:
        page.locator("#downloadButton").click()
    download = dl_info.value
    file_name = download.suggested_filename
    destination_folder = './my_downloads/'
    os.makedirs(destination_folder, exist_ok=True)
    file_path = os.path.join(destination_folder, file_name)
    download.save_as(file_path)


# download.cancel() - отменяет загрузку
# download.delete() - удаляет загруженный файл
# download.failure() - возвращает ошибку загрузки, если таковая имеется.
# download.page - возвращает объект страницы, к которой принадлежит загрузка.
# download.path() - возвращает путь к загруженному файлу
# download.save_as(path) - скопирует загруженный файл по указанному пути
# download.suggested_filename - возвращает имя файла
# download.url - возвращает загруженный URL-адрес

def test_download_message(page):
    page.goto('https://zimaev.github.io/table/')
    row = page.locator("tr")
    print(row.all_inner_texts())
