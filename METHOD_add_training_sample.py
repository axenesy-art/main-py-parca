    def add_training_sample(self, symbol, features, actual_movement):
        """Training buffer'a sample ekle - CRITICAL METHOD"""
        try:
            # Buffer yoksa oluştur
            if not hasattr(self, 'training_buffer'):
                self.training_buffer = []
                self.max_buffer_size = 50
                
            # Sample oluştur
            sample = {
                'symbol': symbol,
                'features': features,
                'actual_movement': actual_movement,
                'timestamp': time.time()
            }
            
            # Buffer'a ekle (circular buffer mantığı)
            self.training_buffer.append(sample)
            
            # Maximum boyutu aşarsa en eski sample'ı sil
            if len(self.training_buffer) > self.max_buffer_size:
                self.training_buffer.pop(0)
                
            print(f"✅ Training sample eklendi: {symbol} (Buffer: {len(self.training_buffer)}/{self.max_buffer_size})")
            return True
            
        except Exception as e:
            print(f"❌ add_training_sample error: {e}")
            return False

        # liquidation_bot.py'ya ekle