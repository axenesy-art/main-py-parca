    def check_neural_network_status(self):
        """Neural network durumunu kontrol et"""
        try:
            if not hasattr(self, 'ml_engine') or self.ml_engine is None:
                print("❌ ML Engine not initialized")
                return None
            
            status = {
                'neural_networks_available': self.ml_engine.neural_networks is not None,
                'use_neural_nets': getattr(self.ml_engine, 'use_neural_nets', False),
                'neural_networks_trained': False,
                'neural_net_models': [],
                'neural_net_directory': 'ml_models/neural_nets'
            }
            
            if self.ml_engine.neural_networks:
                status['neural_networks_trained'] = self.ml_engine.neural_networks.is_trained
                status['neural_net_models'] = list(self.ml_engine.neural_networks.models.keys())
            
            print("="*50)
            print("🧠 NEURAL NETWORK STATUS")
            print("="*50)
            print(f"✅ Available: {status['neural_networks_available']}")
            print(f"🎯 Enabled: {status['use_neural_nets']}")
            print(f"🏋️ Trained: {status['neural_networks_trained']}")
            print(f"📊 Models: {status['neural_net_models']}")
            print(f"📁 Directory: {status['neural_net_directory']}")
            print("="*50)
            
            return status
            
        except Exception as e:
            print(f"❌ Neural network status check error: {e}")
            return None
        
    # 🆕 🧠 BU METHODU DA EKLE