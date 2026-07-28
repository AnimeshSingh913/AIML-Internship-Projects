"""
=====================================================
Utility Functions

Project : Lunar Lander using Stable-Baselines3
Author  : Animesh Singh Rathore

This file contains helper functions used
throughout the project.
=====================================================
"""

import os
import matplotlib.pyplot as plt


# =====================================================
# Create Project Directories
# =====================================================

def create_directories():
    """
    Create all required project folders
    if they do not already exist.
    """

    folders = [
        "models",
        "videos",
        "outputs",
        "images",
        "logs"
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)


# =====================================================
# Save Reward Plot
# =====================================================

def save_reward_plot(
    rewards,
    save_path="outputs/reward_plot.png"
):
    """
    Save the reward graph as a PNG image.

    Parameters
    ----------
    rewards : list
        List containing reward values.

    save_path : str
        Output path for the graph.
    """

    plt.figure(figsize=(10, 5))

    plt.plot(
        rewards,
        marker="o",
        linewidth=2,
        label="Reward"
    )

    plt.title("Reward per Episode")

    plt.xlabel("Episode")

    plt.ylabel("Reward")

    plt.grid(True)

    plt.legend()

    plt.tight_layout()

    plt.savefig(save_path)

    plt.close()

    print(f"\nReward plot saved successfully at:\n{save_path}")


# =====================================================
# Save Evaluation Results
# =====================================================

def save_evaluation_results(
    mean_reward,
    std_reward,
    save_path="outputs/evaluation_results.txt"
):
    """
    Save evaluation results to a text file.
    """

    with open(save_path, "w") as file:

        file.write("Lunar Lander Evaluation Results\n")
        file.write("=" * 40 + "\n\n")

        file.write(
            f"Average Reward : {mean_reward:.2f}\n"
        )

        file.write(
            f"Reward Std Dev : {std_reward:.2f}\n"
        )

    print(f"\nEvaluation results saved at:\n{save_path}")


# =====================================================
# Display Project Information
# =====================================================

def project_info():

    print("=" * 60)

    print("Lunar Lander using Stable-Baselines3")

    print("=" * 60)

    print("Algorithm   : PPO")

    print("Environment : LunarLander-v3")

    print("Framework   : Stable-Baselines3")

    print("Backend     : PyTorch")

    print("=" * 60)