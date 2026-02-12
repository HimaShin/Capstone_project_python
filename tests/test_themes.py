from pages.themes_page import ThemesPage

def test_theme_search(driver):

    page = ThemesPage(driver)

    # open theme search directly
    page.open_theme_search("astra")

    # verify theme results
    assert page.result_found()
