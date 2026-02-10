import argparse
from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import *
from bot.logging_config import logger


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot (CLI)"
    )

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument(
        "--type",
        required=True,
        choices = ["MARKET", "LIMIT", "STOP_LIMIT", "OCO_EXIT", "TWAP"],
        help="Order type"
    )
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float, help="Required for LIMIT / STOP_LIMIT")
    parser.add_argument("--stop_price", type=float, help="Required for STOP_LIMIT")
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Show full API response (debug mode)"
    )
    parser.add_argument("--tp_price", type=float, help="Take profit price (OCO)")
    parser.add_argument("--sl_price", type=float, help="Stop loss price (OCO)")

    parser.add_argument("--slices", type=int, help="Number of TWAP slices")
    parser.add_argument("--interval", type=int, help="Interval between slices (seconds)")

    args = parser.parse_args()

    try:
        # -----------------------------
        # Validation
        # -----------------------------
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)
        validate_price(args.type, args.price)
        validate_stop_limit(args.type, args.stop_price, args.price)
        if args.type == "OCO_EXIT":
            if args.tp_price is None or args.sl_price is None:
                raise ValueError("OCO_EXIT requires --tp_price and --sl_price")

        if args.type == "TWAP":
            if args.slices is None or args.interval is None:
                raise ValueError("TWAP requires --slices and --interval")

        # -----------------------------
        # Client setup
        # -----------------------------
        client = BinanceClient().get_client()
        manager = OrderManager(client)

        # Set leverage (safe default)
        manager.set_leverage(args.symbol)

        # -----------------------------
        # Place order
        # -----------------------------
        if args.type == "MARKET":
            response = manager.market_order(
                args.symbol, args.side, args.quantity
            )

        elif args.type == "LIMIT":
            response = manager.limit_order(
                args.symbol, args.side, args.quantity, args.price
            )

        elif args.type == "STOP_LIMIT":
            response = manager.stop_limit_order(
                args.symbol,
                args.side,
                args.quantity,
                args.stop_price,
                args.price
            )

        elif args.type == "OCO_EXIT":
            response = manager.oco_exit_order(
                args.symbol,
                args.side,
                args.quantity,
                args.tp_price,
                args.sl_price
            )

        elif args.type == "TWAP":
            response = manager.twap_order(
                args.symbol,
                args.side,
                args.quantity,
                args.slices,
                args.interval
            )


        # -----------------------------
        # Logging (important) 
        # -----------------------------
        logger.info(f"Raw order response: {response}")

        # -----------------------------
        # Clean user output
        # -----------------------------
        print("\n✅ Order request accepted by Binance Futures Testnet")
        print("Symbol     :", args.symbol)
        print("Side       :", args.side)
        print("Order Type :", args.type)
        print("Quantity   :", args.quantity)

        print("\nℹ️ Note:")
        print("Binance Futures Testnet may not return full execution details immediately.")
        print("Order acceptance is confirmed if no API error is returned.")

        # -----------------------------
        # Optional verification step
        # -----------------------------
        order_id = response.get("orderId")

        if order_id:
            try:
                details = client.futures_get_order(
                    symbol=args.symbol,
                    orderId=order_id
                )

                print("\n🔍 Order Verification")
                print("Order ID      :", order_id)
                print("Status        :", details.get("status", "N/A"))
                print("Executed Qty  :", details.get("executedQty", "N/A"))
                print("Avg Price     :", details.get("avgPrice", "N/A"))

            except Exception:
                print("\nℹ️ Order verification not available on testnet")

        # -----------------------------
        # Verbose output (for reviewers)
        # -----------------------------
        if args.verbose:
            print("\n🔧 Verbose API Response")
            print(response)

    except Exception as e:
        logger.error(str(e))
        print("\n❌ Order failed")
        print("Reason:", e)


if __name__ == "__main__":
    main()
