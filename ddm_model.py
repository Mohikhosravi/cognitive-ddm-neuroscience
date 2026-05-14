import numpy as np
import matplotlib.pyplot as plt

def simulate_ddm(drift_rate, noise=0.15, threshold=0.5, dt=0.001, max_time=3.0):
    """
    Drift Diffusion Model
    drift_rate: سرعت جمع‌آوری اطلاعات (easy=بالا، hard=پایین)
    """
    evidence = 0.0
    time = 0.0
    
    while time < max_time:
        evidence += drift_rate * dt + noise * np.random.randn() * np.sqrt(dt)
        time += dt
        
        if evidence >= threshold:
            return time, 1  # correct
        elif evidence <= -threshold:
            return time, 0  # incorrect
    
    return max_time, 0

# شبیه‌سازی 500 trial
n_trials = 500

easy_results = [simulate_ddm(drift_rate=0.8) for _ in range(n_trials)]
hard_results = [simulate_ddm(drift_rate=0.3) for _ in range(n_trials)]

easy_rt = [r[0] for r in easy_results]
easy_acc = [r[1] for r in easy_results]
hard_rt = [r[0] for r in hard_results]
hard_acc = [r[1] for r in hard_results]

print("=== DDM Results ===")
print(f"Easy - Mean RT: {np.mean(easy_rt):.3f}s | Accuracy: {np.mean(easy_acc):.3f}")
print(f"Hard - Mean RT: {np.mean(hard_rt):.3f}s | Accuracy: {np.mean(hard_acc):.3f}")

# نمودار
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].hist(easy_rt, bins=40, alpha=0.6, color='green', label='Easy (drift=0.8)')
axes[0].hist(hard_rt, bins=40, alpha=0.6, color='red', label='Hard (drift=0.3)')
axes[0].set_xlabel('Response Time (s)')
axes[0].set_ylabel('Count')
axes[0].set_title('DDM: RT Distribution')
axes[0].legend()

axes[1].bar(['Easy', 'Hard'],
            [np.mean(easy_acc), np.mean(hard_acc)],
            color=['green', 'red'], alpha=0.7)
axes[1].set_ylabel('Accuracy')
axes[1].set_title('DDM: Accuracy')
axes[1].set_ylim(0, 1)

plt.tight_layout()
plt.savefig('ddm_results.png')
print("نمودار ذخیره شد: ddm_results.png")
