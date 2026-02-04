import argparse

def parse_args():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Order CLI"
    )

    parser.add_argument("--symbol", required=True, help="Trading pair (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    if args.type == "LIMIT" and args.price is None:
        parser.error("LIMIT order requires --price")

    return args
