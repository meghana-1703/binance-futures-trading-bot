from bot.client import place_order
from bot.logging_config import logger

def execute(data):
    logger.info(f"Order Request: {data}")

    result = place_order(data)

    logger.info(f"Order Response: {result}")

    return result