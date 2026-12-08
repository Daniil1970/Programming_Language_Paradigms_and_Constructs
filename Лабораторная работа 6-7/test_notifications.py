import unittest
from unittest.mock import Mock

from notifications import (
    EmailAdapter,
    EmailNotification,
    EmailService,
    SmsNotification,
    SmsSender,
    plain_text,
    urgent_text,
)


class NotificationTests(unittest.TestCase):
    def test_email_factory_creates_adapter(self):
        self.assertIsInstance(EmailNotification().create_sender(), EmailAdapter)

    def test_sms_factory_creates_sms_sender(self):
        self.assertIsInstance(SmsNotification().create_sender(), SmsSender)

    def test_message_strategies(self):
        self.assertEqual(plain_text("Сбой"), "Сбой")
        self.assertEqual(urgent_text("Сбой"), "СРОЧНО! Сбой")

    def test_email_adapter_calls_legacy_service(self):
        service = Mock(spec=EmailService)
        adapter = EmailAdapter(service)

        adapter.send("mail@example.org", "Отчёт готов")

        service.send_email.assert_called_once_with(
            "mail@example.org", "Уведомление", "Отчёт готов"
        )
