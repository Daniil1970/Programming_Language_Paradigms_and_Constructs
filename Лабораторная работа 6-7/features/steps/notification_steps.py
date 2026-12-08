from contextlib import redirect_stdout
from io import StringIO

from behave import given, then, when
from notifications import EmailNotification, SmsNotification, plain_text, urgent_text


@given('канал "{channel}" и приоритет "{priority}"')
def given_notification(context, channel, priority):
    channels = {"email": EmailNotification, "sms": SmsNotification}
    formats = {"обычный": plain_text, "срочный": urgent_text}
    context.notification = channels[channel](formats[priority])


@when('отправляю "{message}" получателю "{recipient}"')
def when_sent(context, message, recipient):
    with redirect_stdout(StringIO()) as output:
        context.notification.notify(recipient, message)
    context.result = output.getvalue().strip()


@then('получаю строку "{expected}"')
def then_check_output(context, expected):
    assert context.result == expected, context.result
