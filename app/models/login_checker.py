import pandas as pd
from datetime import datetime, timedelta
import random

class LoginChecker:
    def __init__(self):
        self.login_logs = []
        self.suspicious_threshold = 3
    
    def load_login_logs(self, file_path="app/data/login_logs.csv"):
        try:
            df = pd.read_csv(file_path)
            # timestamp ko datetime mein convert karo
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            self.login_logs = df.to_dict('records')
            return True
        except Exception as e:
            print(f"Error loading CSV: {e}")
            self.load_sample_logs()
            return False
    
    def load_sample_logs(self):
        self.login_logs = []
        base_time = datetime.now() - timedelta(hours=1)
        users = ["abhijeet", "rahul", "priya", "unknown_user", "hacker123"]
        
        for i in range(30):
            user = random.choice(users)
            if user == "hacker123":
                status = "FAILED" if random.random() < 0.8 else "SUCCESS"
            elif user == "unknown_user":
                status = "FAILED" if random.random() < 0.6 else "SUCCESS"
            else:
                status = "FAILED" if random.random() < 0.3 else "SUCCESS"
            
            self.login_logs.append({
                "timestamp": base_time + timedelta(minutes=i*2),
                "username": user,
                "ip_address": f"192.168.1.{random.randint(1, 255)}",
                "status": status
            })
        
        return self.login_logs
    
    def check_suspicious_logins(self, time_window_minutes=5):
        suspicious = []
        
        for log in self.login_logs:
            if log["status"] == "FAILED":
                username = log["username"]
                timestamp = log["timestamp"]
                
                failed_count = 0
                failed_logs = []
                
                for log2 in self.login_logs:
                    # Check karo ki timestamp datetime hai ya nahi
                    if isinstance(timestamp, str):
                        timestamp = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
                    if isinstance(log2["timestamp"], str):
                        log2["timestamp"] = datetime.strptime(log2["timestamp"], "%Y-%m-%d %H:%M:%S")
                    
                    if (log2["username"] == username and 
                        log2["status"] == "FAILED" and
                        abs((log2["timestamp"] - timestamp).total_seconds()) < time_window_minutes * 60):
                        failed_count += 1
                        failed_logs.append(log2)
                
                if failed_count >= self.suspicious_threshold:
                    already_flagged = False
                    for s in suspicious:
                        if s["username"] == username and abs((s["timestamp"] - timestamp).total_seconds()) < 60:
                            already_flagged = True
                            break
                    
                    if not already_flagged:
                        suspicious.append({
                            "username": username,
                            "failed_attempts": failed_count,
                            "timestamp": timestamp,
                            "time_window_minutes": time_window_minutes,
                            "ip_addresses": list(set([l["ip_address"] for l in failed_logs])),
                            "severity": "HIGH" if failed_count >= 5 else "MEDIUM"
                        })
        
        suspicious.sort(key=lambda x: x["failed_attempts"], reverse=True)
        return suspicious
    
    def get_suspicious_stats(self):
        suspicious = self.check_suspicious_logins()
        
        total_logins = len(self.login_logs)
        failed_logins = len([l for l in self.login_logs if l["status"] == "FAILED"])
        success_logins = total_logins - failed_logins
        
        unique_users = set([l["username"] for l in self.login_logs])
        suspicious_users = set([s["username"] for s in suspicious])
        
        return {
            "total_logins": total_logins,
            "failed_logins": failed_logins,
            "success_logins": success_logins,
            "unique_users": len(unique_users),
            "suspicious_users": len(suspicious_users),
            "suspicious_list": suspicious[:5]
        }