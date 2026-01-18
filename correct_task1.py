def calculate_average_order_value(orders):
    total = 0
    count = 0

    for order in orders:
        if order.get("status") != "cancelled":
            count += 1
            total += order.get("amount",0)
    
    if count > 0:
        return total / count
    else: 
        return 0