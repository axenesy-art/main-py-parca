import time
from typing import Dict, List, Optional
import asyncio
import sys
import logging
import random
from datetime import datetime
import time

import traceback
import sys
import logging




try:
    from config import BINANCE_FUTURES_URL, TOP_COINS_LIMIT, REFRESH_INTERVAL
    from coin_manager import CoinManager
    from data_collector import DataCollector
    from detection_engine import DetectionEngine, DetectionConfig, DetectionMode, RiskLevel
    from predictive_models import PredictiveModels
    from feature_engineer import FeatureEngineer
    
    # 🎯 KRİTİK DÜZELTME: Conditional imports with error handling
    try:
        from ml_engine import MLEngine
        ML_ENGINE_AVAILABLE = True
        print("✅ MLEngine successfully imported")
    except ImportError as e:
        print(f"⚠️ MLEngine import failed: {e}")
        ML_ENGINE_AVAILABLE = False

    try:
        from model_manager import ModelManager
        MODEL_MANAGER_AVAILABLE = True
        print("✅ ModelManager successfully imported")
    except ImportError as e:
        print(f"⚠️ ModelManager import failed: {e}")
        MODEL_MANAGER_AVAILABLE = False

    try:
        from neural_networks import NeuralNetworkModels
        NEURAL_NETWORKS_AVAILABLE = True
        print("✅ NeuralNetworkModels successfully imported")
    except ImportError as e:
        print(f"⚠️ NeuralNetworkModels import failed: {e}")
        NEURAL_NETWORKS_AVAILABLE = False
        
except ImportError as e:
    print(f"❌ Critical import failed: {e}")
    sys.exit(1)

print("🚀 All modules imported successfully!")

class LiquidationBot:
    """
    ANA BOT SINIFI - MODÜL 1 + MODÜL 2 + MODÜL 3 + MODÜL 4 ENTEGRE
    """
    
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