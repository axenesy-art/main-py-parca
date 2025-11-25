    def handle_error(self, error_info):
        """Error callback handler"""
        error_message = f"""
❌ BOT ERROR
🔧 Type: {error_info['type']}
📝 Message: {error_info['message']}
⏰ Time: {datetime.fromtimestamp(error_info['timestamp']).strftime('%H:%M:%S')}
        """
        
        self.logger.error(error_message)