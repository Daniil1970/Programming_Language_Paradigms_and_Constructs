import json

from behave import given, then, when
from sort_by_abs import sort_by_abs


@given("список чисел {numbers}")
def given_numbers(context, numbers):
    context.numbers = json.loads(numbers)


@when("сортирую числа по убыванию модуля")
def when_sorted(context):
    context.result = sort_by_abs(context.numbers)


@then("получаю список {expected}")
def then_check_result(context, expected):
    assert context.result == json.loads(expected), context.result
