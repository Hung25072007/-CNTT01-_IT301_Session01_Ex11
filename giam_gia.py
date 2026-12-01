def discounted_price(price, percent):
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    new_price = price * (100 - percent) // 100
    new_price = new_price // 1000 * 1000

    return max(new_price, 1000)


def apply_discount_in_place(prices, percent):
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)

def discounted_copy(prices, percent):
    result = []

    for price in prices:
        result.append(discounted_price(price, percent))

    return result


def total_after_discount(prices, percent):
    total = 0

    for price in prices:
        total += discounted_price(price, percent)

    return total

if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 1500]

    print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))

    preview = discounted_copy(prices, 15)
    print("Xem trước:", preview, "| giá gốc:", prices)

    print("Tổng nếu mua mỗi món một cái:", total_after_discount(prices, 15))

    result = apply_discount_in_place(prices, 15)
    print("Áp dụng tại chỗ trả về:", result)
    print("Giá sau khi áp dụng:", prices)

    empty_prices = []
    apply_discount_in_place(empty_prices, 15)
    print("Gian hàng trống:", empty_prices, total_after_discount(empty_prices, 15))

    try:
        discounted_price(100000, 95)
    except ValueError as error:
        print("Giảm 95%:", error)
