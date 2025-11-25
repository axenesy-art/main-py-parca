            else:
                print(f"   • 🔗 Correlation Analysis: ❌ PASİF")

            # 🆕 PATTERN RECOGNITION DURUMU
            if hasattr(self.detection_engine, 'pattern_recognizer'):
                pattern_status = "✅ AKTİF"
                pattern_data = getattr(self.detection_engine.pattern_recognizer, 'detected_patterns', {})
                total_patterns = sum(len(patterns) for patterns in pattern_data.values())
                print(f"   • 🎯 Pattern Recognition: {pattern_status}")
                print(f"   • 📊 Total Patterns: {total_patterns}")
            else:
                print(f"   • 🎯 Pattern Recognition: ❌ PASİF")

            # MODÜL 4 - AI/ML ENGINE DURUMU
            print(f"\n🔸 MODÜL 4 - AI/ML ENGINE:")
            if hasattr(self, 'ml_engine') and self.ml_engine:
                ml_status = "✅ AKTİF"
                analysis_count = getattr(self, 'ml_analysis_count', 0)
                print(f"   • AI/ML Engine: {ml_status}")
                print(f"   • Analiz Sayısı: {analysis_count}")
                print(f"   • 🚨 Anomaly Detection: ✅ ENTEGRE")
                if hasattr(self, 'ml_predictions'):
                    print(f"   • Tahmin Edilen Coin: {len(self.ml_predictions)}")
            else:
                print(f"   • AI/ML Engine: ❌ PASİF")

            # 🆕 EĞİTİM DURUMU
            print(f"\n🤖 AI/ML EĞİTİM DURUMU:")
            if hasattr(self, 'ml_engine') and self.ml_engine:
                print(f"   • Model Durumu: {'✅ EĞİTİMLİ' if self.ml_engine.is_trained else '❌ EĞİTİMSİZ'}")
                print(f"   • AI Cycle: {self.ml_analysis_count}")
                print(f"   • Training Buffer: {len(getattr(self, 'training_buffer', []))} samples")
                
                if hasattr(self, 'training_buffer') and self.training_buffer:
                    print(f"   • OTOMATİK EĞİTİM: {'🔄 BEKLİYOR' if self.ml_analysis_count < 5 else '🚀 HAZIR'}")


            # Risk Dağılımı
            risk_dist = current_results.get('risk_distribution', {})
            print(f"   • Risk Dağılımı:")
            for risk, count in risk_dist.items():
                if count > 0:
                    print(f"     - {risk}: {count} coin")
            
            # ORDER BOOK SUMMARY
            print(f"\n📊 ORDER BOOK SUMMARY (İlk 3 coin):")
            try:
                coins = self.coin_manager.get_top_volume_coins()
                order_book_output = []
                
                for coin in coins[:3]:
                    symbol = coin['symbol']
                    summary = self.detection_engine.get_detection_summary(symbol)
                    if summary:
                        order_book_output.append(f"   • {symbol}:")
                        order_book_output.append(f"     - Signal: {summary.get('order_book_signal', 'N/A')}")
                        order_book_output.append(f"     - Imbalance: {summary.get('imbalance_ratio', 1.0):.2f}x")
                        order_book_output.append(f"     - Support: {summary.get('support_level', 'N/A')}")
                        order_book_output.append(f"     - Resistance: {summary.get('resistance_level', 'N/A')}")
                        order_book_output.append(f"     - Combined Risk: {summary.get('combined_risk_score', 0):.2f}")
                        order_book_output.append("")
                
                for line in order_book_output:
                    print(line)
                    
            except Exception as e:
                print(f"   • Order Book verisi hazır değil: {e}")

            # High Risk Sinyalleri
            if high_risk_signals:
                print(f"\n🚨 YÜKSEK RİSK SİNYALLERİ ({len(high_risk_signals)}):")
                for symbol, signal in list(high_risk_signals.items())[:5]:
                    patterns = signal.patterns
                    risk_info = getattr(signal, 'risk_assessment', {})
                
                    print(f"   • {symbol}:")
                    print(f"     - Risk: {signal.risk_level.value} (Score: {signal.risk_score})")
                    print(f"     - Patternler: {', '.join(patterns)}")

                    anomaly_data = getattr(signal, 'anomaly_data', {})
                    if anomaly_data and anomaly_data.get('anomalies'):
                        anomaly_count = len(anomaly_data['anomalies'])
                        total_score = anomaly_data.get('total_score', 0)
                        print(f"     - 🚨 Anomaly: {anomaly_count} tip (Score: {total_score})")
                    
                        for anomaly in anomaly_data['anomalies'][:2]:
                            anomaly_type = anomaly.get('type', 'UNKNOWN')
                            anomaly_level = anomaly.get('level', 'UNKNOWN')
                            print(f"       🔸 {anomaly_type} - {anomaly_level}")
        
                    correlation_data = getattr(signal, 'correlation_data', {})
                    if correlation_data and not correlation_data.get('error'):
                        btc_corr = correlation_data.get('market_correlation', {}).get('correlation', 0)
                        sector = correlation_data.get('sector_analysis', {}).get('sector', 'UNKNOWN')
                        corr_risk = correlation_data.get('overall_correlation_risk', 0)
                    
                        print(f"     - 🔗 Correlation: BTC={btc_corr:.3f} | Sector={sector}")
                        print(f"     - 📊 Correlation Risk: {corr_risk:.2f}")

                    pattern_data = getattr(signal, 'pattern_data', {})
                    if pattern_data and not pattern_data.get('error'):
                        dominant_pattern = pattern_data.get('dominant_pattern', {})
                        pattern_confidence = pattern_data.get('pattern_confidence', 0)
                        combined_signal = pattern_data.get('combined_analysis', {}).get('combined_signal', 'NEUTRAL')
                    
                        if dominant_pattern:
                            pattern_name = dominant_pattern.get('name', 'UNKNOWN')
                            pattern_type = dominant_pattern.get('type', 'UNKNOWN')
                            pattern_strength = dominant_pattern.get('strength', 'UNKNOWN')
                        
                            print(f"     - 🎯 Dominant Pattern: {pattern_name}")
                            print(f"     - 📈 Pattern Confidence: {pattern_confidence:.2f}")
                            print(f"     - 🎪 Combined Signal: {combined_signal}")

                    if risk_info and hasattr(risk_info, 'get'):
                        if risk_info.get('immediate_risk', False):
                            print(f"     - ⚡ ACİL DURUM: {risk_info.get('recommendation', '')}")
                    elif hasattr(signal, 'immediate_risk') and signal.immediate_risk:
                        print(f"     - ⚡ ACİL DURUM")
            
            # Bot Metrikleri
            uptime_seconds = time.time() - self.start_time
            uptime_str = self.format_uptime(uptime_seconds)
            
            print(f"\n🤖 BOT METRİKLERİ:")
            print(f"   • Çalışma Süresi: {uptime_str}")
            print(f"   • Toplam Cycle: {self.cycle_count}")
            print(f"   • Toplam Alert: {self.total_alerts}")
            print(f"   • Son Cycle: {current_time}")
            
            print("="*80)
            
        except Exception as e:
            self.logger.error(f"Status report error: {e}")

    def format_uptime(self, seconds):
        """Uptime'ı formatla"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    
    # 🧠 MODÜL 4: AI/ML ENGINE ENTEGRASYONU
    def setup_ml_engine(self):
        """AI/ML engine kurulumu - MODEL PERSISTENCE İLE GÜNCELLENDİ"""
        print("🧠 AI/ML Engine kurulumu başlatılıyor...")
        
        try:
            # 🎯 DÜZELTME: ML Engine availability check
            if not ML_ENGINE_AVAILABLE: