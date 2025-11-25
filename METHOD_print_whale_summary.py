    def print_whale_summary(self):
        """🐋 WHALE ACTIVITY SUMMARY"""
        try:
            whale_summary = {}
            active_symbols = self.coin_manager.get_active_symbols()
            
            for symbol in active_symbols[:10]:
                try:
                    if hasattr(self.detection_engine, 'whale_tracker'):
                        summary = self.detection_engine.whale_tracker.get_whale_summary(symbol)
                        if summary and summary.get('total_whale_alerts', 0) > 0:
                            whale_summary[symbol] = summary
                except Exception as e:
                    continue
            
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