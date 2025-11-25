    def handle_alert(self, alert):
        """Alert callback handler"""
        self.total_alerts += 1
        
        alert_message = f"""
🚨 LIQUIDATION ALERT #{self.total_alerts}
📊 Symbol: {alert['symbol']}
⚡ Type: {alert['alert_type']}
🎯 Risk: {alert['risk_level']} (Score: {alert['risk_score']})
📈 Patterns: {', '.join(alert['patterns'])}
💬 Message: {alert['message']}
⏰ Time: {datetime.fromtimestamp(alert['timestamp']).strftime('%H:%M:%S')}
        """
        
        self.logger.warning(alert_message)
        
        # Konsola da yazdır
        print("🔔 YENİ ALERT GELDİ! Detaylar için log dosyasını kontrol edin.")