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