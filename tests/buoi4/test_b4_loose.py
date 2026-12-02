"""The seven B4.4 checks. Run the same assertions on PROD and BUGGY."""
import re

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.login_page import LoginPage


CART_ITEM = "Combination Pliers"


@pytest.mark.regression
@pytest.mark.ui
def test_b4_a_add_to_cart_shows_a_toast(page):
    """Goal: verify add-to-cart feedback.
    Precondition: the product is available.
    Expected: the toast confirms the product was added."""
    product = HomePage(page).open().open_product(CART_ITEM)
    product.add_to_cart()
    expect(product.toast.first).to_have_text("Product added to shopping cart.")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_b_cart_has_a_total(page):
    """Goal: verify the line and cart totals.
    Precondition: two units of an available product are added to an empty cart.
    Expected: the line total equals unit price times quantity, and matches the cart total."""
    quantity = 2
    product = HomePage(page).open().open_product(CART_ITEM)
    unit_price = product.price()
    product.add_to_cart(quantity=quantity)
    expect(product.cart_quantity).to_have_text(str(quantity))

    cart = product.go_to_cart()
    expect(cart.product_titles).to_have_text([CART_ITEM])
    expect(cart.quantities.first).to_have_value(str(quantity))
    expect(cart.line_prices).to_have_count(1)
    line_total, = cart.line_totals()
    assert line_total == pytest.approx(unit_price * quantity)
    assert cart.total_value() == pytest.approx(line_total)


@pytest.mark.regression
@pytest.mark.ui
def test_b4_c_search_without_results_counts_zero(page):
    """Goal: verify the empty search state.
    Precondition: the query matches no products.
    Expected: the grid is empty and the page displays the no-products message."""
    home = HomePage(page).open().search("zzz-no-such-tool")
    expect(home.product_names).to_have_count(0)
    expect(home.no_results).to_have_text("There are no products found.")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_d_login_empty_form_stays_on_login(page):
    """Goal: verify required fields on the login form.
    Precondition: email and password are blank.
    Expected: both fields show a required message and the page stays on login."""
    login = LoginPage(page).open()
    login.submit_button.click()
    expect(page).to_have_url(re.compile(r"/auth/login$"))
    expect(login.email_error).to_have_text("Email is required")
    expect(login.password_error).to_have_text("Password is required")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_e_header_has_contact_and_search(page):
    """Goal: verify the names of the homepage controls.
    Precondition: the homepage is open.
    Expected: the link reads Contact and the button reads Search."""
    home = HomePage(page).open()
    expect(home.nav_contact).to_be_visible()
    expect(home.search_button).to_be_visible()
    expect(home.nav_contact).to_have_text("Contact")
    expect(home.search_button).to_have_text("Search")


@pytest.mark.regression
@pytest.mark.ui
def test_b4_f_home_lists_products(page, api):
    """Goal: verify the catalogue has the next-page control specified by the exercise.
    Precondition: the first catalogue page has loaded.
    Expected: pagination-next is visible if the API reports more than one page."""
    catalogue = api.get("/products", params={"page": 1})
    assert catalogue.status == 200, catalogue.text()
    metadata = catalogue.json()

    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    total, page_size = metadata["total"], metadata["per_page"]
    if total > page_size:
        expect(
            home.pagination_next,
            f"Expected pagination-next for {total} products with {page_size} per page",
        ).to_be_visible()


@pytest.mark.regression
@pytest.mark.api
def test_b4_g_search_api_finds_wrench(api):
    """Goal: verify API search relevance.
    Precondition: the catalogue contains products named wrench.
    Expected: the search returns results and each name contains wrench."""
    query = "wrench"
    response = api.get("/products/search", params={"q": query})
    assert response.status == 200, response.text()
    results = response.json()["data"]
    assert results, f"No results for {query!r}"
    unrelated = [item["name"] for item in results if query not in item["name"].casefold()]
    assert not unrelated, f"Search for {query!r} returned unrelated products: {unrelated}"
