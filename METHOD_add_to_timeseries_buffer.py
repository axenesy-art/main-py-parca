    def add_to_timeseries_buffer(self, symbol: str, price: float) -> int:
        """Time-series buffer'a price ekle"""
        if symbol not in self.timeseries_buffer:
            self.timeseries_buffer[symbol] = []
        
        self.timeseries_buffer[symbol].append(price)
        
        # Maximum uzunluk kontrolü
        if len(self.timeseries_buffer[symbol]) > self.timeseries_max_length:
            self.timeseries_buffer[symbol].pop(0)
        
        return len(self.timeseries_buffer[symbol])
