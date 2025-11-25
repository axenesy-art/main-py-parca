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
