import pytest
from playwright.sync_api import expect


def test_ajout_au_panier(logged_in):
    logged_in.add_to_cart("sauce-labs-backpack")
    expect(logged_in.cart_badge).to_have_text("1")


def test_tri_prix_croissant(logged_in):
    logged_in.sort_by("lohi")
    prix = logged_in.get_prices()
    assert prix == sorted(prix)


@pytest.mark.xfail(reason="BUG-001 : le tri par prix ne fonctionne pas pour problem_user", strict=True)
def test_tri_prix_croissant_problem_user(login_page, inventory_page):
    login_page.open()
    login_page.login("problem_user")
    inventory_page.sort_by("lohi")
    prix = inventory_page.get_prices()
    assert prix == sorted(prix)