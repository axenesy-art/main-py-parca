    async def fallback_ai_analysis(self, symbol: str, current_price: float, 
                                liquidation_data: dict, order_book: dict):
        """Fallback AI analizi"""
        try:
            print(f"   🔧 Using fallback analysis for {symbol}")
            
            liquidation_risk = liquidation_data.get('total_risk', 0)
            
            imbalance = 0
            if order_book and 'bids' in order_book and 'asks' in order_book:
                bids = order_book['bids'][:5]
                asks = order_book['asks'][:5]
                if bids and asks:
                    total_bid = sum(bid[1] for bid in bids)
                    total_ask = sum(ask[1] for ask in asks)
                    imbalance = (total_bid - total_ask) / (total_bid + total_ask) if (total_bid + total_ask) > 0 else 0
            
            if liquidation_risk > 70 and imbalance < -0.1:
                confidence = 0.65
                prediction = 'DOWN'
            elif liquidation_risk < 30 and imbalance > 0.1:
                confidence = 0.60
                prediction = 'UP'
            else:
                confidence = 0.55
                prediction = 'UP' if imbalance > 0 else 'DOWN'
            
            fallback_prediction = {
                'prediction': prediction,
                'confidence': confidence,
                'method': 'fallback_rules',
                'liquidation_risk': liquidation_risk,
                'orderbook_imbalance': imbalance
            }
            
            return {
                'symbol': symbol,
                'current_price': current_price,
                'simple_prediction': fallback_prediction,
                'advanced_prediction': {'error': 'fallback_used'},
                'liquidation_risk': liquidation_risk,
                'technical_features_count': 0,
                'market_features_count': 2,
                'timestamp': datetime.now().isoformat(),
                'success': True
            }
            
        except Exception as e:
            print(f"❌ Fallback analysis error for {symbol}: {e}")
            return None

    def print_ai_summary(self):
        """AI analiz özetini yazdır - TAM FIXLENMİŞ"""
        if not hasattr(self, 'ml_predictions') or not self.ml_predictions:
            print("🤖 AI Summary: Henüz analiz yok")
            return
        
        print("\n" + "="*70)
        print("🧠 AI ANALYSIS SUMMARY (ANOMALY DETECTION ENTEGRE)")
        print("="*70)

        # 🆕 CALIBRATION DURUMU
        if hasattr(self, 'ml_engine') and self.ml_engine:
            calibration_report = self.ml_engine.get_calibration_report()
            if 'error' not in calibration_report:
                print(f"📊 Calibration: {calibration_report['total_predictions']} tahmin, "
                    f"{calibration_report['overall_accuracy']:.1%} accuracy")
        
        high_confidence = []
        buy_signals = []
        sell_signals = []
        all_predictions = []
        neutral_signals = []
        anomaly_signals = []
        
        for symbol, data in self.ml_predictions.items():
            confidence = data.get('confidence', 0.5)
            raw_confidence = data.get('raw_confidence', confidence)
            direction = data.get('prediction', 'NEUTRAL')
            anomaly_status = data.get('anomaly_status', '✅ NORMAL')
            anomaly_score = data.get('anomaly_score', 0)
            
            # 🆕 CALIBRATION BİLGİSİ
            calibration_info = ""
            if raw_confidence != confidence:
                calibration_info = f" (Raw: {raw_confidence:.3f})"
            
            if anomaly_status == "🚨 ANOMALY":
                # 🎯 DÜZELTME: 5 değerli tuple
                anomaly_signals.append((symbol, confidence, direction, anomaly_score, calibration_info))
            
            if confidence >= 0.1:
                # 🎯 DÜZELTME: 5 değerli tuple
                all_predictions.append((symbol, confidence, direction, anomaly_status, calibration_info))
                
                if confidence > 0.52:
                    # 🎯 DÜZELTME: 5 değerli tuple
                    high_confidence.append((symbol, confidence, direction, anomaly_status, calibration_info))
                
                if confidence > 0.51:
                    if direction == 'UP':
                        buy_signals.append((symbol, confidence))
                    else:
                        sell_signals.append((symbol, confidence))
                else:
                    neutral_signals.append((symbol, confidence, direction))
        
        # 🆕 ANOMALY SİNYALLERİ GÖSTER
        if anomaly_signals:
            print(f"🚨 ANOMALY DETECTED: {len(anomaly_signals)} coin")
            # 🎯 DÜZELTME: 5 değer unpack
            for symbol, conf, direction, anomaly_score, cal_info in anomaly_signals[:3]:
                print(f"   ⚠️  {symbol}: {direction} (Conf: {conf:.3f}{cal_info}, Anomaly: {anomaly_score:.3f})")
            print()
        
        print(f"📊 Toplam Analiz: {len(self.ml_predictions)} coin")
        print(f"🎯 Yüksek Güven: {len(high_confidence)} coin")
        print(f"🟢 AL Sinyali: {len(buy_signals)} coin") 
        print(f"🔴 SAT Sinyali: {len(sell_signals)} coin")
        print(f"➡️ Nötr Sinyal: {len(neutral_signals)} coin")
        
        if all_predictions:
            all_predictions.sort(key=lambda x: x[1], reverse=True)
            
            print(f"\n📈 TÜM TAHMİNLER (Calibrated Confidence sıralı):")
            # 🎯 DÜZELTME: 5 değer unpack
            for symbol, conf, direction, anomaly_status, cal_info in all_predictions:
                if conf > 0.52:
                    arrow = "🟢" if direction == 'UP' else "🔴"
                elif conf > 0.51:
                    arrow = "📈" if direction == 'UP' else "📉"
                else:
                    arrow = "➡️"
                
                bar_length = int((conf - 0.5) * 20)
                if bar_length > 0:
                    confidence_bar = "█" * bar_length
                else:
                    confidence_bar = "░" * abs(bar_length)
                
                print(f"   {arrow} {symbol:12} {direction:4} ({conf:.3f}{cal_info}) {confidence_bar} {anomaly_status}")
        
        if high_confidence:
            high_confidence.sort(key=lambda x: x[1], reverse=True)
            print(f"\n🔥 EN GÜÇLÜ SİNYALLER:")
            # 🎯 DÜZELTME: 5 değer unpack
            for symbol, conf, direction, anomaly_status, cal_info in high_confidence:
                arrow = "🟢" if direction == 'UP' else "🔴"
                strength = "ÇOK GÜÇLÜ" if conf > 0.6 else "GÜÇLÜ" if conf > 0.55 else "ORTA"
                print(f"   {arrow} {symbol}: {direction} ({(conf*100):.1f}%) - {strength} {anomaly_status}")