from app.auth import require_admin


def refund(user, order, amount):
    require_admin(user)
    if amount > order.total:
        raise ValueError("amount above order total")
    return order.gateway.refund(order.id, amount)
