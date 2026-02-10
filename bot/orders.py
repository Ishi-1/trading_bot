import uuid
from bot.retry import retry_api_call
from bot.logging_config import logger
import time

def twap_order(
    self,
    symbol,
    side,
    total_quantity,
    slices,
    interval_seconds
):
    """
    TWAP execution:
    - total_quantity divided into slices
    - each slice executed every interval_seconds
    """

    logger.info(
        f"Starting TWAP | symbol={symbol} | total_qty={total_quantity} | slices={slices}"
    )

    slice_qty = round(total_quantity / slices, 8)
    responses = []

    for i in range(slices):
        logger.info(f"TWAP slice {i + 1}/{slices}")

        resp = self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=slice_qty
        )

        responses.append(resp)
        time.sleep(interval_seconds)

    return responses

def oco_exit_order(
    self,
    symbol,
    side,
    quantity,
    take_profit_price,
    stop_loss_price
):
    """
    Synthetic OCO for Futures:
    - Place TAKE PROFIT
    - Place STOP LOSS
    - Caller is responsible for monitoring & canceling
    """

    logger.info("Placing synthetic OCO exit order")

    # Take Profit
    tp_order = self.client.futures_create_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=quantity,
        price=take_profit_price,
        timeInForce="GTC",
        reduceOnly=True
    )

    # Stop Loss
    sl_order = self.client.futures_create_order(
        symbol=symbol,
        side=side,
        type="STOP_MARKET",
        stopPrice=stop_loss_price,
        quantity=quantity,
        reduceOnly=True
    )

    return {
        "take_profit_order": tp_order,
        "stop_loss_order": sl_order
    }


class OrderManager:
    def __init__(self, client):
        self.client = client

    def set_leverage(self, symbol, leverage=5):
        self.client.futures_change_leverage(
            symbol=symbol,
            leverage=leverage
        )

    @retry_api_call
    def market_order(self, symbol, side, quantity):
        cid = str(uuid.uuid4())
        logger.info(f"Placing MARKET order | cid={cid}")
        return self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

    @retry_api_call
    def limit_order(self, symbol, side, quantity, price):
        cid = str(uuid.uuid4())
        logger.info(f"Placing LIMIT order | cid={cid}")
        return self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            timeInForce="GTC",
            quantity=quantity,
            price=price
        )

    @retry_api_call
    def stop_limit_order(self, symbol, side, quantity, stop_price, price):
        cid = str(uuid.uuid4())
        logger.info(f"Placing STOP_LIMIT order | cid={cid}")
        return self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="STOP",
            quantity=quantity,
            price=price,
            stopPrice=stop_price,
            timeInForce="GTC"
        )
