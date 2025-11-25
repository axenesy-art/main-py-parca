                    'ml_confidence': result.get('confidence', 0.5),
                    'pattern_analysis': result.get('pattern_analysis', {}),
                    'analysis_type': result.get('analysis_type', 'unknown')
                }
            
            # Detection engine'e enhanced data set et
            if hasattr(self.detection_engine, 'set_enhanced_ml_data'):
                self.detection_engine.set_enhanced_ml_data(enhanced_data)
                print(f"📤 Enhanced ML data sent to detection: {len(enhanced_data)} symbols")
                
        except Exception as e:
            print(f"❌ Error sending enhanced data to detection: {e}")

    def get_liquidation_data_fallback(self, symbol: str, current_price: float) -> Dict:
        """Liquidation data fallback"""
        return {
            'risk_score': random.randint(0, 100),
            'cluster_count': random.randint(0, 5),
            'estimated_volume': random.uniform(0, 100000),
            'total_risk': random.randint(0, 100),
            'liquidation_levels': {'long': [], 'short': []}
        }

    async def run_prediction_cycle(self):
        """MODÜL 3: Predictive Models cycle"""
        try:
            self.logger.info("🤖 Predictive Models cycle başlatılıyor...")
            
            symbols = self.coin_manager.get_active_symbols()
            prediction_count = 0
            high_risk_predictions = []
            
            for symbol in symbols[:15]:
                try:
                    current_price = self.data_collector.get_current_price(symbol)
                    if not current_price:
                        continue
                        
                    order_book = self.data_collector.get_order_book(symbol)
                    # 🎯 ASYNC DÜZELTME: liquidation_data async al
                    liquidation_data = await asyncio.get_event_loop().run_in_executor(
                        None, self.detection_engine.get_liquidation_data, symbol
                    )
                    
                    if liquidation_data is None:
                        self.logger.debug(f"🔧 {symbol} için liquidation_data None, default kullanılıyor")
                        liquidation_data = {
                            'risk_score': 0,
                            'cluster_count': 0,
                            'estimated_volume': 0,
                            'liquidation_levels': {'long': [], 'short': []}
                        }

                    features = self.predictive_models.extract_features(
                        symbol, current_price, order_book, {}, liquidation_data
                    )
                    
                    if features:
                        market_regime = self.predictive_models.regime_detection(
                            symbol, 
                            features.get('volatility_5m', 0),
                            features.get('volume_24h', 0),
                            features.get('price_change_1h', 0),
                            features.get('order_book_imbalance', 0)
                        )
                            
                        pattern_data = self.detection_engine.get_pattern_data(symbol)
                        pattern_forecast = self.predictive_models.pattern_forecasting(
                            symbol, current_price, pattern_data, market_regime['market_regime']
                        )

                        volatility_prediction = self.predictive_models.volatility_prediction(
                            symbol,
                            self.predictive_models.feature_history,
                            features.get('volatility_5m', 0),
                            market_regime['market_regime']
                        )

                        correlation_data = self.detection_engine.get_correlation_data(symbol)
                        correlated_symbols = correlation_data.get('high_correlation_pairs', []) if correlation_data else []
                        cascade_effect = self.predictive_models.cascade_effect_modeling(
                            symbol,
                            liquidation_data.get('risk_score', 0),
                            correlated_symbols,
                            market_regime['market_regime']
                        )

                        recovery_analysis = self.predictive_models.recovery_estimation(
                            symbol,
                            current_price,
                            liquidation_data,
                            volatility_prediction,
                            market_regime['market_regime']
                        )

                        risk_probability = self.predictive_models.predict_liquidation_risk(symbol, features)
                        
                        risk_report = self.predictive_models.risk_assessment(
                            symbol, current_price, liquidation_data, risk_probability, features
                        )
                        
                        price_targets = self.predictive_models.calculate_price_targets(
                            symbol, current_price, liquidation_data, risk_probability
                        )
                        
                        timing_suggestions = self.predictive_models.timing_optimization(
                            symbol, current_price, risk_report
                        )
                        
                        if risk_probability > 0.7:
                            high_risk_predictions.append({
                                'symbol': symbol,
                                'risk': risk_probability,
                                'tp': price_targets['take_profit'],
                                'sl': price_targets['stop_loss'],
                                'risk_category': risk_report['risk_category'],
                                'position_size': risk_report['position_size_suggestion'],
                                'entry_timing': timing_suggestions['optimal_entry_time'],
                                'market_regime': market_regime['market_regime'],
                                'pattern_forecast': pattern_forecast['pattern_based_direction'],
                                'forecast_confidence': pattern_forecast['forecast_confidence'],
                                'volatility_prediction': volatility_prediction['predicted_volatility'],
                                'volatility_trend': volatility_prediction['volatility_trend'],
                                'cascade_risk': cascade_effect['cascade_level'],
                                'cascade_probability': cascade_effect['propagation_probability'],
                                'recovery_probability': recovery_analysis['recovery_probability'],
                                'recovery_time': recovery_analysis['recovery_time_estimate'],
                                'recovery_recommendation': recovery_analysis['recommendation'],
                                'confidence': timing_suggestions['entry_confidence']
                            })
                            prediction_count += 1
                            
                except Exception as e:
                    continue
            
            if prediction_count > 0:
                self.logger.warning(f"🚨 PREDICTIVE MODELS: {prediction_count} yüksek riskli coin bulundu!")
                for pred in high_risk_predictions[:5]:
                    self.logger.warning(
                        f"   📉 {pred['symbol']} | Risk: {pred['risk']:.1%} | "
                        f"TP: {pred['tp']:.4f} | SL: {pred['sl']:.4f} | "
                        f"Category: {pred['risk_category']} | "
                        f"Position: {pred['position_size']:.0%} | "
                        f"Timing: {pred['entry_timing']}"
                    )
            else:
                self.logger.info("📊 Predictive Models: Yüksek riskli coin bulunamadı")
                
        except Exception as e:
            self.logger.error(f"❌ Prediction cycle error: {e}")