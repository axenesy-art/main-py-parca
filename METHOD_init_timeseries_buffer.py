    def init_timeseries_buffer(self):
        """Time-series buffer'ı initialize et (zaten init'te yapıldı ama emin olmak için)"""
        if not hasattr(self, 'timeseries_buffer'):
            self.timeseries_buffer = {}
            self.timeseries_max_length = 100
            self.sequence_length = 50
            print("✅ Time-series buffer initialized")