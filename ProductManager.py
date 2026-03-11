class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, name, price):
        self.products.append({"name": name, "price": price})
        print(f"Product '{name}' added.")

    def list_products(self):
        if not self.products:
            print("No products available.")
        for product in self.products:
            print(f"{product['name']} - ${product['price']}")
# Calculates the discounted price given an original price and discount percentage   
#ruuning one more example
    def calculateDiscount(self, price, discount):
        return price - (price * discount / 100)