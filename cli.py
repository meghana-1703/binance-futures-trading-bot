import argparse
from bot.validators import validate
from bot.orders import execute

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)
parser.add_argument("--price")

args = parser.parse_args()

data = {
    "symbol": args.symbol,
    "side": args.side.upper(),
    "type": args.type.upper(),
    "quantity": args.quantity
}

if args.price:
    data["price"] = args.price

try:
    validate(data)

    print("\n===== ORDER REQUEST SUMMARY =====")
    print(data)

    result = execute(data)

    print("\n===== ORDER RESPONSE DETAILS =====")
    print(result)

    print("\nSUCCESS: Order Processed Successfully")

except Exception as e:
    print("\nFAILURE:", e)
