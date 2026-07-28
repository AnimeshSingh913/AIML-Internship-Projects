"""
=====================================================
Lunar Lander using Stable-Baselines3 (PPO)

Author : Animesh Singh Rathore

Main entry point for the project.
=====================================================
"""

import os
import sys


# =====================================================
# Configuration
# =====================================================

MODEL_PATH = "models/ppo_lunar_lander.zip"


# =====================================================
# Utility Functions
# =====================================================

def clear_screen():
    """Clear terminal screen."""

    os.system("cls" if os.name == "nt" else "clear")


def pause():
    """Wait for user input."""

    input("\nPress Enter to continue...")


# =====================================================
# Train Model
# =====================================================

def train_model():

    clear_screen()

    print("=" * 60)
    print("Training PPO Agent")
    print("=" * 60)

    os.system(f'"{sys.executable}" src/train.py')

    pause()


# =====================================================
# Test Model
# =====================================================

def test_model():

    clear_screen()

    if not os.path.exists(MODEL_PATH):

        print("=" * 60)
        print("Model Not Found!")
        print("=" * 60)

        print("\nPlease train the model first.")

        pause()

        return

    print("=" * 60)
    print("Testing PPO Agent")
    print("=" * 60)

    os.system(f'"{sys.executable}" src/test.py')

    pause()


# =====================================================
# Generate Reward Plot
# =====================================================

def generate_plot():

    clear_screen()

    print("=" * 60)
    print("Generating Reward Plot")
    print("=" * 60)

    os.system(f'"{sys.executable}" src/generate_plot.py')

    pause()


# =====================================================
# Main Menu
# =====================================================

def menu():

    while True:

        clear_screen()

        print("=" * 60)
        print(" Lunar Lander using Stable-Baselines3 ")
        print("=" * 60)

        print("\n1. Train Model")
        print("2. Test Model")
        print("3. Generate Reward Plot")
        print("4. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            train_model()

        elif choice == "2":

            test_model()

        elif choice == "3":

            generate_plot()

        elif choice == "4":

            print("\nThank you for using the project!")

            break

        else:

            print("\nInvalid Choice!")

            pause()


# =====================================================
# Main Function
# =====================================================

if __name__ == "__main__":

    menu()