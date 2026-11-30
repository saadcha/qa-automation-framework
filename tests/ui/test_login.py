def test_connexion_valide(login_page, inventory_page):
    login_page.open()
    login_page.login("standard_user")
    inventory_page.expect_loaded()


def test_mauvais_mot_de_passe(login_page):
    login_page.open()
    login_page.login("standard_user", "faux")
    login_page.expect_error("Username and password do not match")


def test_champs_vides(login_page):
    login_page.open()
    login_page.login_button.click()
    login_page.expect_error("Username is required")


def test_utilisateur_verrouille(login_page):
    login_page.open()
    login_page.login("locked_out_user")
    login_page.expect_error("this user has been locked out")