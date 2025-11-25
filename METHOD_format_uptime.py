    def format_uptime(self, seconds):
        """Uptime'ı formatla"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    
    # 🧠 MODÜL 4: AI/ML ENGINE ENTEGRASYONU