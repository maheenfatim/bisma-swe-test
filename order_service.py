class OrderService:

    def calculate_total(self, items):
        total = 0

        for item in items:
            total += item["price"]

        return total

    def apply_discount(self, total, discount):
        if discount < 0 or discount > 100:
            raise ValueError("Invalid discount")

        # BUG: discount is added instead of subtracted
        return total + (total * discount / 100)