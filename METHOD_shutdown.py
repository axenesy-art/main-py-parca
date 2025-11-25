    def shutdown(self):
        """Bot'u güvenli kapat"""
        self.logger.info("🛑 Bot kapatılıyor...")
        
        try:
            if hasattr(self, 'detection_engine'):
                self.detection_engine.stop_engine()
                self.logger.info("✅ Detection Engine durduruldu")
            
            if hasattr(self, 'data_collector'):
                self.data_collector.close()
                self.logger.info("✅ WebSocket bağlantısı kapatıldı")

            # 🆕 SON MODEL KAYDI - BU 3 SATIRI EKLE
            if hasattr(self, 'ml_engine') and self.ml_engine and self.ml_engine.is_trained:
                self.ml_engine.auto_save_models("shutdown")
                print("✅ Son model kaydı yapıldı")    
            
            uptime = time.time() - self.start_time
            self.logger.info(f"📊 Bot kapatıldı - Çalışma Süresi: {self.format_uptime(uptime)}")
            self.logger.info(f"📈 Toplam Cycle: {self.cycle_count}, Toplam Alert: {self.total_alerts}")
            
        except Exception as e:
            self.logger.error(f"❌ Kapatma hatası: {str(e)}")
        
        print("\n👋 Bot kapatıldı. Log dosyasını kontrol etmeyi unutmayın!")
