import argparse
import logging
from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import *
from bot.logging_config import logger


def print_banner():
    print("=" * 55)
    print(" BINANCE FUTURES TESTNET TRADING BOT ")
    print("=" * 55)


def interactive_mode():
    print("\nInteractive Trading Mode")
    symbol = input("Symbol (e.g. BTCUSDT): ").strip()
    side = input("Side (BUY/SELL): ").strip().upper()
    order_type = input("Order Type (MARKET / LIMIT / STOP_LIMIT): ").strip().upper()
    quantity = float(input("Quantity: "))

    price = None
    stop_price = None

    if order_type in ["LIMIT", "STOP_LIMIT"]:
        price = float(input("Limit Price: "))

    if order_type == "STOP_LIMIT":
        stop_price = float(input("Stop Price: "))

    return symbol, side, order_type, quantity, price, stop_price


def main():
    print_banner()
    choice = input("Press 1 for CLI args, 2 for Interactive Mode: ").strip()

    # ---------- CLI ARGUMENT MODE ----------
    if choice == "1":
        parser = argparse.ArgumentParser(description="Trading Bot CLI")
        parser.add_argument("--symbol", required=True, help="Trading symbol (e.g. BTCUSDT)")
        parser.add_argument("--side", required=True, help="BUY or SELL")
        parser.add_argument(
            "--type",
            required=True,
            choices=["MARKET", "LIMIT", "STOP_LIMIT"],
            help="MARKET, LIMIT, or STOP_LIMIT"
        )
        parser.add_argument("--quantity", type=float, required=True)
        parser.add_argument("--price", type=float, help="Required for LIMIT orders")
        parser.add_argument("--stop_price", type=float, help="Required for STOP-LIMIT orders")

        args = parser.parse_args()

    # ---------- INTERACTIVE MODE ----------
    elif choice == "2":
        symbol, side, order_type, quantity, price, stop_price = interactive_mode()
        args = argparse.Namespace(
            symbol=symbol,
            side=side,
            type=order_type,
            quantity=quantity,
            price=price,
            stop_price=stop_price
        )

    else:
        print("❌ Invalid choice. Please restart and select 1 or 2.")
        return

    try:
        # ---------- VALIDATION ----------
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)
        validate_price(args.type, args.price)
        validate_stop_limit(args.type, args.stop_price, args.price)

        # ---------- CLIENT SETUP ----------
        client = BinanceClient().get_client()
        order_manager = OrderManager(client)
        order_manager.set_leverage(args.symbol)

        print("\nOrder Request Summary")
        print("-" * 30)
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")

        if args.type in ["LIMIT", "STOP_LIMIT"]:
            print(f"Limit Price : {args.price}")
        if args.type == "STOP_LIMIT":
            print(f"Stop Price  : {args.stop_price}")

        # ---------- PLACE ORDER ----------
        if args.type == "MARKET":
            response = order_manager.market_order(
                args.symbol, args.side, args.quantity
            )

        elif args.type == "LIMIT":
            response = order_manager.limit_order(
                args.symbol, args.side, args.quantity, args.price
            )

        else:  # STOP_LIMIT
            response = order_manager.stop_limit_order(
                args.symbol,
                args.side,
                args.quantity,
                args.stop_price,
                args.price
            )

        # ---------- RESPONSE ----------
        print("\nOrder Response")
        print("-" * 30)
        print(f"Order ID        : {response.get('orderId', 'N/A')}")
        print(f"Client Order ID : {response.get('clientOrderId', 'N/A')}")
        print(f"Status          : {response.get('status', 'N/A')}")
        print(f"Executed Qty    : {response.get('executedQty', 'N/A')}")
        print(f"Avg Price       : {response.get('avgPrice', 'N/A')}")

        print("\n✅ Order placed successfully!")

    except Exception as e:
        logging.error(str(e))
        print("\n❌ Order failed")
        print("Reason:", e)


if __name__ == "__main__":
    main()
