from abc import ABC, abstractmethod
from typing import Optional


class Handler(ABC):
    def __init__(self, next_handler: Optional["Handler"] = None):
        self._next = next_handler

    def set_next(self, handler: "Handler") -> "Handler":
        self._next = handler
        return handler

    @abstractmethod
    def handle(self, request: dict) -> None:
        if self._next:
            self._next.handle(request)


class AuthHandler(Handler):
    def handle(self, request: dict) -> None:
        if not request.get("is_authenticated"):
            print("Error 401: User is not authenticated.")
            return
        print("Step 1: Authentication passed.")
        super().handle(request)


class RoleHandler(Handler):
    def handle(self, request: dict) -> None:
        if request.get("role") != "admin":
            print("Error 403: Admin privileges required.")
            return
        print("Step 2: Authorization passed.")
        super().handle(request)


class ControllerHandler(Handler):
    def handle(self, request: dict) -> None:
        print(f"Step 3: Action '{request.get('action')}' executed successfully!")


if __name__ == "__main__":
    auth = AuthHandler()
    auth.set_next(RoleHandler()).set_next(ControllerHandler())

    print("--- Test 1: Regular User ---")
    auth.handle({"is_authenticated": True, "role": "user", "action": "delete_db"})

    print("\n--- Test 2: Admin User ---")
    auth.handle({"is_authenticated": True, "role": "admin", "action": "delete_db"})
