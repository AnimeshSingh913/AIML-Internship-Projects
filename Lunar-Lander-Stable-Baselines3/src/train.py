"""
=====================================================
Lunar Lander using Stable-Baselines3 (PPO)

Author : Animesh Singh Rathore
Environment : LunarLander-v3
Algorithm : PPO

This script trains a PPO agent,
evaluates it and saves the trained model.
=====================================================
"""

import os
import random
import numpy as np
import torch
import gymnasium as gym

from stable_baselines3 import PPO
from stable_baselines3.common.monitor import Monitor
from stable_baselines3.common.evaluation import evaluate_policy


# =====================================================
# Configuration
# =====================================================

MODEL_DIR = "models"
LOG_DIR = "logs"

MODEL_NAME = "ppo_lunar_lander"

TOTAL_TIMESTEPS = 500000

SEED = 42


# =====================================================
# Create folders
# =====================================================

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)


# =====================================================
# Set Random Seed
# =====================================================

random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)


# =====================================================
# Create Environment
# =====================================================

print("=" * 60)
print("Creating LunarLander Environment")
print("=" * 60)

env = Monitor(gym.make("LunarLander-v3"))

env.reset(seed=SEED)

print("\nEnvironment Created Successfully!\n")

print("Observation Space :", env.observation_space)
print("Action Space      :", env.action_space)


# =====================================================
# Create PPO Model
# =====================================================

print("\nCreating PPO Model...\n")

model = PPO(

    policy="MlpPolicy",

    env=env,

    verbose=1,

    learning_rate=3e-4,

    n_steps=2048,

    batch_size=64,

    n_epochs=10,

    gamma=0.99,

    gae_lambda=0.95,

    clip_range=0.2,

    ent_coef=0.0,

    tensorboard_log=LOG_DIR

)

print("Model Created Successfully!\n")


# =====================================================
# Train Model
# =====================================================

print("=" * 60)
print("Training Started")
print("=" * 60)

model.learn(

    total_timesteps=TOTAL_TIMESTEPS,

    progress_bar=True

)

print("\nTraining Completed Successfully!")


# =====================================================
# Save Model
# =====================================================

model_path = os.path.join(

    MODEL_DIR,

    MODEL_NAME

)

model.save(model_path)

print(f"\nModel Saved Successfully : {model_path}.zip")


# =====================================================
# Evaluate Model
# =====================================================

print("\nEvaluating Model...\n")

evaluation_env = Monitor(

    gym.make("LunarLander-v3")

)

mean_reward, std_reward = evaluate_policy(

    model,

    evaluation_env,

    n_eval_episodes=50,

    deterministic=True

)

print("=" * 60)
print("Evaluation Results")
print("=" * 60)

print(f"Average Reward : {mean_reward:.2f}")

print(f"Reward Std Dev : {std_reward:.2f}")

evaluation_env.close()


# =====================================================
# Close Environment
# =====================================================

env.close()

print("\nEnvironment Closed Successfully.")

print("\nProject Finished Successfully.")