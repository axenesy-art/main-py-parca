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