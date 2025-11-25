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