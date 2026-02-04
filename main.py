import logging
from logger import setup_logger
from binance_client import create_client
from orders import place_order
from cli import parse_args


def main():
    # Initialize logging
    setup_logger()

    try:
        # Parse CLI arguments
        args = parse_args()

        # Create Binance Futures Testnet client
        client = create_client()

        # Print order request summary
        print("\n📌 Order Request")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")
        print(f"Price    : {args.price}")

        # Place order
        order = place_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        # Print raw order response
        print("\n📨 Raw Order Response")
        print(order if order else "{} (empty response from testnet)")

        # Confirm execution via position info (important for Futures)
        positions = client.futures_position_information(symbol=args.symbol)

        print("\n📊 Position Status")
        position_found = False
        for p in positions:
            if float(p["positionAmt"]) != 0:
                position_found = True
                print(f"Symbol       : {p['symbol']}")
                print(f"Position Qty : {p['positionAmt']}")
                print(f"Entry Price  : {p['entryPrice']}")
                print(f"Unrealized PnL: {p['unRealizedProfit']}")

        if position_found:
            print("\n✅ Order executed successfully")
        else:
            print("\n⚠️ No open position found (order may be pending or rejected)")

    except Exception as e:
        logging.error(f"Application error: {e}")
        print("\n❌ Order failed")
        print(str(e))


if __name__ == "__main__":
    main()
