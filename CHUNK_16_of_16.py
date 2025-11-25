                return report
            except Exception as e:
                return {"error": f"Performance report failed: {e}"}
        return {"error": "ML Engine not available"}

    def print_ai_status(self):
        """AI sistem durumunu göster"""
        if self.ml_engine:
            print("\n" + "="*50)
            print("🧠 ADVANCED AI SYSTEM STATUS")
            print("="*50)
            
            report = self.get_ai_performance_report()
            if 'advanced_ai_report' in report:
                ai_report = report['advanced_ai_report']
                print(f"✅ AI Accuracy: {ai_report.get('overall_accuracy', 'N/A')}%")
                print(f"📊 Total Predictions: {ai_report.get('total_predictions', 0)}")
                print(f"🎯 Pattern Recognition: ACTIVE")
            else:
                print("📊 Performance Report:", report)
        else:
            print("❌ AI System: NOT AVAILABLE")

# ✅ TEST FONKSİYONU - main.py SONUNA EKLE
def test_ai_integration():
    """AI entegrasyon testi - LiquidationBot ile"""
    print("\n" + "="*60)
    print("🧠 AI INTEGRATION TEST - LiquidationBot")
    print("="*60)
    
    # Bot oluştur
    from coin_manager import CoinManager
    coin_manager = CoinManager()
    bot = LiquidationBot(coin_manager)  # ← LiquidationBot kullan
    
    print("✅ Liquidation Bot created with AI Integration")
    
    # Test için bir coin seç
    test_symbols = ["BTCUSDT", "ETHUSDT"]
    
    for symbol in test_symbols:
        print(f"\n🔍 Testing {symbol}...")
        
        try:
            # Gerçek price data al
            price_data = bot.data_collector.get_price_data(symbol)
            
            if price_data and len(price_data) > 50:
                print(f"   📊 Price data loaded: {len(price_data)} points")
                
                # AI analiz test
                ai_result = bot.analyze_with_ai(symbol, price_data)
                
                if ai_result:
                    print(f"   ✅ AI Analysis Successful")
                    print(f"   🎯 Pattern: {ai_result['pattern']}")
                    print(f"   📈 Confidence: {ai_result['confidence']:.2f}")
                else:
                    print(f"   ❌ AI Analysis Failed")
                
            else:
                print(f"   ❌ Insufficient price data for {symbol}")
                
        except Exception as e:
            print(f"   ❌ Test failed for {symbol}: {e}")
    
    # AI performance raporu
    print("\n" + "="*50)
    print("📊 AI PERFORMANCE REPORT")
    print("="*50)
    
    performance_report = bot.get_ai_performance_report()
    print("Performance Details:", performance_report)
    
    print("\n🎉 AI INTEGRATION TEST COMPLETED!")
    return bot






def main():
    """Ana fonksiyon"""
    bot = LiquidationBot()
    
    try:
        # 🧠 NEURAL NETWORK STATUS KONTROLÜ
        print("\n" + "="*60)
        print("🧠 CHECKING NEURAL NETWORK STATUS...")
        print("="*60)
        bot.check_neural_network_status()
        
        # Ana döngüyü başlat
        print("\n" + "="*60)
        print("🚀 STARTING MAIN BOT LOOP...")
        print("="*60)
        bot.run()

        # AI entegrasyon testi
        bot = test_advanced_ai_integration()
    
        # AI durumunu göster
        bot.print_ai_status()
            
    except Exception as e:
        logging.error(f"❌ Kritik hata: {str(e)}")
        if hasattr(bot, 'shutdown'):
            bot.shutdown()
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()