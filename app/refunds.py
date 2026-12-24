def refund(user, order, amount):
    if amount > order.total:
        raise ValueError("amount above order total")
    return order.gateway.refund(order.id, amount)
