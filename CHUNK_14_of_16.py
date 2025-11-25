
    def initialize_modules(self):
        """Tüm modülleri başlat"""
        self.logger.info("🔄 Modüller başlatılıyor...")
        
        try:
            # MODÜL 1: Coin listesini al
            self.logger.info("📋 Coin listesi alınıyor...")
            coins = self.coin_manager.get_top_volume_coins()
            self.logger.info(f"✅ {len(coins)} coin yüklendi")
            
            # MODÜL 1: WebSocket bağlantısını başlat
            self.logger.info("🌐 WebSocket bağlantısı kuruluyor...")
            self.data_collector.connect()
            time.sleep(3)

            # ML Engine
            self.setup_ml_engine()

            # 🆕 🆕 🆕 BURAYA EKLE: PREDICTIVE MODELS TANIMLA
            self.predictive_models = PredictiveModels()  # ← ÖNCE TANIMLA!

            # 🆕 🆕 🆕 BURAYA EKLE:
            # PredictiveModels'a ML Engine referansını ver
            if hasattr(self, 'ml_engine') and self.ml_engine:
                self.predictive_models.set_ml_engine(self.ml_engine)
                print("✅ PredictiveModels ML Engine reference set!")

            # ✅ LSTM REAL DATA COLLECTION'ı BAŞLAT - SYNC
            if hasattr(self.ml_engine, 'start_real_data_collection'):
                self.ml_engine.start_real_data_collection()
                print("🎯 Real data collection for LSTM training: ACTIVATED")

            
            # MODÜL 2: Detection Engine'ı başlat
            self.logger.info("🚀 Detection Engine başlatılıyor...")
            self.detection_engine.start_engine()
            self.setup_detection_engine()
            
            
            self.logger.info("🐋 Whale Tracking System başlatıldı")
            self.logger.info("🚨 Anomaly Detection System başlatıldı")
            self.logger.info("🤖 AI/ML Engine Anomaly Detection başlatıldı")
            
            self.logger.info("✅ Tüm modüller başarıyla başlatıldı")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Modül başlatma hatası: {str(e)}")
            return False

    def trigger_manual_training(self):
        """Manuel olarak model eğitimi başlat"""
        try:
            if hasattr(self, 'training_buffer') and len(self.training_buffer) >= 20:
                print("🚀 MANUEL MODEL EĞİTİMİ BAŞLATILIYOR...")
                success = self.ml_engine.trigger_training(self.training_buffer)
                if success:
                    print("✅ Model eğitimi başlatıldı!")
                    return True
                else:
                    print("❌ Model eğitimi başlatılamadı")
                    return False
            else:
                print(f"⚠️ Yetersiz training data: {len(getattr(self, 'training_buffer', []))} samples")
                return False
        except Exception as e:
            print(f"❌ Manual training error: {e}")
            return False


    def init_timeseries_buffer(self):
        """Time-series buffer'ı initialize et (zaten init'te yapıldı ama emin olmak için)"""
        if not hasattr(self, 'timeseries_buffer'):
            self.timeseries_buffer = {}
            self.timeseries_max_length = 100
            self.sequence_length = 50
            print("✅ Time-series buffer initialized")

    def add_to_timeseries_buffer(self, symbol: str, price: float) -> int:
        """Time-series buffer'a price ekle"""
        if symbol not in self.timeseries_buffer:
            self.timeseries_buffer[symbol] = []
        
        self.timeseries_buffer[symbol].append(price)
        
        # Maximum uzunluk kontrolü
        if len(self.timeseries_buffer[symbol]) > self.timeseries_max_length:
            self.timeseries_buffer[symbol].pop(0)
        
        return len(self.timeseries_buffer[symbol])


    def run(self):
        """Ana bot döngüsü"""
        self.print_banner()
        
        if not self.initialize_modules():
            self.logger.error("❌ Bot başlatılamadı")
            return
        
        self.logger.info("🤖 Bot ana döngüye başlıyor...")
        
        try:
            while True:
                self.cycle_count += 1
                
                data_status = self.data_collector.get_status()
                engine_status = self.detection_engine.get_engine_status()
                high_risk_signals = self.detection_engine.get_high_priority_signals()

                # 📍 MODÜL 4: AI Analysis (her 5 cycle'da bir)
                if self.cycle_count % 3 == 0:
                    asyncio.run(self.run_ai_analysis())

                # 📍 MODÜL 3: Predictive Models (5 dakikada bir)
                current_time = time.time()
                if current_time - self.last_prediction_run > self.prediction_interval:
                    asyncio.run(self.run_prediction_cycle())
                    self.last_prediction_run = current_time                
                    
                # 🐋 Whale summary (her 5 cycle'da bir)
                if self.cycle_count % 5 == 0:
                    self.print_whale_summary()
                    self.last_whale_summary = time.time()

                # 🆕 MODEL BAKIMI
                if self.cycle_count % 50 == 0:
                    self.run_model_maintenance()    
                
                # 🆕 🆕 🆕 PERFORMANCE DASHBOARD EKLENDİ 🆕 🆕 🆕
                # Her 5 cycle'da bir performance dashboard göster
                if self.cycle_count % 5 == 0:
                    if hasattr(self, 'ml_engine') and self.ml_engine:
                        try:
                            print("\n" + "🎯" * 40)
                            print("📊 AI/ML PERFORMANCE DASHBOARD")
                            print("🎯" * 40)
                            
                            # ✅ GÜVENLİ RAPOR ALMA
                            report = self.ml_engine.get_performance_report()
                            
                            # ✅ BASİT VE GÜVENLİ GÖSTERİM
                            if isinstance(report, dict):
                                print(f"📊 Accuracy: {report.get('overall_accuracy', 0):.2%}")
                                print(f"🔢 Predictions: {report.get('total_predictions', 0)}")
                                print(f"✅ Correct: {report.get('correct_predictions', 0)}")
                                
                                # Pattern breakdown (en iyi 3)
                                patterns = report.get('pattern_breakdown', {})