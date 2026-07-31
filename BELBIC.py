import numpy as np
import matplotlib.pyplot as plt
import time

start_time = time.time()

t = np.arange(0, 20.01, 0.01)
xd = np.sin(t) * np.pi / 30
x2d = np.cos(t) * np.pi / 30
dx2d = -1 * np.sin(t) * np.pi / 30

d = 0 * 0.5 * np.ones(len(t))

m1 = 1
M = 10
a = 1 / (m1 + M)
l = 3
g = 9.8

x1 = np.zeros(len(t))
x1[0] = 0.2
x2 = np.zeros(len(t))
x2[0] = 0.2
u = np.zeros(len(t))

K = 1
K2 = 1.0
r1 = 0.08
P = 5

N3 = 5

Vf = 0.000 * 1 * np.ones(N3)
Wf = 0 * 1 * 0.5 * np.linspace(-1.0, 1, N3)
Vthf = 0.000 * 1 * np.ones(1)
Vg = .0034 * 1 * np.ones(N3)
Wg = -.002 * 1 * np.ones(N3)
Vthg = .0034 * 1 * np.ones(1)

Vf1 = np.concatenate([Vf, Vthf])
Vg1 = np.concatenate([Vg, Vthg])

alfaf = 5
alfag = 0.0002
betaf = 5
betag = .0001
bf = -0.05
beta1f = .05
bg = 0
beta1g = betag

Ef = 0
Eg = 0

ss = np.array([-0.2, -0.1, 0, 0.1, 0.2])
sig = 1

G = np.zeros(len(t))
temp11 = np.zeros(len(t))
e1 = np.zeros(len(t))
de1 = np.zeros(len(t))
Ef_array = np.zeros(len(t))
Eg_array = np.zeros(len(t))
y_time = np.zeros(len(t))

for i in range(1, len(t)):
    loop_start = time.time()
    
    temp2 = (4 * l / 3) - (a * m1 * l * (np.cos(x1[i-1]) ** 2))
    G[i] = a * np.cos(x1[i-1]) / temp2
    temp1 = g * np.sin(x1[i-1]) - a * m1 * l * (x2[i-1] ** 2) * 0.5 * np.sin(2 * x1[i-1]) + a * np.cos(x1[i-1]) * u[i-1]
    temp11[i] = (g * np.sin(x1[i-1]) - a * m1 * l * (x2[i-1] ** 2) * 0.5 * np.sin(2 * x1[i-1])) / temp2
    x2dot = (temp1 / temp2) + d[i]
    x2[i] = x2[i-1] + 0.01 * x2dot
    x1dot = x2[i]
    x1[i] = 0.01 * x1dot + x1[i-1]
    
    e1[i] = x1[i] - xd[i]
    de1[i] = x2[i] - x2d[i]
    
    x11 = e1[i]
    x12 = de1[i]
    
    si = np.exp(-((x11 - ss) ** 2 + (x12 - ss) ** 2) / (sig ** 2))
    
    s = de1[i] + K2 * e1[i]
    
    si1 = np.concatenate([si, [np.max(si)]])
    
    Ef = np.sum(si1 * Vf1) - np.sum(si * Wf) - bf
    Eg = np.sum(si1 * Vg1) - np.sum(si * Wg) - bg
    
    Ef_array[i] = Ef
    Eg_array[i] = Eg
    
    r = K2 * de1[i]
    uH = (1 / r1) * P * s
    
    u[i] = -(1 / Eg) * (-dx2d[i] + 1 * Ef + r + K * s + uH)
    
    dVf1 = alfaf * si1 * np.maximum(P * s, 0)
    Vf1 = Vf1 + 0.01 * dVf1
    
    dVg1 = alfag * si1 * np.maximum(P * s * u[i], 0)
    Vg1 = Vg1 + 0.01 * dVg1
    
    Wf = Wf + 0.01 * betaf * si * (-P * s)
    
    bf = 0.01 * beta1f * (-P * s) + bf
    
    Wg = Wg + 0.01 * betag * si * u[i] * (-P * s)
    
    bg = 0.01 * beta1g * (-P * s) + bg
    
    y_time[i] = time.time() - loop_start

