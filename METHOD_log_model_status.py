    def log_model_status(self, status):
        """Model durumunu logla - YENİ METHOD"""
        try:
            print("\n" + "="*50)
            print("🤖 MODEL PERSISTENCE DURUMU")
            print("="*50)
            
            print(f"📊 Eğitim Durumu: {'✅ EĞİTİMLİ' if status['is_trained'] else '❌ EĞİTİMSİZ'}")
            print(f"🔢 Yüklenen Modeller: {status['models_loaded']}")
            print(f"⚖️ Yüklenen Scaler'lar: {status['scalers_loaded']}")
            print(f"🧠 LSTM Durumu: {'✅ EĞİTİMLİ' if status['lstm_trained'] else '❌ EĞİTİMSİZ'}")
            print(f"🚨 Anomaly Detector: {'✅ AKTİF' if status['anomaly_detector'] else '❌ PASİF'}")
            
            print(f"\n📁 MODEL DOSYALARI:")
            for file_info in status.get('model_files', []):
                status_emoji = "✅" if file_info['exists'] else "❌"
                size_mb = file_info['size'] / (1024 * 1024) if file_info['exists'] and file_info['size'] > 0 else 0
                print(f"   {status_emoji} {file_info['file']}: {size_mb:.2f} MB")
            
            print("="*50)
            
        except Exception as e:
            print(f"❌ Model status loglama hatası: {e}")

    # 🆕 🆕 🆕 BU METHODU EKLE: 🆕 🆕 🆕