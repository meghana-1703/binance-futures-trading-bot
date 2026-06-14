def place_order(data):
    response = {
        "orderId": 123456789,
        "symbol": data["symbol"],
        "status": "NEW",
        "side": data["side"],
        "type": data["type"],
        "executedQty": data["quantity"],
        "avgPrice": "0.00"
    }

    if "price" in data:
        response["price"] = data["price"]

    return response