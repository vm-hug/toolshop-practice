import re

from pages.base_page import BasePage

# PROD loads the grid with "QUERY /products", BUGGY with "GET /products?...". Not /products/search.
PRODUCT_LIST = re.compile(r"/products(\?.*)?$")


class HomePage(BasePage):
    path = "/"

    def __init__(self, page):
        super().__init__(page)
        self.search_box = page.get_by_test_id("search-query")
        self.search_result_count = page.get_by_test_id("search-result-count")

        # B1.1: search_button, search_caption, search_completed, product_names
        self.search_button = page.get_by_test_id("search-submit")
        self.search_caption = page.get_by_test_id("search-caption")
        self.search_completed = page.get_by_test_id("search_completed")
        self.product_names = page.get_by_test_id("product-name")

        # B1.2: no_results
        self.no_results = page.get_by_test_id("no-results")

        # B1.7: sort_select, sorting_completed, product_prices
        self.sort_select = page.get_by_test_id("sort")
        self.sorting_completed = page.get_by_test_id("sorting_completed")
        self.product_prices = page.get_by_test_id("product-price")

        # Buổi 4: giá tối đa và điều hướng danh mục.
        self.price_slider_max = page.get_by_role("slider").nth(1)
        self.pagination_next = page.get_by_test_id("pagination-next")

    def open(self):
        """Chờ phản hồi tải danh sách ban đầu, kể cả rỗng hoặc lỗi."""
        with self.page.expect_response(
            lambda response: PRODUCT_LIST.search(response.url) is not None
        ):
            super().open()

        return self

    def search(self, keyword: str):
        self.search_box.fill(keyword)
        self.search_button.click()
        return self

    def sort_by(self, value: str):
        """value: name,asc | name,desc | price,asc | price,desc"""
        self.sort_select.select_option(value)
        return self

    def product_card(self, name: str):
        return self.product_names.filter(
            has_text=re.compile(rf"^\s*{re.escape(name)}\s*$")
        )

    def open_product(self, name: str):
        from pages.product_page import ProductPage

        self.product_card(name).first.click()
        return ProductPage(self.page)

    def prices(self) -> list[float]:
        return [
            float(price.replace("$", "").replace(",", "").strip())
            for price in self.product_prices.all_inner_texts()
        ]
