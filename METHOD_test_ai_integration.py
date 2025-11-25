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




