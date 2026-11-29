def capture_order(store, gateway, order):
    if store.was_captured(order.id):
        return store.receipt(order.id)
    receipt = gateway.charge(order.card, order.amount)
    store.mark_captured(order.id, receipt)
    return receipt
