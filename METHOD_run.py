    def run(self):
        """Ana bot döngüsü"""
        self.print_banner()
        
        if not self.initialize_modules():
            self.logger.error("❌ Bot başlatılamadı")
            return
        
        self.logger.info("🤖 Bot ana döngüye başlıyor...")
        
        try:
            while True:
                self.cycle_count += 1
                
                data_status = self.data_collector.get_status()
                engine_status = self.detection_engine.get_engine_status()
                high_risk_signals = self.detection_engine.get_high_priority_signals()

                # 📍 MODÜL 4: AI Analysis (her 5 cycle'da bir)
                if self.cycle_count % 3 == 0:
                    asyncio.run(self.run_ai_analysis())

                # 📍 MODÜL 3: Predictive Models (5 dakikada bir)
                current_time = time.time()
                if current_time - self.last_prediction_run > self.prediction_interval:
                    asyncio.run(self.run_prediction_cycle())
                    self.last_prediction_run = current_time                
                    
                # 🐋 Whale summary (her 5 cycle'da bir)
                if self.cycle_count % 5 == 0:
                    self.print_whale_summary()
                    self.last_whale_summary = time.time()

                # 🆕 MODEL BAKIMI
                if self.cycle_count % 50 == 0:
                    self.run_model_maintenance()    
                
                # 🆕 🆕 🆕 PERFORMANCE DASHBOARD EKLENDİ 🆕 🆕 🆕
                # Her 5 cycle'da bir performance dashboard göster
                if self.cycle_count % 5 == 0:
                    if hasattr(self, 'ml_engine') and self.ml_engine:
                        try:
                            print("\n" + "🎯" * 40)
                            print("📊 AI/ML PERFORMANCE DASHBOARD")
                            print("🎯" * 40)
                            
                            # ✅ GÜVENLİ RAPOR ALMA
                            report = self.ml_engine.get_performance_report()
                            
                            # ✅ BASİT VE GÜVENLİ GÖSTERİM
                            if isinstance(report, dict):
                                print(f"📊 Accuracy: {report.get('overall_accuracy', 0):.2%}")
                                print(f"🔢 Predictions: {report.get('total_predictions', 0)}")
                                print(f"✅ Correct: {report.get('correct_predictions', 0)}")
                                
                                # Pattern breakdown (en iyi 3)
                                patterns = report.get('pattern_breakdown', {})
                                if patterns:
                                    print(f"\n🎨 TOP PATTERNS:")
                                    valid_patterns = [(p, d) for p, d in patterns.items() if isinstance(d, dict) and d.get('total', 0) >= 2]
                                    valid_patterns.sort(key=lambda x: x[1].get('rate', 0), reverse=True)
                                    
                                    for pattern, data in valid_patterns[:3]:
                                        rate = data.get('rate', 0)
                                        print(f"   {pattern}: {rate:.2%}")
                            
                            print("🎯" * 40 + "\n")
                            
                        except Exception as e:
                            print(f"⚠️ Dashboard error: {e}")
                # 🆕 🆕 🆕 PERFORMANCE DASHBOARD SONU 🆕 🆕 🆕
                
                self.print_status_report(data_status, engine_status, high_risk_signals)
                
                if self.cycle_count % 120 == 0:
                    self.logger.info("🔄 Coin listesi güncelleniyor...")
                    self.coin_manager.auto_refresh_coins()
                
                time.sleep(20)
                
        except KeyboardInterrupt:
            self.shutdown()
        except Exception as e:
            self.logger.error(f"❌ Ana döngü hatası: {str(e)}")
            self.shutdown()