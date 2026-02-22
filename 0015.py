import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

# Parameters
m = 10  # mass in kg
d = 0.5  # diameter in m
A = np.pi * (d/2)**2  # cross-sectional area
Cd = 0.47  # drag coefficient for sphere
g = 9.81  # gravity
rho0 = 1.225  # sea level air density
H0 = 8430  # scale height for density exponential decay

# Air density as function of height
def rho(h):
    return rho0 * np.exp(-h / H0)

# Differential equation: dh/dt = v, dv/dt = -g - (Cd * rho(h) * A / (2*m)) * |v| * v
def equations(t, y):
    h, v = y
    k = (Cd * rho(h) * A) / (2 * m)
    drag_term = k * np.abs(v) * v
    dvdt = -g - drag_term
    return [v, dvdt]

# Initial conditions
y0 = [0, 810]  # h=0, v=810 m/s upward
t_span = (0, 10)  # should be enough

# Solve
sol = solve_ivp(equations, t_span, y0, method='RK45', rtol=1e-6, atol=1e-6, max_step=0.01)

# Results
t = sol.t
h = sol.y[0]
v = sol.y[1]

# Find max height
idx_max = np.argmax(h)
h_max = h[idx_max]
t_up = t[idx_max]

# Find landing time: first t where h <=0 after max
idx_land = np.where((h <= 0) & (t > t_up))[0]
if len(idx_land) > 0:
    t_land = t[idx_land[0]]
    v_land = v[idx_land[0]]
else:
    t_land = None
    v_land = None

# Dynamic pressure: 0.5 * rho * v^2 in MPa
q = 0.5 * rho(h) * v**2 / 1e6

# Print summary
print(f"Max height: {h_max/1000:.3f} km")
print(f"Ascent time: {t_up:.2f} s")
print(f"Landing time: {t_land:.2f} s" if t_land else "Did not land in time span")
print(f"Landing speed: {abs(v_land):.1f} m/s" if v_land else "N/A")

# Plots
fig, axs = plt.subplots(3, 1, figsize=(8, 12))

axs[0].plot(t, h/1000)
axs[0].set_ylabel('Height (km)')
axs[0].set_title('Height vs Time')

axs[1].plot(t, v)
axs[1].set_ylabel('Velocity (m/s)')
axs[1].set_title('Velocity vs Time')

axs[2].plot(t, q)
axs[2].set_ylabel('Dynamic Pressure (MPa)')
axs[2].set_title('Dynamic Pressure vs Time')

for ax in axs:
    ax.set_xlabel('Time (s)')
    ax.grid(True)

plt.tight_layout()
# plt.show()  # Comment out for text-only output
print("Plots prepared, but not shown in text output.")