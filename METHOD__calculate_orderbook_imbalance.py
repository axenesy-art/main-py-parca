    def _calculate_orderbook_imbalance(self, order_book: dict) -> float:
        """Order book imbalance hesapla"""
        try:
            if not order_book or 'bids' not in order_book or 'asks' not in order_book:
                return 0.0
            
            bids = order_book['bids'][:5]  # İlk 5 bid
            asks = order_book['asks'][:5]  # İlk 5 ask
            
            if not bids or not asks:
                return 0.0
            
            total_bid = sum(bid[1] for bid in bids)  # Bid volume
            total_ask = sum(ask[1] for ask in asks)  # Ask volume
            
            if total_bid + total_ask == 0:
                return 0.0
            
            imbalance = (total_bid - total_ask) / (total_bid + total_ask)
            return imbalance
            
        except Exception as e:
            print(f"❌ Order book imbalance calculation error: {e}")
            return 0.0