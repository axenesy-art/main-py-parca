    def get_ai_performance_report(self):
        """AI performance raporu"""
        if self.ml_engine:
            try:
                report = self.ml_engine.get_performance_report()
                return report
            except Exception as e:
                return {"error": f"Performance report failed: {e}"}
        return {"error": "ML Engine not available"}