import logging
from binance.enums import ORDER_TYPE_MARKET, ORDER_TYPE_LIMIT, TIME_IN_FORCE_GTC

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logging.info(
            f"Placing order | Symbol={symbol}, Side={side}, "
            f"Type={order_type}, Qty={quantity}, Price={price}"
        )

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_MARKET,
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=price,
                timeInForce=TIME_IN_FORCE_GTC
            )
        else:
            raise ValueError("Invalid order type")

        logging.info(f"Order successful: {order}")
        return order

    except Exception as e:
        logging.error(f"Order failed: {e}")
        raise
