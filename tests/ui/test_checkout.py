def test_paiement_complet(logged_in, checkout_page):
    logged_in.add_to_cart("sauce-labs-backpack")
    logged_in.open_cart()
    checkout_page.start()
    checkout_page.fill_info("Saad", "Chatiou", "20000")
    checkout_page.continue_()
    checkout_page.finish()
    checkout_page.expect_confirmation()


def test_code_postal_manquant(logged_in, checkout_page):
    logged_in.add_to_cart("sauce-labs-backpack")
    logged_in.open_cart()
    checkout_page.start()
    checkout_page.fill_info("Saad", "Chatiou", "")
    checkout_page.continue_()
    checkout_page.expect_error("Postal Code is required")