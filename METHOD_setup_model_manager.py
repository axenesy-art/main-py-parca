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
