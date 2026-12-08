from abc import ABC, abstractmethod


class EmailService:
    def send_email(self, address, subject, body):
        print(f"Email {address} [{subject}] {body}")


class EmailAdapter:
    def __init__(self, service):
        self.service = service

    def send(self, recipient, message):
        self.service.send_email(recipient, "Уведомление", message)


class SmsSender:
    def send(self, recipient, message):
        print(f"SMS {recipient} {message}")


def plain_text(message):
    return message


def urgent_text(message):
    return f"СРОЧНО! {message}"


class Notification(ABC):
    def __init__(self, formatter=plain_text):
        self.formatter = formatter

    @abstractmethod
    def create_sender(self):
        pass

    def notify(self, recipient, message):
        sender = self.create_sender()
        sender.send(recipient, self.formatter(message))


class EmailNotification(Notification):
    def create_sender(self):
        return EmailAdapter(EmailService())


class SmsNotification(Notification):
    def create_sender(self):
        return SmsSender()


if __name__ == "__main__":
    EmailNotification().notify("mail@example.org", "Отчёт готов")
    SmsNotification(urgent_text).notify("+70000000000", "Сбой")
