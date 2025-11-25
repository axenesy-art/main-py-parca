            self.ml_predictions = {}
        
        print("✅ LiquidationBot initialized with LSTM support")        


        # 📍 MODEL EĞİTİMİ BAŞLAT
        self.logger.info("🧠 Model eğitimi başlatılıyor...")
        self.predictive_models.initialize_with_synthetic_data()

        self.prediction_interval = 60
        self.last_prediction_run = 0
        


        # Bot durumu
        self.start_time = time.time()
        self.cycle_count = 0
        self.total_alerts = 0
        self.last_whale_summary = time.time()
        
        self.logger.info("🚀 LIQUIDATION BOT v2.0 - MODÜL 1 + MODÜL 2 + MODÜL 3 + MODÜL 4 AKTİF")
        self.logger.info("🧠 PREDICTIVE MODELS EĞİTİLDİ")
        self.logger.info("🤖 AI/ML ENGINE ANOMALY DETECTION ENTEGRE")

    # 📍 BURAYA YENİ METHOD EKLE - setup_detection_engine methodundan ÖNCE
    def setup_model_manager(self):
        """Model Manager kurulumu - YENİ METHOD"""
        try:
            # 🎯 DÜZELTME: Conditional initialization
            if MODEL_MANAGER_AVAILABLE:
                self.model_manager = ModelManager()
                print("✅ Model Manager kuruldu")
                
                # 🆕 BAŞLANGIÇ BACKUP'U AL
                backup_path = self.model_manager.create_backup("initial_setup")
                if backup_path:
                    print(f"✅ İlk backup alındı: {backup_path}")
            else:
                self.model_manager = None
                print("⚠️ Model Manager kullanılamıyor")
                    
        except Exception as e:
            print(f"❌ Model Manager kurulum hatası: {e}")
            self.model_manager = None


    def setup_logging(self):
        """Logging konfigürasyonu - AKILLI MOD"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.StreamHandler(),
                logging.FileHandler('liquidation_bot.log', encoding='utf-8')
            ]
        )
        
        # 📍 AKILLI MOD AKTİF
        logging.getLogger('LiquidationDetector').setLevel(logging.WARNING)
        logging.getLogger('OrderBookAnalyzer').setLevel(logging.WARNING)
        logging.getLogger('WhaleTracker').setLevel(logging.INFO)
        logging.getLogger('AnomalyDetector').setLevel(logging.WARNING)
        logging.getLogger('CorrelationAnalyzer').setLevel(logging.WARNING)
        logging.getLogger('PatternRecognizer').setLevel(logging.WARNING)
        
        # 📍 BOT'un önemli mesajları INFO kalsın
        logging.getLogger('LiquidationBot').setLevel(logging.INFO)
        logging.getLogger('CoinManager').setLevel(logging.INFO)
        logging.getLogger('DataCollector').setLevel(logging.INFO)
        logging.getLogger('DetectionEngine').setLevel(logging.INFO)
        logging.getLogger('PredictiveModels').setLevel(logging.INFO)

    def setup_detection_engine(self) -> DetectionEngine:
        """MODÜL 2 Detection Engine kurulumu - ML ENTEGRE"""
        config = DetectionConfig(
            mode=DetectionMode.HYBRID,
            scan_interval=30.0,
            batch_size=10,
            max_concurrent=5,
            risk_threshold=RiskLevel.MEDIUM,
            enable_whale_detection=True,
            enable_cascade_analysis=True,
            enable_pattern_recognition=True,
            alert_on_high_risk=True,
            alert_on_extreme_risk=True
        )
        
        engine = DetectionEngine(self.coin_manager, self.data_collector, config)
        
        # 🎯 KRİTİK DÜZELTME: ML Engine'i detection engine'a bağla
        if hasattr(self, 'ml_engine') and self.ml_engine is not None:
            engine.ml_engine = self.ml_engine
            self.logger.info("✅ ML Engine detection engine'a bağlandı")
        else:
            self.logger.warning("⚠️ ML Engine not available for detection engine")
        
        # Alert callback'i kaydet
        engine.register_alert_callback(self.handle_alert)
        
        # Error callback'i kaydet
        engine.register_error_callback(self.handle_error)
        
        self.logger.info("✅ MODÜL 2 - Detection Engine kuruldu (AI Entegre)")
        return engine

    def handle_alert(self, alert):
        """Alert callback handler"""
        self.total_alerts += 1
        
        alert_message = f"""
🚨 LIQUIDATION ALERT #{self.total_alerts}
📊 Symbol: {alert['symbol']}
⚡ Type: {alert['alert_type']}
🎯 Risk: {alert['risk_level']} (Score: {alert['risk_score']})
📈 Patterns: {', '.join(alert['patterns'])}
💬 Message: {alert['message']}
⏰ Time: {datetime.fromtimestamp(alert['timestamp']).strftime('%H:%M:%S')}
        """
        
        self.logger.warning(alert_message)
        
        # Konsola da yazdır
        print("🔔 YENİ ALERT GELDİ! Detaylar için log dosyasını kontrol edin.")

    def handle_error(self, error_info):
        """Error callback handler"""
        error_message = f"""
❌ BOT ERROR
🔧 Type: {error_info['type']}
📝 Message: {error_info['message']}
⏰ Time: {datetime.fromtimestamp(error_info['timestamp']).strftime('%H:%M:%S')}
        """
        
        self.logger.error(error_message)

    def print_whale_summary(self):
        """🐋 WHALE ACTIVITY SUMMARY"""
        try:
            whale_summary = {}
            active_symbols = self.coin_manager.get_active_symbols()
            
            for symbol in active_symbols[:10]:
                try:
                    if hasattr(self.detection_engine, 'whale_tracker'):
                        summary = self.detection_engine.whale_tracker.get_whale_summary(symbol)
                        if summary and summary.get('total_whale_alerts', 0) > 0:
                            whale_summary[symbol] = summary
                except Exception as e:
                    continue
            