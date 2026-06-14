from config import default
from utils.data_loader import load_symbol_data


class Config:
    def __init__(self):

        # Market settings
        self.symbol = default.DEFAULT_SYMBOL
        self.timeframe = default.DEFAULT_TIMEFRAME

        # Strategy settings
        self.ema_fast = default.DEFAULT_EMA_FAST
        self.ema_slow = default.DEFAULT_EMA_SLOW

        self.rsi_buy = default.DEFAULT_RSI_BUY
        self.rsi_sell = default.DEFAULT_RSI_SELL
        self.rsi_length = default.DEFAULT_RSI_LENGTH

        # Volatility
        self.atr_length = default.DEFAULT_ATR_LENGTH
        self.atr_min = default.DEFAULT_ATR_MIN

        # Risk
        self.risk_percent = default.DEFAULT_RISK_PERCENT
        self.account_balance = default.DEFAULT_ACCOUNT_BALANCE

        # Analysis specifics
        self.loss_buffer_atr = default.DEFAULT_LOSS_BUFFER_ATR # multiplies with the atr pip amount
        self.gain_buffer_atr = default.DEFAULT_GAIN_BUFFER_ATR # multiplies with the atr pip amount

        # Inintialize SYMBOL specific information
        self.__pip_index = 0
        self.__pip_per_std_lot_val_in_usd = 0

        self.__set_symbol_values()

    # Update initial values (useful later for UI updates)
    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

            # if the symbol is updated, also update the pip per 1 standar value
            if (key == "symbol"):
                self.__set_symbol_values()

    # Inintialize SYMBOL specific information
    def __set_symbol_values(self):
        data = load_symbol_data(self.symbol)

        self.__set_pip_index(data["pip_index"])
        self.__set_pip_per_lot_val(data["pip_per_std_lot_val_in_usd"])

    def __set_pip_per_lot_val(self, val):
        self.__pip_per_std_lot_val_in_usd = val

    @property
    def pip_per_lot_val(self):
        return self.__pip_per_std_lot_val_in_usd
    

    def __set_pip_index(self, val):
        self.__pip_index = val
        
    @property
    def pip_index(self):
        return self.__pip_index