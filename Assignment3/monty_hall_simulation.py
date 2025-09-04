import numpy as np
import random
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def monty_hall_simulation(n, k, num_trials=10000):
    wins_switching = 0
    wins_sticking = 0

    for _ in range(num_trials):
        doors = ['goat'] * (n - k) + ['car'] * k
        

        # Contestant makes initial choice
        contestant_choice = np.random.randint(0, n)

        # Find doors with goats other than the contestant's choice
        remaining_goat_doors = [i for i in range(n) if i != contestant_choice and doors[i] == 'goat']

        # Check if there are remaining goat doors
        if len(remaining_goat_doors) == 0:
            continue  # Skip this trial if no remaining goat doors are available

        # Host opens a door with a goat behind it
        opened_door = np.random.choice(remaining_goat_doors)
        if doors[contestant_choice] == 'car':
            wins_sticking += 1
        

        remaining_choices = [i for i in range(n) if i != contestant_choice and i != opened_door]
        if len(remaining_choices) == 0:
            continue  # Skip this trial if no remaining choices are available
        new_choice = np.random.choice(remaining_choices)
        

        # Check if contestant won
        if doors[new_choice] == 'car':
            wins_switching += 1

    if wins_sticking == 0:
        return wins_switching,wins_sticking+1
    return wins_switching,wins_sticking

# Parameters
min_n = 3
max_n = 30
min_k = 10
max_k = 18
num_trials = 1000

# Arrays to store results
n_values = np.arange(min_n, max_n + 1)
k_values = np.arange(min_k, max_k + 1)
results = np.zeros((len(n_values), len(k_values)))

# Simulation
for i, n in enumerate(n_values):
    for j, k in enumerate(k_values):
        p_win_switch, p_win_stick = monty_hall_simulation(n, k, num_trials=num_trials)
        if p_win_switch>0:
            results[i, j] = p_win_switch/max(p_win_stick,1)
            print(results[i,j])
# Plotting
N, K = np.meshgrid(n_values, k_values)
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(N.T, K.T, results, cmap='viridis')  # Transpose N and K
ax.set_xlabel('Number of Doors (n)')
ax.set_ylabel('Number of Cars (k)')
ax.set_zlabel('P(win|switch)/P(win|stick)')
plt.title('Monty Hall Simulation')
plt.show()