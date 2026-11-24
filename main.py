import argparse
import logging
from datetime import datetime


# Запись ошибок в файл errors.log
def log_error(error_type, message):
    with open("errors.log", "a", encoding="utf-8") as file:
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{date}] {error_type}: {message}\n")


def main():
    parser = argparse.ArgumentParser(
        description="Программа для расчёта стоимости покупки"
    )

    # Позиционные аргументы
    parser.add_argument("name", help="Название товара")
    parser.add_argument("price", help="Цена товара")

    # Дополнительные аргументы
    parser.add_argument(
        "--quantity",
        default="1",
        help="Количество товара (по умолчанию 1)"
    )

    parser.add_argument(
        "--discount",
        default=None,
        help="Размер скидки в процентах"
    )

    parser.add_argument(
        "--currency",
        default="RUB",
        help="Валюта: RUB, USD или EUR"
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Подробный вывод расчёта"
    )

    args = parser.parse_args()

    try:
        # Проверка названия
        if not args.name.strip():
            raise ValueError("Название товара не может быть пустым")

        # Проверка цены
        price = float(args.price)

        if price <= 0:
            raise ValueError("Цена должна быть больше нуля")

        # Проверка количества
        quantity = int(args.quantity)

        if quantity <= 0:
            raise ValueError("Количество должно быть больше нуля")

        # Проверка валюты
        currency = args.currency.upper()

        if currency not in ["RUB", "USD", "EUR"]:
            raise ValueError("Недопустимая валюта")

        # Расчёт стоимости
        total = price * quantity

        # Определение скидки
        if args.discount is not None:
            discount = float(args.discount)

            if discount < 0 or discount > 100:
                raise ValueError("Скидка должна быть от 0 до 100%")
        else:
            # Автоматическая скидка
            if total >= 15000:
                discount = 15
            elif total >= 10000:
                discount = 10
            elif total >= 5000:
                discount = 5
            else:
                discount = 0

        # Расчёт скидки
        discount_money = total * discount / 100

        # Итоговая стоимость
        final_price = total - discount_money

        # Вывод результата
        print("\n----- ЧЕК ПОКУПКИ -----")

        print("Товар:", args.name)
        print("Цена:", price, currency)
        print("Количество:", quantity)

        if args.verbose:
            print("\n--- Подробный расчёт ---")
            print("Стоимость без скидки:", total, currency)
            print("Применённая скидка:", discount, "%")
            print("Размер скидки:", discount_money, currency)

        print("\nОбщая стоимость:", total, currency)
        print("Скидка:", discount, "%")
        print("Сумма скидки:", discount_money, currency)
        print("ИТОГО:", final_price, currency)

        if discount > 0:
            print("Вы сэкономили:", discount_money, currency)

        if final_price >= 20000:
            print("Большая покупка!")

        print("-----------------------")

    except ValueError as error:
        log_error(type(error).__name__, str(error))
        print("Ошибка:", error)

    except Exception as error:
        log_error(type(error).__name__, str(error))
        print("Произошла непредвиденная ошибка:", error)


if __name__ == "__main__":
    main()
