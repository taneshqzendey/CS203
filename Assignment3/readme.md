# Monty Hall Problem Simulation

## Overview

This project simulates the Monty Hall problem. In this problem, a contestant is presented with a choice of n doors. Behind k doors are cars, while behind the other doors are goats. After the contestant selects a door, the host, who knows what is behind each door, opens one of the other doors to reveal a goat. The contestant is then given the option to switch their choice to an unopened door.

The goal of this simulation is to assess the probability of winning if the contestant chooses to switch doors compared to if they stick with their initial choice.

## Running the Simulation

To run the simulation and generate the plot:

1. Ensure you have Python installed on your system.
2. Install the required dependencies by running:

```bash
pip install numpy matplotlib
```

3. Download and unzip the project folder.
4. Open your terminal or command prompt and navigate to the unzipped folder.
5. Run the simulation script by executing:

```bash
    python monty_hall_simulation.py
```

## Analysis

The simulation produces a surface plot showing the ratio of the probability of winning by switching doors over the probability of winning by sticking with the initial choice. The plot visualizes how this ratio varies with different numbers of doors (`n`) and the number of doors with cars (`k`).

## Inference

After running the simulation and analyzing the results, several conclusions can be drawn:

- The strategy of switching doors in the Monty Hall problem tends to offer a higher probability of winning, especially as the number of doors increases and the ratio of cars to total doors is higher.
- When there are more doors with cars relative to the total number of doors, switching becomes significantly advantageous.