MSE = np.mean((x1 - xd) ** 2)
MSET = MSE * 1000

ISEbel = np.zeros(len(t))
ISEbel[0] = e1[0] ** 2
for i in range(1, len(t)):
    ISEbel[i] = ISEbel[i-1] + e1[i] ** 2

# ===== FIGURE 1: Position and Velocity =====
plt.figure(1, figsize=(12, 5))
plt.subplot(2, 1, 1)
plt.plot(t, x1, linewidth=2, label='Actual', color='blue')
plt.plot(t, xd, '--r', linewidth=2, label='Desired')
plt.ylabel('x_1 (rad)', fontsize=11)
plt.legend(fontsize=10)
plt.grid(True, alpha=0.3)
plt.title('BELBIC Controller: Position Tracking', fontsize=12, fontweight='bold')

plt.subplot(2, 1, 2)
plt.plot(t, x2, linewidth=2, label='Actual', color='blue')
plt.plot(t, x2d, '--r', linewidth=2, label='Desired')
plt.ylabel('x_2 (rad/s)', fontsize=11)
plt.xlabel('Time (s)', fontsize=11)
plt.legend(fontsize=10)
plt.grid(True, alpha=0.3)

# ===== FIGURE 2: Control Input and Error =====
plt.figure(2, figsize=(12, 5))
plt.subplot(2, 1, 1)
plt.plot(t, u, linewidth=2, color='green')
plt.ylabel('Control Input u(t) (N)', fontsize=11)
plt.grid(True, alpha=0.3)
plt.title('Control Effort and Tracking Error', fontsize=12, fontweight='bold')

plt.subplot(2, 1, 2)
plt.plot(t, e1, linewidth=2, color='red')
plt.ylabel('Tracking Error e1(t) (rad)', fontsize=11)
plt.xlabel('Time (s)', fontsize=11)
plt.grid(True, alpha=0.3)

# ===== FIGURE 3: Approximated f(x) =====
plt.figure(3, figsize=(12, 5))
plt.plot(t, Ef_array, linewidth=2, label='Approximated (BELBIC)', color='blue')
plt.plot(t, temp11, '--r', linewidth=2, label='Actual System')
plt.xlabel('Time (s)', fontsize=11)
plt.ylabel('f(x)', fontsize=11)
plt.legend(fontsize=10)
plt.grid(True, alpha=0.3)
plt.title('System Dynamics Approximation: f(x)', fontsize=12, fontweight='bold')

# ===== FIGURE 4: Approximated g(x) =====
plt.figure(4, figsize=(12, 5))
plt.plot(t, Eg_array, linewidth=2, label='Approximated (BELBIC)', color='blue')
plt.plot(t, G, '--r', linewidth=2, label='Actual System')
plt.xlabel('Time (s)', fontsize=11)
plt.ylabel('g(x)', fontsize=11)
plt.legend(fontsize=10)
plt.grid(True, alpha=0.3)
plt.title('System Dynamics Approximation: g(x)', fontsize=12, fontweight='bold')

# ===== SHOW ALL PLOTS SIMULTANEOUSLY =====
plt.show()

# ===== PRINT RESULTS =====
print(f"\n{'='*50}")
print(f"BELBIC Control Performance Summary")
print(f"{'='*50}")
print(f"MSE (Mean Squared Error): {MSET:.6f}")
J = np.sum(np.abs(u)) / len(t)
print(f"Control Effort (Average |u|): {J:.6f}")
avg_y_time = 1000 * np.mean(y_time)
print(f"Average Computation Time: {avg_y_time:.3f} ms")
print(f"Total Execution Time: {time.time() - start_time:.2f} seconds")
print(f"{'='*50}\n")