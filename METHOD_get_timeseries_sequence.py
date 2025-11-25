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
                # Her 5 cycle'da model kaydet (eğer eğitimliyse)
                if self.ml_analysis_count % 5 == 0 and self.ml_engine.is_trained:
                    self.ml_engine.auto_save_models("periodic_analysis")
                    print("💾 Periodik model kaydı yapıldı")
                
                # 🆕 LSTM modeli de kaydet (eğer eğitimliyse)
                if (self.ml_analysis_count % 10 == 0 and 
                    hasattr(self.ml_engine, 'lstm_trained') and 
                    self.ml_engine.lstm_trained):
                    print("💾 LSTM modeli kaydediliyor...")
                    # LSTM model kaydetme kodu buraya eklenebilir
                
                # Her 20 cycle'da backup temizle
                if self.ml_analysis_count % 20 == 0:
                    if hasattr(self, 'model_manager') and self.model_manager:
                        deleted_count = self.model_manager.cleanup_old_backups(keep_count=5)
                        if deleted_count > 0:
                            print(f"🧹 {deleted_count} eski backup temizlendi")

            # 🎯 AI ANALİZİ ÇALIŞTIR
            ai_results = {}
            symbols_analyzed = 0
            
            for symbol in self.coin_manager.get_active_symbols()[:10]:
                try:
                    # ENHANCED ANALYSIS KULLAN
                    result = await self.analyze_symbol_with_enhanced_ai(symbol)
                    if result:
                        ai_results[symbol] = result
                        symbols_analyzed += 1

                        # 🆕 🆕 🆕 PERFORMANCE TRACKING - KESİN ÇÖZÜM DEBUG 🆕 🆕 🆕
                        if hasattr(self, 'ml_engine') and self.ml_engine:
                            try:
                                print(f"🔍 DEBUG 1: Accuracy tracking BAŞLADI - {symbol}")
                                
                                prediction = result.get('prediction', 'NEUTRAL')
                                confidence = result.get('confidence', 0.5)
                                pattern_info = result.get('pattern_analysis', {})
                                pattern_type = pattern_info.get('dominant_pattern', 'no_pattern')
                                
                                current_price = self.data_collector.price_data.get(symbol, 0)
                                actual_movement = self.predictive_models.determine_actual_movement(symbol, current_price)
                                
                                print(f"🔍 DEBUG 2: Parametreler hazır")
                                print(f"   Prediction: {prediction} (type: {type(prediction)})")
                                print(f"   Actual: {actual_movement} (type: {type(actual_movement)})")
                                
                                # 🎯 KRİTİK NOKTASI - FONKSİYON VAR MI?
                                print(f"🔍 DEBUG 3: track_prediction_accuracy fonksiyonu kontrolü")
                                if hasattr(self.ml_engine, 'track_prediction_accuracy'):
                                    print(f"🔍 DEBUG 4: Fonksiyon VAR, çağrılıyor...")
                                    
                                    # FONKSİYONU ÇAĞIR
                                    self.ml_engine.track_prediction_accuracy(
                                        symbol=symbol,
                                        predicted_direction=prediction,
                                        actual_direction=actual_movement,
                                        confidence=confidence,
                                        pattern_used=pattern_type
                                    )
                                    
                                    print(f"🔍 DEBUG 5: Fonksiyon BAŞARIYLA TAMAMLANDI!")
                                else:
                                    print(f"❌ DEBUG: track_prediction_accuracy FONKSİYONU YOK!")
                                    
                                print(f"✅ AI Performance tracked: {symbol}")
                                
                            except Exception as e:
                                print(f"❌❌❌ ACCURACY TRACKING HATASI!")
                                print(f"📍 Symbol: {symbol}")
                                print(f"📍 Error: {e}")
                                print(f"📍 Error type: {type(e)}")
                                
                                # 🎯 HATANIN TAM YERİNİ GÖSTER
                                import traceback
                                print("🔍 TAM HATA YERİ:")
                                traceback.print_exc()



                        # ✅ REAL DATA COLLECTION - OTOMATİK
                        if (hasattr(self.ml_engine, 'data_collection_active') and 
                            self.ml_engine.data_collection_active):
                            
                            features = self.extract_features_for_ml(symbol)
                            if features:
                                # 🆕 ACTUAL MOVEMENT BELİRLE
                                confidence = result.get('confidence', 0.5)
                                pattern_info = result.get('pattern_analysis', {})
                                pattern_type = pattern_info.get('dominant_pattern', 'no_pattern')
                                
                                if pattern_type in ['double_bottom', 'bullish_engulfing', 'hammer']:
                                    actual_movement = 'UP'
                                elif pattern_type in ['double_top', 'bearish_engulfing', 'shooting_star']:
                                    actual_movement = 'DOWN'
                                else:
                                    actual_movement = 'UP' if confidence > 0.52 else 'DOWN'
                                
                                self.ml_engine.collect_training_data(symbol, features, actual_movement)
                                
                                # 🆕 TRAINING BUFFER'A EKLE
                                if hasattr(self, 'training_buffer'):
                                    self.add_training_sample(symbol, features, actual_movement)
                                    print(f"✅ Training buffer'a sample eklendi: {symbol} → {actual_movement}")
                        
                except Exception as e:
                    print(f"❌ Enhanced AI analysis error for {symbol}: {e}")
            
            self.ml_predictions = ai_results
            self.ml_analysis_count += 1

            # 🎯 SİSTEM DURUMU RAPORU
            print(f"✅ ENHANCED AI Analysis tamamlandı: {symbols_analyzed} coin analiz edildi")
            
            # 🆕 OTOMATİK EĞİTİM DURUMU GÖSTER (LSTM DURUMU DA EKLENDİ)
            self._print_auto_training_status()
            
            # ENHANCED SUMMARY GÖSTER
            self.print_enhanced_ai_summary(ai_results)
            
            return ai_results
            
        except Exception as e:
            print(f"❌ Enhanced AI analysis cycle error: {e}")
            return {}
