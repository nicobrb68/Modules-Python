import sys
from importlib.metadata import version, PackageNotFoundError


def check_dependency(package_name: str, description: str) -> bool:
    """
    check if the package is installed
    """
    try:
        pkg_version = version(package_name)
        print(f"[OK] {package_name} ({pkg_version}) - {description}")
        return True
    except PackageNotFoundError:
        print(f"[KO] {package_name} Package not found. Install it and retry!")
        return False


def run_analysis():
    """
    generate a graphic with random values
    """
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt

    """ random value """
    print("Processing 1000 data points...")
    data_size = 1000
    # "anomaly_level as the bottom of the tab with hist
    tab = pd.DataFrame({
        "anomaly_level": np.random.normal(0, 1, data_size),
        "signal_strength": np.random.uniform(0, 100, data_size)
    })

    # generate the tab / hist = histogram /bin = nb of limb
    print("Generating visualization...")
    plt.figure(figsize=(10, 6))
    plt.hist(tab['anomaly_level'], bins=300, color='purple', alpha=0.8)
    plt.title('Matrix System Anomalies Distribution')
    plt.xlabel('Anomaly Level')
    plt.ylabel('Frequency')
    plt.grid(True, alpha=1)

    print("\nAnalysis complete!")
    # save it in a file
    output_file = "matrix_analysis.png"
    plt.savefig(output_file)
    print(f"Results saved to: {output_file}")


def main():
    print("\nLOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")

    # list of dependancies
    required = [
        ("pandas", "Data manipulation ready"),
        ("numpy", "Numerical computations ready"),
        ("matplotlib", "Visualization ready"),
        ("requests", "Network access ready")
    ]

    # if one's missing -> we exit
    all_installed = True
    for package, desc in required:
        if not check_dependency(package, desc):
            all_installed = False

    if not all_installed:
        print("\nWARNING: Missing dependencies! The Matrix is unstable.")
        sys.exit(1)

    # everything's fine
    print("\nAnalyzing Matrix data...")
    run_analysis()


if __name__ == "__main__":
    main()
