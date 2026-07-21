# Benchmarking Wall Velocities in Cosmological Phase Transitions: Fluid Ansatz and WallGo

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Research](https://img.shields.io/badge/Research-Cosmology-orange.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)

## Overview

This repository contains the implementation of the research paper [Benchmarking Wall Velocities in Cosmological Phase Transitions: Fluid Ansatz and WallGo](https://arxiv.org/pdf/2607.18207v1) by Gláuber C. Dorsch, Marek Lewicki, and Daniel A. Pinto. The paper explores the computation of bubble wall velocities during cosmological phase transitions, focusing on two prevalent methods:

1. **Fluid Ansatz**: A simplified modeling approach that imposes an assumption on the shape of the non-equilibrium particle distribution function, making the Boltzmann equation solvable.
2. **WallGo**: A computational tool based on an expansion in a basis of Chebyshev polynomials.

The study compares the accuracy and limitations of these methods, especially in regimes of mild and strong phase transitions, and highlights the importance of precision in predicting bubble wall velocities for future gravitational wave observatories.

This repository provides a Python implementation of the key concepts and algorithms discussed in the paper, enabling users to benchmark wall velocities using both approaches.

---

## How It Works

### Core Idea
During cosmological phase transitions, bubbles of a new phase nucleate and expand within the old phase. The velocity of the bubble wall, denoted as \( v_w \), plays a critical role in determining the dynamics of the transition and the resulting gravitational wave signals. Accurate computation of \( v_w \) requires solving the Boltzmann equation in the vicinity of the bubble wall, which is computationally challenging due to the non-equilibrium dynamics.

To simplify this computation, two methods are commonly used:
- **Fluid Ansatz**: Assumes a specific functional form for the particle distribution function, reducing the complexity of the Boltzmann equation.
- **Chebyshev Polynomial Expansion (WallGo)**: Expands the distribution function in terms of Chebyshev polynomials, allowing for a more systematic treatment of non-equilibrium effects.

The paper compares these methods in terms of accuracy, computational efficiency, and their applicability to mild and strong phase transitions.

---

### Implementation Details
The provided Python script, `implementation.py`, implements the following:
1. **Fluid Ansatz Method**:
   - Linearizes the Boltzmann equation under the assumption of mild phase transitions (\( \alpha \lesssim 0.01 \)).
   - Computes \( v_w \) for various particle interactions, including top-quark annihilation and scattering processes.

2. **WallGo Method**:
   - Uses Chebyshev polynomial expansion to solve the Boltzmann equation.
   - Benchmarks \( v_w \) against the Fluid Ansatz method and evaluates discrepancies when scattering processes are included.

3. **Non-linear Contributions**:
   - Investigates the impact of non-linear terms in the Boltzmann equation for strong phase transitions (\( \alpha \to 1 \)).
   - Highlights limitations of both methods and the need for approaches beyond the WKB approximation.

---

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/cosmological-phase-transitions.git
   cd cosmological-phase-transitions
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

---

## Usage

The repository provides a Python script, `implementation.py`, to compute bubble wall velocities using both the Fluid Ansatz and WallGo methods.

### Running the Script
To run the script, execute the following command:
```
python implementation.py --method fluid_ansatz --alpha 0.01
```

### Command-Line Arguments
- `--method`: Specifies the method to use (`fluid_ansatz` or `wallgo`).
- `--alpha`: Sets the strength of the phase transition (\( \alpha \)).
- `--include_scattering`: (Optional) Include scattering processes in the computation (default: `False`).

### Example Usage
1. Compute \( v_w \) using the Fluid Ansatz method for a mild phase transition (\( \alpha = 0.01 \)):
   ```
   python implementation.py --method fluid_ansatz --alpha 0.01
   ```

2. Compute \( v_w \) using the WallGo method for a strong phase transition (\( \alpha = 0.5 \)):
   ```
   python implementation.py --method wallgo --alpha 0.5
   ```

3. Include scattering processes in the Fluid Ansatz method:
   ```
   python implementation.py --method fluid_ansatz --alpha 0.01 --include_scattering
   ```

---

## Results

The script outputs:
- The computed bubble wall velocity (\( v_w \)).
- A comparison of results between the Fluid Ansatz and WallGo methods.
- Insights into the impact of scattering processes and non-linear contributions.

Example output:
```
Method: Fluid Ansatz
Alpha: 0.01
Scattering: Included
Bubble Wall Velocity (v_w): 0.56
```

---

## Contributing

We welcome contributions to improve the implementation or extend its capabilities. Please follow these steps:
1. Fork the repository.
2. Create a new branch (`feature/your-feature-name`).
3. Submit a pull request with a detailed description of your changes.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## References

- Gláuber C. Dorsch, Marek Lewicki, Daniel A. Pinto, *Benchmarking wall velocities in cosmological phase transitions: Fluid Ansatz and WallGo*, [arXiv:2607.18207v1](https://arxiv.org/pdf/2607.18207v1).

---

## Contact

For questions or feedback, please contact [your-email@example.com](mailto:your-email@example.com).