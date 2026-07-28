# 🏎️ CartPole Reinforcement Learning using Deep Q-Network (DQN)

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-ee4c2c.svg)
![Gymnasium](https://img.shields.io/badge/Gymnasium-v0.28+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📌 Project Overview

This project implements a **Deep Q-Network (DQN)** agent using **PyTorch** to solve the classic **CartPole-v1** control environment from Gymnasium. The agent learns an optimal policy to balance a pole vertically on a moving cart by taking discrete actions (moving left or right) and maximizing cumulative discounted rewards over time.

---

## 🎯 Features

- 🧠 **Deep Q-Network Architecture**: Multi-layer perceptron neural network estimating action-value functions ($Q(s, a)$).
- 🔄 **Experience Replay Buffer**: Decouples temporal correlations in consecutive state transitions to stabilize neural network training.
- 🎯 **Target Network Mechanism**: Periodically updated target network prevents overestimation and oscillations during $Q$-value updates.
- 📉 **$\epsilon$-Greedy Exploration Strategy**: Smooth exponential decay from pure exploration ($\epsilon = 1.0$) to exploitation ($\epsilon \to \epsilon_{\text{min}}$).
- 📊 **Reward Curve Visualization**: Real-time evaluation and plotting of episode rewards across training steps.
- 💾 **Model Persistence**: Complete saving and reloading utilities for trained model weights.
- ☁️ **Google Colab & Local Ready**: Seamless execution across both cloud notebook environments and local machines.

---

## 🛠️ Tech Stack & Dependencies

- **Language**: Python 3.8+
- **Deep Learning Framework**: PyTorch (`torch`, `torch.nn`, `torch.optim`)
- **RL Environment**: Gymnasium (`gymnasium[classic_control]`)
- **Numerical Computing**: NumPy
- **Visualization**: Matplotlib

---

## 📂 Project Structure

```text
CartPole-Reinforcement-Learning-DQN/
│
├── CartPole_Reinforcement_Learning_DQN.ipynb  # Primary training and evaluation notebook
├── README.md                                  # Complete project documentation
├── requirements.txt                            # Python dependencies
└── .gitignore                                 # Git ignore rules
```

---

## 📐 Deep Q-Network Architecture & Hyperparameters

### Neural Network Topology
- **Input Layer**: State dimension ($4$ continuous variables: Cart Position, Cart Velocity, Pole Angle, Pole Angular Velocity)
- **Hidden Layer 1**: Dense Linear Layer ($4 \to 128$) + ReLU Activation
- **Hidden Layer 2**: Dense Linear Layer ($128 \to 128$) + ReLU Activation
- **Output Layer**: Dense Linear Layer ($128 \to 2$ discrete actions: Push Left, Push Right)

### Key Hyperparameters
| Hyperparameter | Value | Description |
| :--- | :--- | :--- |
| **Learning Rate ($\alpha$)** | `1e-3` | Adam optimizer learning rate |
| **Discount Factor ($\gamma$)** | `0.99` | Future reward discount factor |
| **Initial $\epsilon$** | `1.0` | Initial exploration probability |
| **Min $\epsilon$** | `0.05` | Minimum exploration floor |
| **$\epsilon$ Decay Rate** | `0.995` | Multiplicative decay factor per episode |
| **Batch Size** | `64` | Experience replay sampling batch size |
| **Replay Capacity** | `10,000` | Max transition tuples in buffer |
| **Target Update Freq** | Every 10 Episodes | Soft or hard update interval |

---

## 🚀 How to Run

### Option 1: Local Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/AnimeshSingh913/AIML-Internship-Projects.git
   cd AIML-Internship-Projects/CartPole-Reinforcement-Learning-DQN
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Linux/Mac:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch Jupyter Notebook**:
   ```bash
   jupyter notebook CartPole_Reinforcement_Learning_DQN.ipynb
   ```

### Option 2: Google Colab

1. Upload `CartPole_Reinforcement_Learning_DQN.ipynb` to Google Colab.
2. Run the top dependency installation cell: `!pip install gymnasium torch matplotlib numpy`.
3. Execute all cells sequentially.

---

## 📊 Performance & Results

- **Environment Goal**: Maintain pole balance until episode limit ($500$ steps for `CartPole-v1`).
- **Convergence Target**: Average cumulative reward $\ge 475$ over 100 consecutive episodes.
- **Training Progression**: The agent starts with random movements ($\epsilon = 1.0$), frequently dropping the pole in under 15 steps. By episode 150-250, the agent learns to stabilize the cart, achieving the maximum reward score of 500 points consistently.

---

## 🔮 Future Enhancements

- 🚀 **Double DQN (DDQN)**: Mitigate $Q$-value overestimation bias.
- ⚔️ **Dueling DQN**: Separate state-value $V(s)$ and advantage $A(s, a)$ estimations.
- 🎯 **Prioritized Experience Replay (PER)**: Sample transitions proportional to TD-error.
- 📈 **Policy Gradient Methods**: Extend to PPO (Proximal Policy Optimization) and A2C.

---

## 👨‍💻 Author

**Animesh Singh Rathore**  
B.Tech Computer Science and Engineering (Artificial Intelligence & Machine Learning)  
VIT Bhopal University  

GitHub: [AnimeshSingh913](https://github.com/AnimeshSingh913)  
LinkedIn: [Animesh Singh Rathore](https://www.linkedin.com/in/animesh-singh-rathore)

---

## 📜 License

This project is licensed under the MIT License - see the top-level repository LICENSE for details.