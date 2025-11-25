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