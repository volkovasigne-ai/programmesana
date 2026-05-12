import subprocess
import sys

while True:
    examples = [
        "example01_array_creation",
        "example02_arange_reshape",
        "example03_zeros_ones",
        "example04_linspace",
        "example05_ones",
        "example06_full",
        "example07_eye",
        "example08_random_rand",
        "example09_sum",
        "example10_mean",
        "example11_std",
        "example12_max",
        "example13_min",
        "example14_reshape",
        "example15_flatten",
    ]

    # display examples
    print("\nAvailable examples:")
    for i, example in enumerate(examples, 1):
        print(f"{i}. {example}")

    # get user choice
    choice = int(input("\nSelect example (1-15): "))

    # run selected example
    if 1 <= choice <= 15:
        example_name = examples[choice - 1]
        subprocess.run([sys.executable, f"examples/{example_name}.py"])
    else:
        print("Invalid choice")

    input("\nPress Enter to continue...")