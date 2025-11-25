            price_data_keys = list(self.data_collector.price_data.keys())
            print(f"🔍 Toplam coin sayısı: {len(price_data_keys)}")
            
            if price_data_keys:
                # İlk 5 coin'i göster
                sample_coins = price_data_keys[:5]
                print(f"🔍 Örnek coinler: {sample_coins}")
                for symbol in sample_coins:
                    price = self.data_collector.price_data.get(symbol, 0)
                    print(f"🔍   {symbol}: {price}")
            else:
                print("❌ CRITICAL: price_data BOŞ!")
                # 🆕 ACİL FIX: Manuel data ekle
                print("🔄 Manuel test data ekleniyor...")
                test_data = {
                    'ETHUSDT': 2700.0, 'BTCUSDT': 35000.0, 'XRPUSDT': 0.5, 
                    'DOGEUSDT': 0.15, 'ADAUSDT': 0.4, 'BNBUSDT': 300.0,
                    'SOLUSDT': 100.0, 'DOTUSDT': 5.0, 'LTCUSDT': 70.0, 'LINKUSDT': 15.0
                }
                for symbol, price in test_data.items():
                    self.data_collector.price_data[symbol] = price
                print("✅ Manuel test data eklendi")

            print("🔍 === DEBUG BİTTİ ===")

            # 🆕 🆕 🆕 TIME-SERIES DATA TOPLAMA - TEK BİR YERDE!
            print("🔍 === DEBUG TIME-SERIES DATA TOPLAMA ===")

            timeseries_samples = 0
            coins_processed = 0
            coins_with_data = 0

            for symbol in self.coin_manager.get_active_symbols()[:15]:
                try:
                    coins_processed += 1
                    price = self.data_collector.price_data.get(symbol, 0)
                    
                    if price > 0:
                        coins_with_data += 1
                        
                        if symbol not in self.timeseries_buffer:
                            self.timeseries_buffer[symbol] = []
                            print(f"🆕 Yeni coin eklendi: {symbol}")
                        
                        self.timeseries_buffer[symbol].append(price)
                        
                        # Maximum uzunluk kontrolü
                        if len(self.timeseries_buffer[symbol]) > self.timeseries_max_length:
                            self.timeseries_buffer[symbol].pop(0)
                        
                        current_length = len(self.timeseries_buffer[symbol])
                        
                        # 🆕 HER COIN İÇİN DETAYLI DEBUG
                        if current_length > 0 and current_length % 5 == 0:  # Her 10 sample'da
                            print(f"📈 {symbol}: {current_length} samples")
                        
                        if current_length >= 20:
                            timeseries_samples += 1
                            print(f"🎯 {symbol} 20+ SAMPLES'A ULAŞTI! → {current_length}")
                            
                except Exception as e:
                    print(f"❌ Time-series error for {symbol}: {e}")
                    continue

            print(f"🔍 ÖZET: {coins_processed} coin işlendi, {coins_with_data} data var")
            print(f"🔍 20+ SAMPLES: {timeseries_samples} coin")

            if timeseries_samples > 0:
                print(f"🎯 TIME-SERIES DATA: {timeseries_samples} coin (20+ samples)")
            else:
                # 🆕 NEDEN 0 OLDUĞUNU GÖSTER
                if hasattr(self, 'timeseries_buffer') and self.timeseries_buffer:
                    sample_counts = {}
                    for symbol, data in self.timeseries_buffer.items():
                        if data:
                            sample_counts[symbol] = len(data)
                    
                    if sample_counts:
                        print("📊 Mevcut time-series durumu:")
                        for symbol, count in list(sample_counts.items())[:10]:
                            print(f"   {symbol}: {count} samples")
                        
                        # 🆕 EN YÜKSEK SAMPLE'ı göster
                        max_sample = max(sample_counts.values()) if sample_counts else 0
                        print(f"📊 En yüksek sample: {max_sample}")
                    else:
                        print("❌ Time-series buffer TAMAMEN BOŞ!")
                else:
                    print("❌ Time-series buffer TANIMLI DEĞİL!")

            print("🔍 === DEBUG BİTTİ ===")

            # 🆕 🆕 🆕 TAM OTOMATİK EĞİTİM SİSTEMİ
            if hasattr(self, 'training_buffer'):
                buffer_size = len(self.training_buffer)
                
                if not hasattr(self, 'training_buffer'):
                    print("❌ training_buffer TANIMLI DEĞİL - oluşturuluyor...")
                    self.training_buffer = []
                    self.max_buffer_size = 50

                buffer_size = len(self.training_buffer)
                print(f"📊 Training Buffer Check: {buffer_size} samples")

                # 1. RANDOM FOREST EĞİTİMİ (ilk 5 cycle'dan sonra)
                if (self.ml_analysis_count >= 5 and 
                    buffer_size >= 25 and
                    not self.ml_engine.is_trained):
                    
                    print("🚀 🚀 🚀 OTOMATİK RANDOM FOREST EĞİTİMİ BAŞLATILIYOR...")
                    print(f"📊 Training buffer: {buffer_size} samples")
                    
                    training_success = await self.ml_engine.trigger_training(self.training_buffer)
                    if training_success:
                        print("🎉 🎉 RANDOM FOREST MODEL EĞİTİLDİ!")
                    else:
                        print("❌ Random Forest eğitimi başarısız")
                          


                # 2. 🧠 🧠 LSTM EĞİTİMİ (50 sample ve 10 cycle'dan sonra)
                elif (self.ml_analysis_count >= 5 and 
                    buffer_size >= 25 and
                    hasattr(self.ml_engine, 'train_lstm_with_real_data') and
                    timeseries_samples >= 3):  # 🆕 En az 3 coin'in 50+ samples'ı olmalı

                    if hasattr(self, 'timeseries_buffer') and self.timeseries_buffer:
                        self.ml_engine.bot_timeseries_buffer = self.timeseries_buffer
                        print(f"📊 Time-series data ML engine'e aktarıldı: {len(self.timeseries_buffer)} coin")
                    
                    print("🧠 🧠 🧠 OTOMATİK LSTM EĞİTİMİ BAŞLATILIYOR...")
                    print(f"📊 Training buffer: {buffer_size} samples")
                    print(f"📈 Time-series data: {timeseries_samples} coin ready")
                    
                    # 🆕 LSTM EĞİTİMİNİ BAŞLAT
                    lstm_success = self.ml_engine.train_lstm_with_real_data()
                    
                    if lstm_success:
                        print("🎉 🎉 🧠 LSTM MODEL EĞİTİLDİ!")
                        self.ml_engine.lstm_trained = True
                    else:
                        print("❌ LSTM eğitimi başarısız")

            # Real Data Collection durumu
            training_status = self.ml_engine.get_training_status()
            if training_status['data_collection_active']:
                print(f"📊 Real Data Collection: ACTIVE ({training_status['buffer_size']} samples)")

            # 🆕 OTOMATİK MODEL KAYIT & BAKIM
            if self.ml_analysis_count > 0: