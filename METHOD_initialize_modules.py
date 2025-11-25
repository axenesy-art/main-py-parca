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