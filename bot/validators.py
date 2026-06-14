def validate(data):
    if data["side"] not in ["BUY", "SELL"]:
        raise Exception("Invalid side")

    if data["type"] not in ["MARKET", "LIMIT"]:
        raise Exception("Invalid order type")

    if data["type"] == "LIMIT" and "price" not in data:
        raise Exception("Price required")