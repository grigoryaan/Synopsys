from abc import ABC, abstractmethod


class StoreObserver(ABC):
    @abstractmethod
    def update(self, product_name: str, quantity: int) -> None:
        pass


class CustomerEmailAlert(StoreObserver):
    def __init__(self, email: str):
        self.email = email

    def update(self, product_name: str, quantity: int) -> None:
        if quantity > 0:
            print(f"[Email -> {self.email}] Good news! '{product_name}' is back in stock ({quantity} left).")


class WarehouseDashboard(StoreObserver):
    def update(self, product_name: str, quantity: int) -> None:
        print(f"[Dashboard] Inventory updated: {product_name} = {quantity} units.")


class Product:
    def __init__(self, name: str, quantity: int = 0):
        self.name = name
        self._quantity = quantity
        self._observers: list[StoreObserver] = []

    def attach(self, observer: StoreObserver) -> None:
        self._observers.append(observer)

    def detach(self, observer: StoreObserver) -> None:
        self._observers.remove(observer)

    def restock(self, amount: int) -> None:
        self._quantity += amount
        print(f"\n--- Restocked '{self.name}' (+{amount} units) ---")
        for observer in self._observers:
            observer.update(self.name, self._quantity)


if __name__ == "__main__":
    laptop = Product("MacBook Pro", quantity=0)

    laptop.attach(CustomerEmailAlert("alex@example.com"))
    laptop.attach(WarehouseDashboard())

    laptop.restock(15)
