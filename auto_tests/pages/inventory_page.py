from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.inventory_container = "#inventory_container, .inventory_list"

    def is_displayed(self) -> bool:
        try:
            # wait briefly for inventory container
            self.page.wait_for_selector(self.inventory_container, timeout=3000)
            return "/inventory.html" in self.page.url
        except Exception:
            return False

    def get_products_count(self) -> int:
        try:
            items = self.page.query_selector_all(".inventory_item")
            return len(items)
        except Exception:
            return 0

