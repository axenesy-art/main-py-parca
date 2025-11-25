    def run_model_maintenance(self):
        """Model bakım işlemleri - YENİ METHOD"""
        try:
            if not hasattr(self, 'model_manager') or not self.model_manager:
                return
                
            print("🔧 Model bakım işlemleri başlatılıyor...")
            
            # Backup oluştur
            backup_path = self.model_manager.create_backup("scheduled_maintenance")
            if backup_path:
                print(f"✅ Bakım backup'u oluşturuldu: {backup_path}")
            
            # Eski backup'ları temizle
            deleted_count = self.model_manager.cleanup_old_backups(keep_count=3)
            if deleted_count > 0:
                print(f"🧹 {deleted_count} eski backup temizlendi")
            
            # Model durumunu kontrol et
            if hasattr(self, 'ml_engine'):
                model_status = self.ml_engine.get_model_status()
                print(f"📊 Model sağlık durumu: {model_status['models_loaded']} model yüklü")
            
            print("✅ Model bakım işlemleri tamamlandı")
            
        except Exception as e:
            print(f"❌ Model bakım hatası: {e}")