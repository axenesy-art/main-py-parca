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

    def run_model_maintenance(self):
        """Model bakım işlemleri - YENİ METHOD"""
        try:
            if not hasattr(self, 'model_manager') or not self.model_manager:
                return
                
            print("🔧 Model bakım işlemleri başlatılıyor...")
            
            # Backup oluştur
            backup_path = self.model_manager.create_backup("scheduled_maintenance")
            if backup_path:
                print(f"✅ Bakım backup'u oluşturuldu: {backup_path}")
            
            # Eski backup'ları temizle
            deleted_count = self.model_manager.cleanup_old_backups(keep_count=3)
            if deleted_count > 0:
                print(f"🧹 {deleted_count} eski backup temizlendi")
            
            # Model durumunu kontrol et
            if hasattr(self, 'ml_engine'):
                model_status = self.ml_engine.get_model_status()
                print(f"📊 Model sağlık durumu: {model_status['models_loaded']} model yüklü")
            
            print("✅ Model bakım işlemleri tamamlandı")
            
        except Exception as e:
            print(f"❌ Model bakım hatası: {e}")

    def shutdown(self):
        """Bot'u güvenli kapat"""
        self.logger.info("🛑 Bot kapatılıyor...")
        
        try:
            if hasattr(self, 'detection_engine'):
                self.detection_engine.stop_engine()
                self.logger.info("✅ Detection Engine durduruldu")
            
            if hasattr(self, 'data_collector'):
                self.data_collector.close()
                self.logger.info("✅ WebSocket bağlantısı kapatıldı")

            # 🆕 SON MODEL KAYDI - BU 3 SATIRI EKLE
            if hasattr(self, 'ml_engine') and self.ml_engine and self.ml_engine.is_trained:
                self.ml_engine.auto_save_models("shutdown")
                print("✅ Son model kaydı yapıldı")    
            
            uptime = time.time() - self.start_time
            self.logger.info(f"📊 Bot kapatıldı - Çalışma Süresi: {self.format_uptime(uptime)}")
            self.logger.info(f"📈 Toplam Cycle: {self.cycle_count}, Toplam Alert: {self.total_alerts}")
            
        except Exception as e:
            self.logger.error(f"❌ Kapatma hatası: {str(e)}")
        
        print("\n👋 Bot kapatıldı. Log dosyasını kontrol etmeyi unutmayın!")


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

    def get_ai_performance_report(self):
        """AI performance raporu"""
        if self.ml_engine:
            try:
                report = self.ml_engine.get_performance_report()