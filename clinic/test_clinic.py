"""B4.1. Verify the clinic with three runs of pytest clinic -q -n 2."""

import pytest
from playwright.sync_api import expect

from conftest import new_email, register_user, strong_password
from pages.home_page import PRODUCT_LIST, HomePage


# Patient 1 - "it passes when I debug it step by step"
def test_patient1_search_hammer(page):
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    home.search("hammer")
    expect(home.search_completed).to_be_visible()
    names = home.product_names.all_inner_texts()
    assert names and all("hammer" in n.lower() for n in names), names


# Patient 2 - "I added a sleep and now it works on my laptop"
def test_patient2_sort_price_desc(page):
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    with page.expect_response(
        lambda response: PRODUCT_LIST.search(response.url) is not None
    ) as sorted_products:
        home.sort_by("price,desc")

    response = sorted_products.value
    assert response.ok, f"Sorting returned HTTP {response.status}"
    expect(home.sorting_completed).to_be_visible()
    prices = home.prices()
    assert prices and prices == sorted(prices, reverse=True), prices


# Patient 3 - "green in the full run, red when I run it alone or in CI"
@pytest.fixture
def clinic_cart_id(api):
    response = api.post("/carts")
    assert response.status == 201, response.text()
    return response.json()["id"]


def test_patient3_a_create_cart(clinic_cart_id):
    assert clinic_cart_id


def test_patient3_b_add_product_to_its_own_cart(api, clinic_cart_id):
    products = api.get("/products", params={"page": 1})
    assert products.status == 200, products.text()

    product = products.json()["data"][0]
    response = api.post(
        f"/carts/{clinic_cart_id}",
        data={"product_id": product["id"], "quantity": 1},
    )
    assert response.ok, response.text()


# Patient 4 - "it was green yesterday"
def test_patient4_register_clinic_user(api):
    response = register_user(api, new_email(), strong_password())
    assert response.status == 201, response.text()


# Patient 5 - "red on CI, green on my machine, sometimes red on my machine too"
def test_patient5_price_slider_max_20(page):
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    slider = home.price_slider_max

    for _ in range(4):
        with page.expect_response(
            lambda response: PRODUCT_LIST.search(response.url) is not None
        ) as response_info:
            slider.press("PageDown")

        response = response_info.value
        assert response.ok, response.status
        expected_names = [product["name"] for product in response.json()["data"]]
        expect(home.product_names).to_have_text(expected_names)

    expect(slider).to_have_attribute("aria-valuenow", "20")
    prices = home.prices()
    assert prices and all(price <= 20 for price in prices), prices
