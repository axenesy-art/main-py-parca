    def print_enhanced_ai_summary(self, ai_results: Dict):
        """Pattern-enhanced AI summary"""
        try:
            if not ai_results:
                print("📊 Enhanced AI Summary: No results")
                return
                
            total_symbols = len(ai_results)
            enhanced_count = sum(1 for r in ai_results.values() if r.get('analysis_type') == 'ml_pattern_enhanced')
            pattern_detected = sum(1 for r in ai_results.values() if r.get('pattern_analysis', {}).get('dominant_pattern', 'no_pattern') != 'no_pattern')
            
            print("\n" + "="*60)
            print("🎯 ENHANCED AI ANALYSIS SUMMARY")
            print("="*60)
            print(f"📊 Total Symbols: {total_symbols}")
            print(f"🎨 Pattern-Enhanced: {enhanced_count}")
            print(f"🔍 Patterns Detected: {pattern_detected}")
            
            # Pattern breakdown
            pattern_counts = {}
            for symbol, result in ai_results.items():
                pattern = result.get('pattern_analysis', {}).get('dominant_pattern', 'no_pattern')
                if pattern != 'no_pattern':
                    pattern_counts[pattern] = pattern_counts.get(pattern, 0) + 1
            
            if pattern_counts:
                print(f"\n📈 PATTERN BREAKDOWN:")
                for pattern, count in pattern_counts.items():
                    print(f"   {pattern}: {count}")
            
            # Confidence stats
            confidences = [r.get('confidence', 0.5) for r in ai_results.values()]
            if confidences:
                avg_conf = sum(confidences) / len(confidences)
                print(f"\n📊 Avg Confidence: {avg_conf:.3f}")
                print(f"🎯 Confidence Range: {min(confidences):.3f} - {max(confidences):.3f}")
            
            print("="*60)
            
            # Detection engine'e gönder
            self.send_enhanced_to_detection(ai_results)
            
        except Exception as e:
            print(f"❌ Enhanced summary error: {e}")