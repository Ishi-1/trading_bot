def get_valid_symbols(client):
    try:
        info = client.futures_exchange_info()

        # Defensive check for testnet inconsistency
        if not info or "symbols" not in info:
            return set()

        return {s["symbol"] for s in info["symbols"]}

    except Exception:
        # If exchange info fails, skip symbol validation
        return set()
