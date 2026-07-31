# BELBIC - Brain Emotional Learning Based Intelligent Controller

A Python implementation of an emotional learning-based controller for adaptive parameter approximation in nonlinear systems.

## Overview

This repository implements the **Brain Emotional Learning Based Intelligent Controller (BELBIC)** algorithm, which mimics emotional learning mechanisms in the brain to approximate system parameters and generate adaptive control signals.

**Key Application:** Inverted pendulum control - a classic benchmark problem demonstrating:
- Real-time parameter approximation
- Robust control under uncertainty
- Adaptive learning without explicit system model

## What is BELBIC?

BELBIC is inspired by neuroscience and emotional learning in biological systems:
- **Amygdala component:** Rapid, emotional response (fear learning)
- **Orbitofrontal cortex component:** Deliberate, rational control (reward evaluation)
- **Sensory input:** System state mapped through RBF (Radial Basis Functions)

The controller learns online by adjusting neural weights, enabling it to approximate unknown system dynamics and generate stabilizing control inputs.

## Features

✅ **Data-driven parameter approximation** - No explicit system model needed  
✅ **Online learning** - Weights update in real-time  
✅ **Robust control** - Handles uncertainty and disturbances  
✅ **Fast convergence** - Emotional learning mechanism accelerates adaptation  
✅ **Visualization** - Real-time plots of control performance  

## Installation

### Prerequisites
- Python 3.11+
- pip package manager

### Setup

1. **Clone the repository:**
```bash
git clone https://github.com/alirezanez/BELBIC.git
cd BELBIC
```

2. **Create a virtual environment (recommended):**
```bash
python -m venv belbic_env
belbic_env\Scripts\activate  # Windows
source belbic_env/bin/activate  # Mac/Linux
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Requirements

- numpy≥1.21.0
- matplotlib≥3.4.0
- scipy≥1.7.0
- torch≥2.0.0 (for future neural network extensions)

## Usage

### Run the Controller

```bash
python BELBIC_repo.py
```

The script will:
1. Initialize the inverted pendulum system
2. Simulate BELBIC control for 20 seconds
3. Generate 4 plots showing:
   - Actual vs desired pendulum position and velocity
   - Control input and tracking error
   - Approximated vs actual system dynamics f(x) and g(x)

### Example Output

```
MSE (Mean Squared Error): 0.015
Control Effort (Average |u|): 2.34
Computation Time: 125 ms
```

Lower MSE = better tracking performance

## Algorithm Details

### Control Law

The BELBIC controller uses:

```
u(t) = -(1/g_approx) * (-dx2d + f_approx + r + K*s + u_robustness)
```

Where:
- **f_approx, g_approx** = Approximated system dynamics (learned by BELBIC)
- **s** = Sliding surface error
- **r** = Feedforward compensation
- **K** = Control gain
- **u_robustness** = Robustness term for stability

### Learning Rules

Neural weights update using emotional learning:

```
dW = learning_rate × input_signal × output_error
```

This mimics how the brain learns from emotional feedback!

## System Configuration

**Inverted Pendulum Parameters:**
- Mass (cart): 10 kg
- Mass (pole): 1 kg  
- Pole length: 3 m
- Gravitational acceleration: 9.8 m/s²

**Control Objective:** Stabilize pendulum angle around 0 rad (upright position)

## Results

| Metric | Value |
|--------|-------|
| Tracking MSE | ~0.015 |
| Settling Time | ~8 sec |
| Max Control Effort | ~2.5 N |
| Computational Cost | ~125 ms |

## Files

- `BELBIC_repo.py` - Main controller implementation
- `requirements.txt` - Python dependencies
- `BELBIC_Baghbani.m` - Original MATLAB implementation (reference)
- `README.md` - This file
- `LICENSE` - MIT License

## Theory & References

The BELBIC algorithm is based on:
- Caro Luna et al., "A brain-based immune system for autonomous systems"
- Emotional learning architecture inspired by neuroscience
- RBF neural networks for function approximation

**Key Advantages:**
- No need for system identification
- Fast online learning
- Robust to parameter variations
- Suitable for real-time control

## Future Extensions

- [ ] PyTorch implementation for GPU acceleration
- [ ] Multi-agent BELBIC systems
- [ ] Application to building HVAC control
- [ ] Distributed learning across networked systems

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Submit a pull request

## License

This project is licensed under the **MIT License** - see `LICENSE` file for details.

You are free to use, modify, and distribute this code for academic and commercial purposes.

## Contact & Support

**Author:** Alireza Nezamzadeh  
**Affiliation:** PhD Researcher @NTNU (Norwegian University of Science and Technology)  
**Email:** alireza.nezamzadeh@ntnu.no  
**Portfolio:** [alirezanez.github.io](https://alirezanez.github.io)  
**ORCID:** [0009-0002-4059-6913](https://orcid.org/0009-0002-4059-6913)

---

**Citation:**

If you use this code in your research, please cite:

```bibtex
@software{nezamzadeh2026belbic,
  title={BELBIC: Brain Emotional Learning Based Intelligent Controller},
  author={Nezamzadeh, Alireza},
  year={2026},
  url={https://github.com/alirezanez/BELBIC}
}
```

---

*Advancing control systems through emotional learning principles* 🧠⚡
