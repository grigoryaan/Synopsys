from abc import ABC, abstractmethod


class MessageSender(ABC):
    @abstractmethod
    def send(self, text: str) -> None:
        pass


class EmailSender(MessageSender):
    def send(self, text: str) -> None:
        print(f"[Email] Sent message: {text}")


class TelegramSender(MessageSender):
    def send(self, text: str) -> None:
        print(f"[Telegram] Sent message: {text}")


class Notification(ABC):
    def __init__(self, sender: MessageSender):
        self.sender = sender

    @abstractmethod
    def notify(self, message: str) -> None:
        pass


class UrgentNotification(Notification):
    def notify(self, message: str) -> None:
        self.sender.send(f"URGENT: {message}")


class RegularNotification(Notification):
    def notify(self, message: str) -> None:
        self.sender.send(f"Info: {message}")


if __name__ == "__main__":
    urgent_tg = UrgentNotification(TelegramSender())
    urgent_tg.notify("Database connection lost!")

    regular_email = RegularNotification(EmailSender())
    regular_email.notify("Daily backup completed.")
