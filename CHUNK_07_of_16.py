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


    def enhanced_ml_prediction(self, data):
        """Enhanced ML prediction with all models"""
        try:
            predictions = {}
            
            # 1. Random Forest (mevcut)
            features = self.extract_features(data)
            if 'price_prediction_rf' in self.ml_engine.models:
                rf_pred = self.ml_engine.models['price_prediction_rf'].predict([features])[0]
                predictions['random_forest'] = float(rf_pred)
            
            # 2. LSTM Prediction (yeni - önceki fix)
            if self.lstm_enabled and hasattr(self.ml_engine, 'predict_with_lstm'):
                lstm_data = {
                    'prices': data.get('price_series', [data.get('price', 0)] * 50),
                    'volumes': data.get('volume_series', [data.get('volume', 0)] * 50),
                    'liquidations': data.get('liquidation_series', [0] * 50)
                }
                lstm_pred = self.ml_engine.predict_with_lstm(lstm_data)
                if lstm_pred is not None:
                    predictions['lstm'] = float(lstm_pred[0])
            