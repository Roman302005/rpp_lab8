import os

DISCOUNT_FROM = 5000
DISCOUNT_PERCENT = 5


def final_price(amount: int) -> int:
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть больше нуля")
    if amount >= DISCOUNT_FROM:
        return amount * (100 - DISCOUNT_PERCENT) // 100
    return amount
