class OrderService:

    def calculate_total(self, items):
        if not isinstance(items, list) or not all(isinstance(item, dict) and 'price' in item for item in items):
            raise ValueError("Invalid items format. Expected a list of dictionaries with 'price' key.")
        total = 0

        for item in items:
            total += item["price"]

        return total

    def calculate_discount(self, total, discount_percentage):
        if discount_percentage < 0 or discount_percentage > 100:
            raise ValueError("Invalid discount percentage")

        discount = total * (discount_percentage / 100)
        return discount

    def apply_discount(self, total, discount_percentage):
        discount = self.calculate_discount(total, discount_percentage)
        return total - discount
