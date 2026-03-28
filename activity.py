import os
from datetime import datetime, timedelta
import random

# Sozlamalar
days_back = 90  # 3 oy orqaga
min_commits_per_day = 1
max_commits_per_day = 5

start_date = datetime.now() - timedelta(days=days_back)

for i in range(days_back + 1):
    current_date = start_date + timedelta(days=i)
    
    # Har kuni emas, tasodifiy kunlarda kommit qilish (tabiiyroq ko'rinishi uchun)
    if random.choice([True, False, True]): 
        num_commits = random.randint(min_commits_per_day, max_commits_per_day)
        
        for _ in range(num_commits):
            # Sanani formatlash
            date_str = current_date.strftime('%Y-%m-%d %H:%M:%S')
            
            # Faylga o'zgarish kiritish
            with open('activity.txt', 'a') as f:
                f.write(f'Commit on {date_str}\n')
            
            # Git komandalari
            os.system('git add activity.txt')
            os.system(f'git commit --date="{date_str}" -m "Update activity"')

print("Tayyor! Endi 'git push origin main' komandasini yozing.")