import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# شبیه‌سازی داده‌های زمان واکنش
np.random.seed(42)
n_trials = 200

# دو حالت: easy task و hard task
easy_rt = np.random.exponential(scale=0.4, size=n_trials) + 0.2
hard_rt = np.random.exponential(scale=0.7, size=n_trials) + 0.3

easy_acc = np.random.binomial(1, 0.92, n_trials)
hard_acc = np.random.binomial(1, 0.71, n_trials)

# ساخت دیتافریم
df = pd.DataFrame({
    'condition': ['easy']*n_trials + ['hard']*n_trials,
    'RT': np.concatenate([easy_rt, hard_rt]),
    'accuracy': np.concatenate([easy_acc, hard_acc])
})

print(df.groupby('condition')['RT'].describe())
print("\nAccuracy:")
print(df.groupby('condition')['accuracy'].mean())

# رسم نمودار
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].hist(easy_rt, bins=30, alpha=0.6, color='green', label='Easy')
axes[0].hist(hard_rt, bins=30, alpha=0.6, color='red', label='Hard')
axes[0].set_xlabel('Response Time (s)')
axes[0].set_ylabel('Count')
axes[0].set_title('RT Distribution: Easy vs Hard Task')
axes[0].legend()

axes[1].bar(['Easy', 'Hard'],
            [easy_acc.mean(), hard_acc.mean()],
            color=['green', 'red'], alpha=0.7)
axes[1].set_ylabel('Accuracy')
axes[1].set_title('Accuracy: Easy vs Hard Task')
axes[1].set_ylim(0, 1)

plt.tight_layout()
plt.savefig('results.png')
print("\nنمودار ذخیره شد: results.png")

