
# Solar flux density
import numpy as np
import matplotlib.pyplot as plt

# Constants
k0 = 1.3806e-23       # Boltzmann constant 
Omega = 6.8e-5        # Solar solid angle 
c = 3.0e8             # Speed of light 

# Frequency range in GHz
nu1 = np.linspace(4, 15, 50)

# Brightness temperature (K)
Tb = 140077 * nu1**(-2.1) + 10880

# Convert frequency from GHz to Hz
nu_Hz = nu1 * 1e9

# Solar flux density in sfu
Sv = (2 * k0 * nu_Hz**2 * Tb * Omega) / c**2 / 1e-22

# Frequency of interest
nu0 = 11.2  # GHz
Tb0 = 140077 * nu0**(-2.1) + 10880
nu0_Hz = nu0 * 1e9

# Flux density at 11.2 GHz (sfu)
Sv0 = (2 * k0 * nu0_Hz**2 * Tb0 * Omega) / c**2 / 1e-22

# Plot
plt.figure(figsize=(8, 5))
plt.plot(nu1, Sv, linewidth=3, label="Total solar flux density")

# Highlight 11.2 GHz
plt.plot(nu0, Sv0, 'ro', markersize=9,
         markeredgecolor='black',
         label=f'{nu0} GHz: {Sv0:.1f} sfu')

plt.axvline(nu0, color='red', linestyle='--',
            linewidth=1.5, alpha=0.8)

# Bold annotation
plt.annotate(
    f'{nu0} GHz\n{Sv0:.1f} sfu',
    xy=(nu0, Sv0),
    xytext=(12, Sv0 + 10),
    fontsize=12,
    fontweight='bold',
    arrowprops=dict(arrowstyle='->', color='red', linewidth=1.5)
)

plt.xlabel("Frequency (GHz)", fontsize=12)
plt.ylabel("Flux Density (sfu)", fontsize=12)
plt.title("Total Solar Flux Density vs Frequency", fontsize=13)

plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()

print(f"Brightness temperature at {nu0} GHz: {Tb0:.2f} K")
print(f"Solar flux density at {nu0} GHz: {Sv0:.2f} sfu")
