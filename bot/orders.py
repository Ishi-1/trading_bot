import logging

class OrderManager:
    def __init__(self, client):
        self.client = client

    def set_leverage(self, symbol, leverage=5):
        self.client.futures_change_leverage(
            symbol=symbol,
            leverage=leverage
        )

    def market_order(self, symbol, side, quantity):
        logging.info("Placing MARKET order")
        return self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
    def stop_limit_order(self, symbol, side, quantity, stop_price, limit_price):
        logging.info("Placing STOP-LIMIT order")
        return self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="STOP",
            quantity=quantity,
            price=limit_price,
            stopPrice=stop_price,
            timeInForce="GTC"
        )

    
    
