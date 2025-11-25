    def enhanced_ml_prediction(self, data):
        """Enhanced ML prediction with all models"""
        try:
            predictions = {}
            
            # 1. Random Forest (mevcut)
            features = self.extract_features(data)
            if 'price_prediction_rf' in self.ml_engine.models:
                rf_pred = self.ml_engine.models['price_prediction_rf'].predict([features])[0]
                predictions['random_forest'] = float(rf_pred)
            
            # 2. LSTM Prediction (yeni - önceki fix)
            if self.lstm_enabled and hasattr(self.ml_engine, 'predict_with_lstm'):
                lstm_data = {
                    'prices': data.get('price_series', [data.get('price', 0)] * 50),
                    'volumes': data.get('volume_series', [data.get('volume', 0)] * 50),
                    'liquidations': data.get('liquidation_series', [0] * 50)
                }
                lstm_pred = self.ml_engine.predict_with_lstm(lstm_data)
                if lstm_pred is not None:
                    predictions['lstm'] = float(lstm_pred[0])
            
            # 3. Ensemble (yeni - önceki fix)
            if len(predictions) >= 2:
                predictions['ensemble'] = sum(predictions.values()) / len(predictions)
            
            # 4. Best prediction selection
            best_prediction = predictions.get('ensemble') or predictions.get('lstm') or predictions.get('random_forest')
            
            # 5. Performance tracking (yeni - önceki fix)
            if hasattr(self.ml_engine, 'performance_history'):
                self.ml_engine.performance_history.append({
                    'timestamp': self.get_current_timestamp(),
                    'predictions': predictions,
                    'best_prediction': best_prediction,
                    'symbol': data.get('symbol', 'unknown')
                })
            
            return best_prediction, predictions
            
        except Exception as e:
            self.logger.error(f"❌ Enhanced ML prediction failed: {e}")
            # Fallback to basic RF
            if 'price_prediction_rf' in self.ml_engine.models:
                fallback_pred = self.ml_engine.models['price_prediction_rf'].predict([features])[0]
                return float(fallback_pred), {'fallback_rf': float(fallback_pred)}
            return None, {}
