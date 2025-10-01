#!/usr/bin/env python3
"""
Workshop 5: Matrix Operations and Linear Transformations
Comprehensive linear algebra workshop focusing on matrix fundamentals and operations

This program implements 10 comprehensive matrix operation exercises:

1. Matrix Creation and Properties: Generate matrices using various methods
2. Basic Matrix Operations: Addition, subtraction, multiplication, scalar operations
3. Matrix Transposition: Transpose matrices and analyze property preservation
4. Determinant Calculation: Compute determinants using multiple methods
5. Matrix Inversion: Invert matrices and verify results
6. Eigenvalues and Eigenvectors: Perform eigendecomposition analysis
7. Linear System Solutions: Solve Ax = b systems with different approaches
8. Geometric Transformations: Apply rotation, scaling, and translation matrices
9. Matrix Decompositions: LU, QR, and SVD decompositions
10. Advanced Applications: Least squares fitting, PCA, and distance analysis

Features an integrated menu system with matplotlib/scipy visualizations to demonstrate
linear algebra concepts and scientific computing applications.

Author: Student
Architecture: Clean Architecture with proper layer separation
Technologies: NumPy, SciPy, Matplotlib, Clean Architecture principles
"""

import sys
from pathlib import Path

# Add the current directory to the Python path for imports
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

# Import the controller using absolute imports
from presentation.controllers.matrix_controller import MatrixController


def main():
    """
    Main function that runs the matrix operations workshop demonstration.

    Provides an interactive menu system where users can:
    - Run individual matrix operation exercises (1-10)
    - Experience comprehensive linear algebra concepts
    - View matplotlib visualizations of matrix operations
    - Learn advanced mathematical computing fundamentals
    """

    print("🔢 WORKSHOP 5: MATRIX OPERATIONS AND LINEAR TRANSFORMATIONS")
    print("Universidad Tecnológica de Pereira")
    print("=" * 80)
    print("🎯 Learning Objectives:")
    print("   • Understand matrix creation and properties analysis")
    print("   • Master basic matrix operations (addition, multiplication, etc.)")
    print("   • Apply advanced matrix analysis (determinants, eigenvalues)")
    print("   • Solve linear systems using various methods")
    print("   • Implement geometric transformations with matrices")
    print("   • Perform matrix decompositions (LU, QR, SVD)")
    print("   • Apply advanced linear algebra in real-world scenarios")
    print("   • Data visualization with matplotlib and scientific computing")
    print("=" * 80)

    try:
        # Initialize the main controller
        controller = MatrixController()

        # Run the interactive menu system
        controller.run_interactive_menu()

    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted by user.")
        sys.exit(0)

    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("Please ensure all dependencies are installed:")
        print("  - Python 3.11+")
        print("  - NumPy")
        print("  - SciPy")
        print("  - Matplotlib")
        print("  - All required packages from pyproject.toml")
        sys.exit(1)


def run_demonstration_mode():
    """
    Alternative function to run all exercises in demonstration mode.
    Useful for showcasing all matrix operation capabilities with sample data.
    """
    print("🚀 DEMONSTRATION MODE")
    print("Running all 10 matrix operation exercises with visualizations...")

    try:
        controller = MatrixController()
        controller.run_all_exercises()

    except KeyboardInterrupt:
        print("\\n\\n👋 Demonstration interrupted by user.")
    except Exception as e:
        print(f"\n❌ Error in demonstration: {e}")


if __name__ == "__main__":
    """
    Entry point of the program.

    Supports two modes:
    - Default: Interactive menu system
    - --demo: Run all exercises in demonstration mode with sample data
    """

    # Check if running in demonstration mode
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        run_demonstration_mode()
    else:
        main()