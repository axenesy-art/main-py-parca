    def _get_volume_data_for_anomaly(self, symbol: str) -> Dict:
        """Anomaly detection için volume data al"""
        try:
            # Basit volume data simülasyonu
            return {
                'current_volume': random.uniform(1000, 100000),
                'average_volume': random.uniform(5000, 50000),
                'volume_trend': random.uniform(-0.5, 0.5),
                'volume_24h': random.uniform(10000, 1000000)
            }
        except:
            return {
                'current_volume': 10000,
                'average_volume': 50000, 
                'volume_trend': 0,
                'volume_24h': 100000
            }

    async def analyze_symbol_with_ai(self, symbol: str) -> Dict:
        """Tek bir symbol için AI analizi - FALLBACK"""
        try:
            print(f"   🔍 AI Analyzing: {symbol} (Fallback)")
            
            current_price = self.data_collector.get_current_price(symbol)
            if not current_price:
                return None
            
            order_book = self.data_collector.get_order_book(symbol)
            
            liquidation_data = {}
            try:
                detector = self.detection_engine.liquidation_detector
                liquidation_data = detector.detect_clusters(symbol, current_price)
            except Exception as e:
                liquidation_data = self.get_liquidation_data_fallback(symbol, current_price)

            historical_data = await self.feature_engineer.get_historical_data(symbol)
            if historical_data is None or historical_data.empty:
                return await self.fallback_ai_analysis(symbol, current_price, liquidation_data, order_book)
            
            technical_features = self.feature_engineer.create_technical_features(historical_data)
            if technical_features.empty:
                return await self.fallback_ai_analysis(symbol, current_price, liquidation_data, order_book)
            
            market_features = self.feature_engineer.create_market_features(
                symbol, current_price, liquidation_data, order_book
            )
            
            all_features = self.feature_engineer.prepare_all_features(technical_features, market_features)
            if all_features.empty:
                return await self.fallback_ai_analysis(symbol, current_price, liquidation_data, order_book)
            
            advanced_prediction = {}
            try:
                if hasattr(self.ml_engine, 'advanced_prediction'):
                    advanced_prediction = await self.ml_engine.advanced_prediction(
                        symbol, all_features, historical_data
                    )
                else:
                    advanced_prediction = {'error': 'Advanced prediction not available'}
            except Exception as e:
                advanced_prediction = {'error': str(e)}
            
            simple_prediction = {}
            try:
                if hasattr(self.ml_engine, 'predict'):
                    simple_prediction = await self.ml_engine.predict(all_features)
                else:
                    simple_prediction = {'error': 'Simple prediction not available'}
            except Exception as e:
                simple_prediction = {'error': str(e)}
            
            ai_result = {
                'symbol': symbol,
                'current_price': current_price,
                'advanced_prediction': advanced_prediction,
                'simple_prediction': simple_prediction,
                'liquidation_data': liquidation_data,
                'liquidation_risk': liquidation_data.get('total_risk', 0),
                'technical_features_count': len(technical_features.columns),
                'market_features_count': len(market_features),
                'timestamp': datetime.now().isoformat(),
                'success': True
            }
            
            print(f"   ✅ AI analysis completed for {symbol} (Fallback)")
            return ai_result
            
        except Exception as e:
            print(f"❌ Symbol AI analysis error for {symbol}: {e}")
            return None

    async def fallback_ai_analysis(self, symbol: str, current_price: float, 
                                liquidation_data: dict, order_book: dict):
        """Fallback AI analizi"""
        try:
            print(f"   🔧 Using fallback analysis for {symbol}")
            
            liquidation_risk = liquidation_data.get('total_risk', 0)
            
            imbalance = 0
            if order_book and 'bids' in order_book and 'asks' in order_book:
                bids = order_book['bids'][:5]
                asks = order_book['asks'][:5]
                if bids and asks:
                    total_bid = sum(bid[1] for bid in bids)
                    total_ask = sum(ask[1] for ask in asks)
                    imbalance = (total_bid - total_ask) / (total_bid + total_ask) if (total_bid + total_ask) > 0 else 0
            
            if liquidation_risk > 70 and imbalance < -0.1:
                confidence = 0.65
                prediction = 'DOWN'
            elif liquidation_risk < 30 and imbalance > 0.1:
                confidence = 0.60
                prediction = 'UP'
            else:
                confidence = 0.55
                prediction = 'UP' if imbalance > 0 else 'DOWN'
            
            fallback_prediction = {
                'prediction': prediction,
                'confidence': confidence,
                'method': 'fallback_rules',
                'liquidation_risk': liquidation_risk,
                'orderbook_imbalance': imbalance
            }
            
            return {
                'symbol': symbol,
                'current_price': current_price,
                'simple_prediction': fallback_prediction,
                'advanced_prediction': {'error': 'fallback_used'},
                'liquidation_risk': liquidation_risk,
                'technical_features_count': 0,
                'market_features_count': 2,
                'timestamp': datetime.now().isoformat(),
                'success': True
            }
            
        except Exception as e:
            print(f"❌ Fallback analysis error for {symbol}: {e}")
            return None