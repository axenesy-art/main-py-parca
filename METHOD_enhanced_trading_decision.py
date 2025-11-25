    def enhanced_trading_decision(self, symbol, liquidation_data, price_data):
        """Gelişmiş trading kararı - AI + Liquidation kombinasyonu"""
        print(f"\n🔍 Analyzing {symbol} with Advanced AI...")
        
        # 1. Önce mevcut liquidation analysis'i al
        liquidation_decision = self.analyze_liquidation_clusters(symbol, liquidation_data)
        print(f"   Liquidation Analysis: {liquidation_decision}")
        
        # 2. AI pattern analysis ekle
        ai_prediction = self.analyze_with_ai(symbol, price_data)
        
        final_decision = liquidation_decision
        confidence_boost = 1.0
        
        if ai_prediction and ai_prediction.get('confidence', 0) > 0.5:
            ai_decision = ai_prediction.get('trading_decision', 'HOLD')
            ai_confidence = ai_prediction.get('confidence', 0)
            
            print(f"   AI Analysis: {ai_decision} (Confidence: {ai_confidence:.2f})")
            
            # AI + Liquidation kombinasyonu
            if ai_confidence > 0.7:  # Yüksek güven
                if ai_decision == 'BUY':
                    final_decision = f"STRONG_BUY_AI_CONFIRMED"
                    confidence_boost = 1.3
                elif ai_decision == 'SELL':
                    final_decision = f"STRONG_SELL_AI_CONFIRMED" 
                    confidence_boost = 1.3
                    
            elif ai_confidence > 0.6:  # Orta güven
                if ai_decision == 'BUY':
                    final_decision = f"MODERATE_BUY_AI"
                    confidence_boost = 1.1
                elif ai_decision == 'SELL':
                    final_decision = f"MODERATE_SELL_AI"
                    confidence_boost = 1.1
        
        print(f"   🎯 FINAL DECISION: {final_decision}")
        return final_decision, confidence_boost