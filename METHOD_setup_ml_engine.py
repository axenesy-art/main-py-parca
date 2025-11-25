    def setup_ml_engine(self):
        """AI/ML engine kurulumu - MODEL PERSISTENCE İLE GÜNCELLENDİ"""
        print("🧠 AI/ML Engine kurulumu başlatılıyor...")
        
        try:
            # 🎯 DÜZELTME: ML Engine availability check
            if not ML_ENGINE_AVAILABLE:
                print("❌ ML Engine not available - skipping setup")
                self.ml_engine = None
                return
                
            from feature_engineer import FeatureEngineer
            from ml_engine import MLEngine
            
            self.feature_engineer = FeatureEngineer()
            self.ml_engine = MLEngine()
            self.ml_predictions = {}
            self.ml_analysis_count = 0

            # Model durumunu kontrol et
            if hasattr(self.ml_engine, 'get_model_status'):
                model_status = self.ml_engine.get_model_status()
                self.log_model_status(model_status)

            # AI modelleri kur
            import asyncio
            asyncio.run(self.ml_engine.setup_models())
            
            print("✅ AI/ML Engine kurulumu tamamlandı")
            
        except Exception as e:
            print(f"❌ AI/ML Engine kurulum hatası: {e}")
            self.ml_engine = None
            print("⚠️ AI/ML Engine basit modda çalışacak")

    # 📍 BURAYA YENİ METHOD EKLE - setup_ml_engine methodundan SONRA