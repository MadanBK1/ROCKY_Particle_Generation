import numpy as np
import pandas as pd

# -------------------------------
# USER PARAMETERS
# -------------------------------
N = 30000000
R = 30.0
x_low = 30.0
x_high = 30.5
diameter = 500e-6
release_time = 0.0
temperature = 0.0

# -------------------------------
# SAMPLE PARTICLES
# -------------------------------

# thickness along X-axis
x = np.random.uniform(x_low, x_high, N)

# full area in Y-Z plane (uniform distribution inside disk)
theta = np.random.uniform(0, 2*np.pi, N)
r = R * np.sqrt(np.random.uniform(0, 1, N))   # IMPORTANT for uniform area

y = r * np.cos(theta)
z = r * np.sin(theta)

# -------------------------------
# FILL OTHER FIELDS
# -------------------------------
size = np.full(N, diameter)
release = np.full(N, release_time)
temp = np.full(N, temperature)

ux = np.zeros(N)
uy = np.zeros(N)
uz = np.zeros(N)

wx = np.zeros(N)
wy = np.zeros(N)
wz = np.zeros(N)

# -------------------------------
# BUILD DATAFRAME
# -------------------------------
df = pd.DataFrame({
    "x": x,
    "y": y,
    "z": z,
    "release": release,
    "size": size,
    "temperature": temp,
    "ux": ux,
    "uy": uy,
    "uz": uz,
    "wx": wx,
    "wy": wy,
    "wz": wz
})

output_file = "custom_inlet_spheres_VOLUME_50m_0.5mX_500um.csv"
df.to_csv(output_file, index=False)

print(f"Saved: {output_file}")
print(f"Particles: {N}")
print("Randomly distributed INSIDE full cylindrical volume.")
