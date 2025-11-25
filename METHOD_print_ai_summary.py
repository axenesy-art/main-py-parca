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
        
        if buy_signals or sell_signals:
            print(f"\n💡 AL/SAT ÖNERİLERİ:")
            if buy_signals:
                buy_signals.sort(key=lambda x: x[1], reverse=True)
                print(f"   🟢 AL: {', '.join([s[0] for s in buy_signals[:3]])}")
            if sell_signals:
                sell_signals.sort(key=lambda x: x[1], reverse=True)
                print(f"   🔴 SAT: {', '.join([s[0] for s in sell_signals[:3]])}")
        
        total_coins = len(all_predictions)
        if total_coins > 0:
            up_coins = len([p for p in all_predictions if p[2] == 'UP'])
            down_coins = len([p for p in all_predictions if p[2] == 'DOWN'])
            market_bias = "YUKARI" if up_coins > down_coins else "AŞAĞI" if down_coins > up_coins else "NÖTR"
            
            print(f"\n📊 PİYASA ANALİZİ:")
            print(f"   📈 Yukarı: {up_coins}/{total_coins} coin")
            print(f"   📉 Aşağı: {down_coins}/{total_coins} coin") 
            print(f"   🧭 Genel Eğilim: {market_bias}")
        
        print("="*70)