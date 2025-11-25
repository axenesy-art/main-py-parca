    def send_enhanced_to_detection(self, ai_results: Dict):
        """Enhanced results'ı detection engine'e gönder"""
        try:
            if not hasattr(self, 'detection_engine') or not self.detection_engine:
                return
                
            enhanced_data = {}
            for symbol, result in ai_results.items():
                enhanced_data[symbol] = {
                    'ml_prediction': result.get('prediction', 'UNKNOWN'),
                    'ml_confidence': result.get('confidence', 0.5),
                    'pattern_analysis': result.get('pattern_analysis', {}),
                    'analysis_type': result.get('analysis_type', 'unknown')
                }
            
            # Detection engine'e enhanced data set et
            if hasattr(self.detection_engine, 'set_enhanced_ml_data'):
                self.detection_engine.set_enhanced_ml_data(enhanced_data)
                print(f"📤 Enhanced ML data sent to detection: {len(enhanced_data)} symbols")
                
        except Exception as e:
            print(f"❌ Error sending enhanced data to detection: {e}")