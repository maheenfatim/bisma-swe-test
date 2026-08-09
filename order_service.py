class OrderService:

    def calculate_total(self, items):
        total = 0

        for item in items:
            total += item["price"]

        return total

    def calculate_discount(self, total, discount_percentage):
        if discount_percentage < 0 or discount_percentage > 100:
            raise ValueError("Invalid discount percentage")

        discount = total * discount_percentage / 100
        return discount

    def apply_discount(self, total, discount_percentage):
        discount = self.calculate_discount(total, discount_percentage)
        return total - discount
