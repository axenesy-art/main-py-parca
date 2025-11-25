        
        if buy_signals or sell_signals:
            print(f"\n💡 AL/SAT ÖNERİLERİ:")
            if buy_signals:
                buy_signals.sort(key=lambda x: x[1], reverse=True)
                print(f"   🟢 AL: {', '.join([s[0] for s in buy_signals[:3]])}")
            if sell_signals:
                sell_signals.sort(key=lambda x: x[1], reverse=True)
                print(f"   🔴 SAT: {', '.join([s[0] for s in sell_signals[:3]])}")
        
        total_coins = len(all_predictions)
        if total_coins > 0:
            up_coins = len([p for p in all_predictions if p[2] == 'UP'])
            down_coins = len([p for p in all_predictions if p[2] == 'DOWN'])
            market_bias = "YUKARI" if up_coins > down_coins else "AŞAĞI" if down_coins > up_coins else "NÖTR"
            
            print(f"\n📊 PİYASA ANALİZİ:")
            print(f"   📈 Yukarı: {up_coins}/{total_coins} coin")
            print(f"   📉 Aşağı: {down_coins}/{total_coins} coin") 
            print(f"   🧭 Genel Eğilim: {market_bias}")
        
        print("="*70)

    def extract_features_for_ml(self, symbol: str) -> Dict:
        """ML analizi için feature'ları extract et - SPREAD DÜZELTİLMİŞ"""
        try:
            if symbol not in self.data_collector.price_data:
                return None
                
            # PRICE DATA: float olarak geliyor
            current_price = self.data_collector.price_data[symbol]
            price_history = [current_price]
            
            if not current_price:
                return None
            
            # Temel feature'lar
            features = {
                'symbol': symbol,
                'current_price': current_price,
                'price_history': price_history,
            }
            
            # ✅✅✅ SPREAD HESAPLAMA DÜZELTİLDİ:
            order_book = self.data_collector.order_book_data.get(symbol, {})
            if order_book and isinstance(order_book, dict):
                bids = order_book.get('bids', [])
                asks = order_book.get('asks', [])
                
                # Order book data kontrolü
                if bids and asks and len(bids) > 0 and len(asks) > 0 and len(bids[0]) > 0 and len(asks[0]) > 0:
                    try:
                        best_bid = float(bids[0][0])
                        best_ask = float(asks[0][0])
                        features['spread'] = best_ask - best_bid
                        features['spread_percentage'] = (features['spread'] / current_price) * 100
                        
                        # Bid/Ask volume
                        bid_volume = sum(float(bid[1]) for bid in bids[:5] if len(bid) > 1)
                        ask_volume = sum(float(ask[1]) for ask in asks[:5] if len(ask) > 1)
                        features['bid_ask_ratio'] = bid_volume / ask_volume if ask_volume > 0 else 1.0
                        
                    except Exception as e:
                        print(f"⚠️ Order book error for {symbol}: {e}")
                        # Fallback values
                        features['spread'] = current_price * 0.001  # %0.1 spread
                        features['spread_percentage'] = 0.1
                        features['bid_ask_ratio'] = 1.0
                else:
                    # Order book data yetersiz
                    features['spread'] = current_price * 0.001
                    features['spread_percentage'] = 0.1
                    features['bid_ask_ratio'] = 1.0
            else:
                # Order book yok
                features['spread'] = current_price * 0.001
                features['spread_percentage'] = 0.1
                features['bid_ask_ratio'] = 1.0
            
            # Liquidation feature'ları
            features['liquidation_risk'] = 0.5
            features['liquidation_distance'] = 0.02
            
            print(f"✅ Features for {symbol}: price={current_price}, spread={features['spread']:.6f}")
            return features
            
        except Exception as e:
            print(f"❌ Error extracting features for {symbol}: {e}")
            return None

    
            
        except Exception as e:
            print(f"❌ Debug error: {e}")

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

    def send_enhanced_to_detection(self, ai_results: Dict):
        """Enhanced results'ı detection engine'e gönder"""
        try:
            if not hasattr(self, 'detection_engine') or not self.detection_engine:
                return
                
            enhanced_data = {}
            for symbol, result in ai_results.items():
                enhanced_data[symbol] = {
                    'ml_prediction': result.get('prediction', 'UNKNOWN'),