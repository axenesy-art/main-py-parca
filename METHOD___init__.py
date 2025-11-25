    def __init__(self):
        self.setup_logging()
        self.logger = logging.getLogger('LiquidationBot')

        # 📍 MODEL MANAGER KURULUMU - YENİ - BURAYA EKLE
        self.setup_model_manager()

        # 🆕 TRAINING BUFFER
        self.training_buffer = []
        self.max_buffer_size = 50
        print("✅ Training Buffer sistem başlatıldı")

        # 📍 MODÜL 4 KURULUMU
        self.setup_ml_engine()

        try:
            self.ml_engine = MLEngine()
            self.logger.info("✅ MLEngine initialized successfully")
            
            # Enhanced ML features kontrolü
            if hasattr(self.ml_engine, 'lstm_predictor'):
                self.logger.info("✅ LSTM Predictor integrated")
                self.lstm_enabled = True
            else:
                self.lstm_enabled = False
                self.logger.warning("⚠️ LSTM Predictor not available")
            
            # Performance tracking
            if hasattr(self.ml_engine, 'performance_history'):
                self.logger.info("✅ Performance tracking active")
            
            # Enhanced ML flags
            self.enhanced_ml_active = True
            self.prediction_history = []
            
        except Exception as e:
            self.logger.error(f"❌ Enhanced ML initialization failed: {e}")
            # Fallback
            self.ml_engine = MLEngine()
            self.enhanced_ml_active = False
            self.lstm_enabled = False

        # ✅ ML Engine ekle
        if ML_ENGINE_AVAILABLE:
            self.ml_engine = MLEngine()
            print("✅ Advanced AI ML Engine loaded")
        else:
            self.ml_engine = None
            print("⚠️ ML Engine not available")

        # 📍 EXTRA GÜVENLİK - AKILLI MOD
        logging.getLogger('LiquidationDetector').setLevel(logging.WARNING)
        logging.getLogger('OrderBookAnalyzer').setLevel(logging.WARNING) 
        logging.getLogger('WhaleTracker').setLevel(logging.INFO)
        
        # MODÜL 1 Bileşenleri
        self.coin_manager = CoinManager()
        self.data_collector = DataCollector(self.coin_manager)
        
        # MODÜL 2 Bileşenleri
        self.detection_engine = self.setup_detection_engine()
        
        # 🆕 ENTEGRASYON: Data Collector'a Detection Engine'ı bağla
        self.data_collector.set_detection_engine(self.detection_engine)

        self.predictive_models = PredictiveModels()

        # Bot durum değişkenleri
        self.is_running = False
        self.performance_metrics = {}
        self.cycle_count = 0
        self.last_cycle_time = None
        
        # 🆕 🆕 🆕 LSTM ve TIME-SERIES INIT - BUNLARI EKLE:
        self.timeseries_buffer = {}  # {symbol: [price1, price2, ...]}
        self.timeseries_max_length = 100  # Maximum 100 price point
        self.sequence_length = 50  # LSTM sequence length
        
        # 🆕 Training buffer (emin olalım)
        if not hasattr(self, 'training_buffer'):
            self.training_buffer = []
            self.max_buffer_size = 50
        
        # 🆕 ML Engine'de LSTM durumu
        if hasattr(self, 'ml_engine'):
            self.ml_engine.lstm_trained = False
        
        # 🆕 AI Analysis counter (emin olalım)
        if not hasattr(self, 'ml_analysis_count'):
            self.ml_analysis_count = 0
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