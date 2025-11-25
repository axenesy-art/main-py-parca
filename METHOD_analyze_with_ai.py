    def analyze_with_ai(self, symbol, price_data):
        """AI ile advanced pattern analysis"""
        if self.ml_engine and price_data and len(price_data) > 50:
            try:
                prediction = self.ml_engine.predict_with_advanced_ai(symbol, price_data)
                
                # Log the AI prediction
                print(f"🎯 AI Analysis for {symbol}:")
                print(f"   Pattern: {prediction.get('pattern', 'N/A')}")
                print(f"   Confidence: {prediction.get('confidence', 0):.3f}")
                print(f"   AI Decision: {prediction.get('trading_decision', 'N/A')}")
                print(f"   Source: {prediction.get('source', 'N/A')}")
                
                return prediction
                
            except Exception as e:
                print(f"❌ AI analysis error for {symbol}: {e}")
        
        return None