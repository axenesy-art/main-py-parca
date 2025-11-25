            if whale_summary:
                print(f"\n{'='*60}")
                print(f"🐋 WHALE ACTIVITY SUMMARY - {datetime.now().strftime('%H:%M:%S')}")
                print(f"{'='*60}")
                
                for symbol, summary in list(whale_summary.items())[:5]:
                    pressure_emoji = "📈" if summary.get('net_pressure', 0) > 0 else "📉" if summary.get('net_pressure', 0) < 0 else "➡️"
                    print(f"   {symbol:12} | {pressure_emoji} Net: {summary.get('net_pressure', 0):2d} "
                          f"| Buy: {summary.get('buy_pressure', 0)} / Sell: {summary.get('sell_pressure', 0)} "
                          f"| Total: {summary.get('total_whale_alerts', 0)}")
                    
                    recent_alerts = summary.get('recent_alerts', [])
                    for alert in recent_alerts[-2:]:
                        alert_type = getattr(alert, 'alert_type', 'UNKNOWN')
                        size = getattr(alert, 'size', 0)
                        print(f"        🔸 {alert_type}: ${size:,.0f}")
                
                print(f"{'='*60}")
            else:
                print(f"\n🐋 WHALE SUMMARY: No significant whale activity detected")
                
        except Exception as e:
            print(f"\n🐋 WHALE SUMMARY ERROR: {e}")

    def print_banner(self):
        """Bot banner'ını yazdır"""
        banner = """
    ╔════════════════════════════════════════════════════════════════╗
    ║                    LIQUIDATION BOT v2.0                        ║
    ║              MODÜL 1 + MODÜL 2 + MODÜL 3 + MODÜL 4            ║
    ║        🚀 Real-time Liquidation + Order Book Detection        ║
    ║                🐋 WHALE TRACKING AKTİF                        ║
    ║                🚨 ANOMALY DETECTION AKTİF                     ║
    ║               🔗 CORRELATION ANALYSIS AKTİF                   ║
    ║                🎯 PATTERN RECOGNITION AKTİF                   ║
    ║                🤖 AI/ML ENGINE ANOMALY ENTEGRE                ║
    ╚════════════════════════════════════════════════════════════════╝
        """
        print(banner)

    def print_status_report(self, data_status, engine_status, high_risk_signals):
        """Detaylı durum raporu - MODEL PERSISTENCE EKLENDİ"""
        try:
            time.sleep(0.1)
            
            current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            print("\n" + "="*80)
            print(f"📊 LIQUIDATION BOT DURUM RAPORU - {current_time}")
            print("="*80)
            
            # MODÜL 1 - Data Collector Durumu
            print("🔸 MODÜL 1 - DATA COLLECTOR:")
            print(f"   • Aktif Coinler: {len(data_status.get('active_symbols', []))}")
            print(f"   • Son Güncelleme: {data_status.get('last_update', 'N/A')}")
            print(f"   • Bağlantı Durumu: {data_status.get('connection_status', 'N/A')}")
            print(f"   • WebSocket Durumu: {data_status.get('websocket_status', 'N/A')}")
            print(f"   • Detection Engine: {'✅ Bağlı' if data_status.get('detection_engine_connected') else '❌ Bağlı Değil'}")
            
            # MODÜL 2 - Detection Engine Durumu
            engine_metrics = engine_status.get('metrics', {})
            current_results = engine_status.get('current_results', {})
            
            print(f"\n🔸 MODÜL 2 - DETECTION ENGINE:")
            print(f"   • Engine Durumu: {engine_status.get('status', 'N/A')}")
            print(f"   • Taranan Coinler: {current_results.get('total_symbols', 0)}")
            print(f"   • 🚨 High Risk Sinyaller: {current_results.get('high_risk_signals', 0)}")
            print(f"   • 🚨 ANOMALY DETECTION: ✅ AKTİF")
            print(f"   • Toplam Tespit: {engine_metrics.get('total_detections', 0)}")
            print(f"   • Son Scan Süresi: {engine_metrics.get('last_scan_duration', 0):.2f}s")
            print(f"   • Ort. İşlem Süresi: {engine_metrics.get('avg_processing_time', 0):.3f}s")

            # 🆕 BURAYA MODEL PERSISTENCE DURUMU EKLE - MODÜL 2'den SONRA
            print(f"\n🔸 MODEL PERSISTENCE:")
            if hasattr(self, 'ml_engine') and self.ml_engine:
                model_status = self.ml_engine.get_model_status()
                print(f"   • Eğitim Durumu: {'✅ EĞİTİMLİ' if model_status['is_trained'] else '❌ EĞİTİMSİZ'}")
                print(f"   • Modeller: {model_status['models_loaded']} yüklü")
                print(f"   • Scaler'lar: {model_status['scalers_loaded']} yüklü") 
                print(f"   • LSTM: {'✅ AKTİF' if model_status['lstm_trained'] else '❌ PASİF'}")
                print(f"   • AI Analiz Sayısı: {self.ml_analysis_count}")
                
                # Model dosya durumu
                existing_files = sum(1 for f in model_status.get('model_files', []) if f['exists'])
                total_files = len(model_status.get('model_files', []))
                print(f"   • Dosya Durumu: {existing_files}/{total_files} mevcut")
            else:
                print(f"   • ML Engine: ❌ KURULMAMIŞ")

            # 🆕 CONFIDENCE CALIBRATION RAPORU
            print(f"\n🎯 CONFIDENCE CALIBRATION:")
            if hasattr(self, 'ml_engine') and self.ml_engine:
                calibration_report = self.ml_engine.get_calibration_report()
                
                if 'error' not in calibration_report:
                    print(f"   • Toplam Tahmin: {calibration_report['total_predictions']}")
                    print(f"   • Genel Accuracy: {calibration_report['overall_accuracy']:.1%}")
                    print(f"   • Calibration Threshold: {calibration_report['calibration_threshold']}")
                    
                    # Confidence bin accuracy
                    bin_acc = calibration_report['confidence_bin_accuracy']
                    print(f"   • Confidence Accuracy:")
                    for bin_name, accuracy in bin_acc.items():
                        if accuracy > 0:
                            print(f"     - {bin_name}: {accuracy:.1%}")
                else:
                    print(f"   • Calibration Data: {calibration_report['error']}")
            else:
                print(f"   • ML Engine: ❌ KURULMAMIŞ")   
            
            # 🆕 BURAYA MODEL MANAGER DURUMU EKLE
            print(f"\n🔸 MODEL MANAGER:")
            if hasattr(self, 'model_manager') and self.model_manager:
                backups = self.model_manager.list_backups()
                print(f"   • Backup Sayısı: {len(backups)}")
                if backups:
                    latest_backup = backups[0]
                    backup_age = (datetime.now() - latest_backup['created']).total_seconds() / 60
                    print(f"   • Son Backup: {latest_backup['name']} ({backup_age:.1f} dakika önce)")
                    print(f"   • Son Backup Boyutu: {latest_backup['size'] / (1024*1024):.2f} MB")
                else:
                    print(f"   • Son Backup: ⚠️ HENÜZ YOK")
            else:
                print(f"   • Model Manager: ❌ KURULMAMIŞ")

            
            # 🐋 Whale Tracking Durumu
            if hasattr(self.detection_engine, 'whale_tracker'):
                whale_status = "✅ AKTİF"
            else:
                whale_status = "❌ PASİF"
            print(f"   • 🐋 Whale Tracking: {whale_status}")

            # 🆕 ANOMALY DETECTION DURUMU
            if hasattr(self.detection_engine, 'anomaly_detector'):
                anomaly_status = "✅ AKTİF"
                anomaly_scores = getattr(self.detection_engine.anomaly_detector, 'anomaly_scores', {})
                high_anomaly_count = len([score for score in anomaly_scores.values() if score > 40])
                print(f"   • 🚨 Anomaly Detection: {anomaly_status}")
                print(f"   • 🔥 High Anomaly: {high_anomaly_count} coin")
            else:
                print(f"   • 🚨 Anomaly Detection: ❌ PASİF")
            
            # 🆕 CORRELATION ANALYSIS DURUMU
            if hasattr(self.detection_engine, 'correlation_analyzer'):
                correlation_status = "✅ AKTİF"
                price_history = getattr(self.detection_engine.correlation_analyzer, 'price_history', {})
                tracked_coins = len([s for s in price_history.keys() if len(price_history[s]) > 0])
                print(f"   • 🔗 Correlation Analysis: {correlation_status}")
                print(f"   • 📈 Tracked Coins: {tracked_coins}")