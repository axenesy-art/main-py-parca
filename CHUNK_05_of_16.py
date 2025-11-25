                print("❌ ML Engine not available - skipping setup")
                self.ml_engine = None
                return
                
            from feature_engineer import FeatureEngineer
            from ml_engine import MLEngine
            
            self.feature_engineer = FeatureEngineer()
            self.ml_engine = MLEngine()
            self.ml_predictions = {}
            self.ml_analysis_count = 0

            # Model durumunu kontrol et
            if hasattr(self.ml_engine, 'get_model_status'):
                model_status = self.ml_engine.get_model_status()
                self.log_model_status(model_status)

            # AI modelleri kur
            import asyncio
            asyncio.run(self.ml_engine.setup_models())
            
            print("✅ AI/ML Engine kurulumu tamamlandı")
            
        except Exception as e:
            print(f"❌ AI/ML Engine kurulum hatası: {e}")
            self.ml_engine = None
            print("⚠️ AI/ML Engine basit modda çalışacak")

    # 📍 BURAYA YENİ METHOD EKLE - setup_ml_engine methodundan SONRA
    def log_model_status(self, status):
        """Model durumunu logla - YENİ METHOD"""
        try:
            print("\n" + "="*50)
            print("🤖 MODEL PERSISTENCE DURUMU")
            print("="*50)
            
            print(f"📊 Eğitim Durumu: {'✅ EĞİTİMLİ' if status['is_trained'] else '❌ EĞİTİMSİZ'}")
            print(f"🔢 Yüklenen Modeller: {status['models_loaded']}")
            print(f"⚖️ Yüklenen Scaler'lar: {status['scalers_loaded']}")
            print(f"🧠 LSTM Durumu: {'✅ EĞİTİMLİ' if status['lstm_trained'] else '❌ EĞİTİMSİZ'}")
            print(f"🚨 Anomaly Detector: {'✅ AKTİF' if status['anomaly_detector'] else '❌ PASİF'}")
            
            print(f"\n📁 MODEL DOSYALARI:")
            for file_info in status.get('model_files', []):
                status_emoji = "✅" if file_info['exists'] else "❌"
                size_mb = file_info['size'] / (1024 * 1024) if file_info['exists'] and file_info['size'] > 0 else 0
                print(f"   {status_emoji} {file_info['file']}: {size_mb:.2f} MB")
            
            print("="*50)
            
        except Exception as e:
            print(f"❌ Model status loglama hatası: {e}")

    # 🆕 🆕 🆕 BU METHODU EKLE: 🆕 🆕 🆕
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
 
    def init_timeseries_buffer(self):
        """LSTM için time-series buffer oluştur"""
        self.timeseries_buffer = {}
        self.timeseries_max_length = 100  # 100 time step
        self.sequence_length = 50  # LSTM sequence length

    def add_to_timeseries_buffer(self, symbol: str, price: float):
        """Time-series buffer'a price ekle"""
        if symbol not in self.timeseries_buffer:
            self.timeseries_buffer[symbol] = []
        
        self.timeseries_buffer[symbol].append(price)
        
        # Maximum uzunluk kontrolü
        if len(self.timeseries_buffer[symbol]) > self.timeseries_max_length:
            self.timeseries_buffer[symbol].pop(0)
        
        return len(self.timeseries_buffer[symbol])

    def get_timeseries_sequence(self, symbol: str, length: int = 50):
        """LSTM için sequence al"""
        if symbol not in self.timeseries_buffer:
            return None
        
        buffer = self.timeseries_buffer[symbol]
        if len(buffer) < length:
            return None
        
        return buffer[-length:]


    async def run_ai_analysis(self):
        """AI analizini çalıştır - LSTM ENTEGRASYONLU TAM OTOMATİK EĞİTİM"""
        if not hasattr(self, 'ml_engine') or self.ml_engine is None:
            return {}
            
        try:
            print(f"🧠 ENHANCED AI Analysis Cycle #{self.ml_analysis_count + 1} başlatılıyor...")

            # 🆕 🆕 🆕 TIME-SERIES SİSTEM KONTROLÜ - KRİTİK FIX!
            if not hasattr(self, 'timeseries_buffer'):
                self.timeseries_buffer = {}
            if not hasattr(self, 'timeseries_max_length'):
                self.timeseries_max_length = 100
            if not hasattr(self, 'sequence_length'):
                self.sequence_length = 50
            print(f"✅ Time-series system ready: {len(self.timeseries_buffer)} coins in buffer")

            # 🆕 🆕 🆕 KRİTİK DEBUG - DATA KONTROLÜ
            print("🔍 === DEBUG TIME-SERIES DATA ===")
            
            # 1. DATA COLLECTOR KONTROLÜ
            print(f"🔍 data_collector var mı: {hasattr(self, 'data_collector')}")
            if not hasattr(self, 'data_collector'):
                print("❌ CRITICAL: data_collector YOK!")
                return {}
            
            # 2. PRICE_DATA KONTROLÜ
            print(f"🔍 data_collector.price_data var mı: {hasattr(self.data_collector, 'price_data')}")
            if not hasattr(self.data_collector, 'price_data'):
                print("❌ CRITICAL: data_collector.price_data YOK!")
                return {}
            
            # 3. PRICE_DATA İÇERİK KONTROLÜ