
import numpy as np
import matplotlib.pyplot as plt

# Frequency range in GHz
nu = np.linspace(4, 15, 40)

# Brightness temperature in Kelvin
Tb = 140077 * nu**(-2.1) + 10880

# Frequency 
nu0 = 11.2
Tb0 = 140077 * nu0**(-2.1) + 10880

# Plot
plt.figure(figsize=(8, 5))
plt.plot(nu, Tb, linewidth=3, label="Quiet-Sun brightness temperature")

# Highlight 11.2 GHz
plt.plot(nu0, Tb0, 'ro', markersize=9, markeredgecolor='black',
         label=f'{nu0} GHz: {Tb0:.0f} K')

plt.axvline(nu0, color='red', linestyle='--', linewidth=1.5, alpha=0.8)

# Bold annotation
plt.annotate(
    f'{nu0} GHz\n{Tb0:.0f} K',
    xy=(nu0, Tb0),
    xytext=(12, Tb0 + 2500),
    fontsize=12,
    fontweight='bold',
    arrowprops=dict(arrowstyle='->', color='red', linewidth=1.5)
)

plt.xlabel("Frequency (GHz)", fontsize=12)
plt.ylabel("Brightness Temperature (K)", fontsize=12)
plt.title("Quiet-Sun Brightness Temperature vs Frequency", fontsize=13)

plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()

