"""
Endurance test runner for 8-10 hour soak testing.
Monitors system health and logs anomalies.
"""
import time
import psutil
import threading
from datetime import datetime
from src.utils import get_logger

logger = get_logger("endurance")

class EnduranceMonitor:
    def __init__(self, duration_hours=8):
        self.duration_hours = duration_hours
        self.start_time = time.time()
        self.running = True
        self.anomalies = []
        
    def monitor_loop(self):
        """Background monitoring thread"""
        check_interval = 60  # Check every minute
        
        while self.running:
            elapsed = (time.time() - self.start_time) / 3600
            if elapsed >= self.duration_hours:
                logger.info(f"Endurance test complete: {self.duration_hours} hours")
                self.running = False
                break
            
            # System health checks
            cpu = psutil.cpu_percent(interval=1)
            mem = psutil.virtual_memory()
            
            # Log periodically
            if int(elapsed * 60) % 10 == 0:  # Every 10 minutes
                logger.info(f"[{elapsed:.1f}h] CPU: {cpu}% | RAM: {mem.percent}%")
            
            # Detect anomalies
            if cpu > 80:
                msg = f"High CPU: {cpu}%"
                logger.warning(msg)
                self.anomalies.append((datetime.now(), msg))
            
            if mem.percent > 85:
                msg = f"High memory: {mem.percent}%"
                logger.warning(msg)
                self.anomalies.append((datetime.now(), msg))
            
            time.sleep(check_interval)
    
    def start(self):
        logger.info(f"Starting {self.duration_hours}h endurance test...")
        t = threading.Thread(target=self.monitor_loop, daemon=True)
        t.start()
        return t
    
    def stop(self):
        self.running = False
    
    def get_report(self):
        elapsed = (time.time() - self.start_time) / 3600
        report = f"""
=== ENDURANCE TEST REPORT ===
Duration: {elapsed:.2f} / {self.duration_hours} hours
Anomalies detected: {len(self.anomalies)}
"""
        if self.anomalies:
            report += "\nAnomalies:\n"
            for ts, msg in self.anomalies:
                report += f"  {ts.strftime('%H:%M:%S')} - {msg}\n"
        report += "="*30
        return report

if __name__ == '__main__':
    monitor = EnduranceMonitor(duration_hours=8)
    monitor.start()
    
    try:
        # Keep main thread alive
        while monitor.running:
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("Test interrupted by user")
        monitor.stop()
    
    print(monitor.get_report())
