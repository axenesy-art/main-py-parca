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