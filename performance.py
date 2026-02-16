import time
import psutil
import os

class PerformanceMonitor:
    def __init__(self):
        self.start_time = time.time()
        self.process = psutil.Process(os.getpid())
        self.memory_log = []
        self.cpu_log = []

    def track(self):
        self.memory_log.append(self.process.memory_info().rss / 1024 / 1024)
        self.cpu_log.append(self.process.cpu_percent())

    def stop(self):
        self.end_time = time.time()

    def get_metrics(self):
        return {
            "Execution Time (s)": round(self.end_time - self.start_time, 2),
            "Peak Memory (MB)": round(max(self.memory_log), 2),
            "Avg Memory (MB)": round(sum(self.memory_log)/len(self.memory_log), 2),
            "Peak CPU (%)": max(self.cpu_log),
            "Avg CPU (%)": round(sum(self.cpu_log)/len(self.cpu_log), 2)
        }
