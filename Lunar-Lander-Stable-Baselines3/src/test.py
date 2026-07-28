"""
=====================================================
Lunar Lander using Stable-Baselines3 (PPO)

Author : Animesh Singh Rathore

Loads the trained model, evaluates multiple episodes,
records every episode, and keeps only the best video.
=====================================================
"""

import os
import shutil
import gymnasium as gym

from gymnasium.wrappers import RecordVideo
from stable_baselines3 import PPO

# =====================================================
# Configuration
# =====================================================

MODEL_PATH = "models/ppo_lunar_lander"

VIDEO_FOLDER = "videos"

EPISODES = 20          # Number of evaluation episodes
TARGET_REWARD = 230    # Stop early if a very good landing is found


# =====================================================
# Delete Old Videos
# =====================================================

if os.path.exists(VIDEO_FOLDER):
    shutil.rmtree(VIDEO_FOLDER)

os.makedirs(VIDEO_FOLDER, exist_ok=True)


# =====================================================
# Load Model
# =====================================================

print("=" * 60)
print("Loading Trained Model")
print("=" * 60)

model = PPO.load(MODEL_PATH)

print("Model Loaded Successfully!\n")


best_reward = float("-inf")
best_video = None


# =====================================================
# Evaluate Episodes
# =====================================================

for episode in range(EPISODES):

    print(f"\nEpisode {episode + 1}")

    env = gym.make(
        "LunarLander-v3",
        render_mode="rgb_array"
    )

    env = RecordVideo(
        env,
        video_folder=VIDEO_FOLDER,
        episode_trigger=lambda x: True,
        name_prefix=f"episode_{episode + 1}"
    )

    observation, info = env.reset()

    terminated = False
    truncated = False

    total_reward = 0

    while not (terminated or truncated):

        action, _ = model.predict(
            observation,
            deterministic=True
        )

        observation, reward, terminated, truncated, info = env.step(action)

        total_reward += reward

    env.close()

    print(f"Reward : {total_reward:.2f}")

    # Find recorded video
    current_video = None

    for file in os.listdir(VIDEO_FOLDER):
        if file.startswith(f"episode_{episode + 1}") and file.endswith(".mp4"):
            current_video = os.path.join(VIDEO_FOLDER, file)
            break

    if total_reward > best_reward:

        best_reward = total_reward

        best_video = current_video

        print("New Best Episode!")

        # Delete previous videos
        for file in os.listdir(VIDEO_FOLDER):

            path = os.path.join(VIDEO_FOLDER, file)

            if path != best_video:
                os.remove(path)

    else:

        if current_video and os.path.exists(current_video):
            os.remove(current_video)

    if best_reward >= TARGET_REWARD:

        print("\nExcellent landing found!")
        break


print("\n" + "=" * 60)
print("Evaluation Completed")
print("=" * 60)

print(f"Best Reward : {best_reward:.2f}")

print(f"Best Video : {best_video}")

print("=" * 60)