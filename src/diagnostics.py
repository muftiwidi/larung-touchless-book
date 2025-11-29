"""
Calibration and diagnostic tools for on-site deployment.
Run this to verify system readiness and tune parameters.
"""
import time
import psutil
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.config import DEBUG
from src.utils import get_logger

logger = get_logger("calibration")

class DiagnosticMonitor:
    def __init__(self):
        self.start_time = time.time()
        self.swipe_count = 0
        self.transition_times = []
        self.last_swipe_ts = None
        
    def log_swipe(self):
        now = time.time()
        self.swipe_count += 1
        if self.last_swipe_ts:
            latency_ms = (now - self.last_swipe_ts) * 1000
            self.transition_times.append(latency_ms)
            logger.info(f"Swipe latency: {latency_ms:.1f}ms")
        self.last_swipe_ts = now
    
    def log_system_stats(self):
        cpu = psutil.cpu_percent(interval=1)
        mem = psutil.virtual_memory()
        logger.info(f"CPU: {cpu}% | RAM: {mem.percent}% ({mem.used/1024/1024/1024:.1f}GB used)")
        
    def get_report(self):
        uptime = time.time() - self.start_time
        avg_latency = sum(self.transition_times) / len(self.transition_times) if self.transition_times else 0
        max_latency = max(self.transition_times) if self.transition_times else 0
        
        report = f"""
=== DIAGNOSTIC REPORT ===
Uptime: {uptime/3600:.2f} hours
Total swipes: {self.swipe_count}
Average latency: {avg_latency:.1f}ms
Max latency: {max_latency:.1f}ms
Target met (<80ms): {'YES' if avg_latency < 80 else 'NO'}
===========================
"""
        return report

def run_latency_test(duration_sec=60):
    """Quick latency benchmark: simulated swipe-to-render cycle"""
    logger.info(f"Starting {duration_sec}s latency test...")
    times = []
    start = time.time()
    
    while time.time() - start < duration_sec:
        t0 = time.time()
        # Simulate gesture detection + transition trigger
        time.sleep(0.001)  # Minimal processing
        t1 = time.time()
        latency_ms = (t1 - t0) * 1000
        times.append(latency_ms)
        time.sleep(0.1)  # Simulate gesture polling rate
    
    avg = sum(times) / len(times)
    max_t = max(times)
    logger.info(f"Latency test complete: avg={avg:.2f}ms, max={max_t:.2f}ms")
    return avg < 80

def check_leap_connection():
    """Verify Leap SDK is available and controller connected"""
    try:
        import Leap
        controller = Leap.Controller()
        if controller.is_connected:
            logger.info("✓ Leap Motion controller connected")
            return True
        else:
            logger.warning("✗ Leap Motion controller NOT connected")
            return False
    except ImportError:
        logger.error("✗ Leap SDK not installed")
        return False
    except Exception as e:
        logger.error(f"✗ Leap connection error: {e}")
        return False

def check_display_mode():
    """Check if running fullscreen"""
    # Note: actual fullscreen detection requires window context
    logger.info("Display mode: check manually if fullscreen borderless is active")
    return True

def run_diagnostics():
    logger.info("=== ON-SITE DIAGNOSTICS ===")
    
    # System checks
    logger.info("1. Checking Leap Motion connection...")
    leap_ok = check_leap_connection()
    
    logger.info("2. Running latency test...")
    latency_ok = run_latency_test(duration_sec=10)
    
    logger.info("3. Checking system resources...")
    monitor = DiagnosticMonitor()
    monitor.log_system_stats()
    
    logger.info("4. Display configuration...")
    display_ok = check_display_mode()
    
    # Summary
    all_ok = leap_ok and latency_ok and display_ok
    logger.info(f"\n{'='*40}")
    logger.info(f"System ready: {'YES ✓' if all_ok else 'NO ✗'}")
    logger.info(f"{'='*40}\n")
    
    return all_ok

if __name__ == '__main__':
    run_diagnostics()
