"""
Presentation layer controller for Workshop 5: Matrix Operations and Linear Transformations.
Orchestrates all matrix exercises with interactive user interface.
"""

import sys
from typing import Optional, List, Tuple, Dict, Any
import numpy as np

# Import domain use cases
from domain.use_cases.matrix_exercises import (
    MatrixCreationUseCase,
    MatrixBasicOperationsUseCase,
    MatrixTranspositionUseCase,
    DeterminantCalculationUseCase,
    MatrixInversionUseCase,
    EigenvaluesEigenvectorsUseCase,
    LinearSystemSolutionUseCase,
    GeometricTransformationsUseCase,
    MatrixDecompositionsUseCase,
    AdvancedApplicationsUseCase
)

# Import infrastructure adapters
from infrastructure.adapters.matrix_input_output import MatrixInputAdapter, MatrixOutputAdapter
from infrastructure.adapters.matrix_visualization import MatrixVisualizationAdapter


class MatrixController:
    """Main controller for matrix operations workshop"""

    def __init__(self):
        # Initialize use cases
        self.matrix_creation = MatrixCreationUseCase()
        self.basic_operations = MatrixBasicOperationsUseCase()
        self.transposition = MatrixTranspositionUseCase()
        self.determinant_calc = DeterminantCalculationUseCase()
        self.matrix_inversion = MatrixInversionUseCase()
        self.eigen_analysis = EigenvaluesEigenvectorsUseCase()
        self.linear_systems = LinearSystemSolutionUseCase()
        self.transformations = GeometricTransformationsUseCase()
        self.decompositions = MatrixDecompositionsUseCase()
        self.advanced_apps = AdvancedApplicationsUseCase()

        # Initialize adapters
        self.input_adapter = MatrixInputAdapter()
        self.output_adapter = MatrixOutputAdapter()
        self.visualization_adapter = MatrixVisualizationAdapter()

        # Storage for user matrices
        self.user_matrices: Dict[str, np.ndarray] = {}

    def run_interactive_menu(self) -> None:
        """Run the main interactive menu system"""
        while True:
            self._display_main_menu()
            choice = self.input_adapter.get_int_input("\n📝 Enter your choice (1-11): ", 1, 11)

            try:
                if choice == 1:
                    self.run_exercise_1()
                elif choice == 2:
                    self.run_exercise_2()
                elif choice == 3:
                    self.run_exercise_3()
                elif choice == 4:
                    self.run_exercise_4()
                elif choice == 5:
                    self.run_exercise_5()
                elif choice == 6:
                    self.run_exercise_6()
                elif choice == 7:
                    self.run_exercise_7()
                elif choice == 8:
                    self.run_exercise_8()
                elif choice == 9:
                    self.run_exercise_9()
                elif choice == 10:
                    self.run_exercise_10()
                elif choice == 11:
                    self.output_adapter.print_success("Thank you for using Workshop 5! 👋 Goodbye!")
                    break

                if choice != 11:
                    self.output_adapter.wait_for_enter()

            except Exception as e:
                self.output_adapter.print_error(f"An error occurred: {str(e)}")
                self.output_adapter.wait_for_enter()

    def _display_main_menu(self) -> None:
        """Display the main menu"""
        self.output_adapter.print_header("🔢 WORKSHOP 5: MATRIX OPERATIONS AND LINEAR TRANSFORMATIONS", "=", 80)
        print("""
🎯 Choose an exercise:

📊 BASIC MATRIX OPERATIONS:
   1. 🏗️  Matrix Creation and Properties
   2. ➕  Basic Matrix Operations (Addition, Subtraction, Multiplication)
   3. 🔄  Matrix Transposition

🧮 ADVANCED MATRIX ANALYSIS:
   4. 🎯  Determinant Calculation
   5. 🔧  Matrix Inversion
   6. ⚡  Eigenvalues and Eigenvectors

📐 LINEAR ALGEBRA APPLICATIONS:
   7. 📈  Linear System Solutions
   8. 🌀  Geometric Transformations
   9. 🔬  Matrix Decompositions (LU, QR, SVD)
  10. 🚀  Advanced Applications (Least Squares, PCA)

  11. 🚪  Exit Program
        """)

    def run_exercise_1(self) -> None:
        """Exercise 1: Matrix Creation and Properties"""
        self.output_adapter.print_header("EXERCISE 1: MATRIX CREATION AND PROPERTIES", "🏗️", 70)

        # Choose creation method
        methods = [
            "Manual input",
            "Zero matrix",
            "Ones matrix",
            "Identity matrix",
            "Random matrix"
        ]

        method_choice = self.input_adapter.choose_from_options(
            "🔧 Choose matrix creation method:", methods
        )

        if method_choice == 0:  # Manual input
            rows, cols = self.input_adapter.get_matrix_dimensions("📐 Enter matrix dimensions:")
            values = self.input_adapter.get_matrix_manual_input(rows, cols)
            result = self.matrix_creation.create_matrix_manual(rows, cols, values)

        elif method_choice == 1:  # Zero matrix
            rows, cols = self.input_adapter.get_matrix_dimensions("📐 Enter matrix dimensions:")
            result = self.matrix_creation.create_matrix_zeros(rows, cols)

        elif method_choice == 2:  # Ones matrix
            rows, cols = self.input_adapter.get_matrix_dimensions("📐 Enter matrix dimensions:")
            result = self.matrix_creation.create_matrix_ones(rows, cols)

        elif method_choice == 3:  # Identity matrix
            size = self.input_adapter.get_square_matrix_size("📐 Enter matrix size:")
            result = self.matrix_creation.create_identity_matrix(size)

        elif method_choice == 4:  # Random matrix
            rows, cols = self.input_adapter.get_matrix_dimensions("📐 Enter matrix dimensions:")
            min_val = self.input_adapter.get_float_input("📝 Enter minimum value: ")
            max_val = self.input_adapter.get_float_input("📝 Enter maximum value: ")
            result = self.matrix_creation.create_random_matrix(rows, cols, min_val, max_val)

        # Display results
        self.output_adapter.print_matrix(result.matrix, result.description, show_properties=True)

        # Store matrix for later use
        matrix_name = f"matrix_{len(self.user_matrices) + 1}"
        self.user_matrices[matrix_name] = result.matrix
        self.output_adapter.print_info(f"Matrix stored as '{matrix_name}' for later use")

        # Optional visualization
        if self.input_adapter.get_yes_no_input("🎨 Show visualization?"):
            self.visualization_adapter.visualize_matrix(result.matrix, result.description)

    def run_exercise_2(self) -> None:
        """Exercise 2: Basic Matrix Operations"""
        self.output_adapter.print_header("EXERCISE 2: BASIC MATRIX OPERATIONS", "➕", 70)

        # Choose operation
        operations = [
            "Matrix Addition",
            "Matrix Subtraction",
            "Matrix Multiplication",
            "Scalar Multiplication"
        ]

        operation_choice = self.input_adapter.choose_from_options(
            "🧮 Choose operation:", operations
        )

        if operation_choice in [0, 1, 2]:  # Binary operations
            matrix_a = self._get_or_create_matrix("first matrix (A)")

            if operation_choice == 2:  # Multiplication
                self.output_adapter.print_info(f"Matrix A shape: {matrix_a.shape}")
                self.output_adapter.print_info("Matrix B columns must equal Matrix A rows for multiplication")
                required_rows = matrix_a.shape[1]
                cols = self.input_adapter.get_int_input(f"📝 Enter number of columns for Matrix B: ", 1, 10)
                matrix_b = self._create_compatible_matrix(required_rows, cols, "Matrix B")
            else:  # Addition/Subtraction
                self.output_adapter.print_info(f"Matrix A shape: {matrix_a.shape}")
                self.output_adapter.print_info("Matrix B must have the same dimensions for addition/subtraction")
                matrix_b = self._create_compatible_matrix(matrix_a.shape[0], matrix_a.shape[1], "Matrix B")

            # Perform operation
            if operation_choice == 0:
                result = self.basic_operations.add_matrices(matrix_a, matrix_b)
            elif operation_choice == 1:
                result = self.basic_operations.subtract_matrices(matrix_a, matrix_b)
            elif operation_choice == 2:
                result = self.basic_operations.multiply_matrices(matrix_a, matrix_b)

        else:  # Scalar multiplication
            matrix_a = self._get_or_create_matrix("matrix")
            scalar = self.input_adapter.get_float_input("📝 Enter scalar value: ")
            result = self.basic_operations.scalar_multiply(matrix_a, scalar)
            matrix_b = np.array([[scalar]])  # For visualization

        # Display results
        self.output_adapter.print_matrix_operation_result(
            result.operation, result.operand_a, result.operand_b,
            result.result_matrix, result.execution_time
        )

        # Optional visualization
        if self.input_adapter.get_yes_no_input("🎨 Show visualization?"):
            self.visualization_adapter.visualize_matrix_operation(
                result.operand_a, result.operand_b, result.result_matrix, result.operation
            )

    def run_exercise_3(self) -> None:
        """Exercise 3: Matrix Transposition"""
        self.output_adapter.print_header("EXERCISE 3: MATRIX TRANSPOSITION", "🔄", 70)

        matrix = self._get_or_create_matrix("matrix to transpose")
        result = self.transposition.transpose_matrix(matrix)

        # Display results
        self.output_adapter.print_matrix(result.original_matrix, "Original Matrix")
        self.output_adapter.print_matrix(result.transformed_matrix, "Transposed Matrix")

        if result.properties_preserved:
            self.output_adapter.print_info(f"Properties preserved: {', '.join(result.properties_preserved)}")

        # Optional visualization
        if self.input_adapter.get_yes_no_input("🎨 Show visualization?"):
            matrices = [
                (result.original_matrix, "Original"),
                (result.transformed_matrix, "Transposed")
            ]
            self.visualization_adapter.visualize_matrix_operation(
                result.original_matrix, result.transformed_matrix,
                result.transformed_matrix, "transposition"
            )

    def run_exercise_4(self) -> None:
        """Exercise 4: Determinant Calculation"""
        self.output_adapter.print_header("EXERCISE 4: DETERMINANT CALCULATION", "🎯", 70)

        matrix = self._get_or_create_square_matrix("matrix for determinant calculation")

        # Choose calculation method
        if matrix.shape == (2, 2):
            methods = ["NumPy calculation", "Manual 2×2 calculation"]
            method_choice = self.input_adapter.choose_from_options("🔧 Choose calculation method:", methods)

            if method_choice == 0:
                result = self.determinant_calc.calculate_determinant(matrix)
            else:
                result = self.determinant_calc.calculate_determinant_manual_2x2(matrix)
        else:
            result = self.determinant_calc.calculate_determinant(matrix)

        # Display results
        self.output_adapter.print_matrix(result.matrix, "Matrix")
        print(f"\\n🎯 Determinant Results:")
        print(f"   Determinant: {result.determinant:.8f}")
        print(f"   Is singular: {'Yes' if result.is_singular else 'No'}")
        print(f"   Calculation method: {result.calculation_method}")

        if result.calculation_method == "manual_2x2":
            print(f"\\n📝 Manual calculation: ({matrix[0,0]} × {matrix[1,1]}) - ({matrix[0,1]} × {matrix[1,0]}) = {result.determinant:.8f}")

        # Optional visualization
        if self.input_adapter.get_yes_no_input("🎨 Show matrix visualization?"):
            self.visualization_adapter.visualize_matrix(result.matrix, f"Matrix (det = {result.determinant:.4f})")

    def run_exercise_5(self) -> None:
        """Exercise 5: Matrix Inversion"""
        self.output_adapter.print_header("EXERCISE 5: MATRIX INVERSION", "🔧", 70)

        matrix = self._get_or_create_square_matrix("matrix for inversion")
        result = self.matrix_inversion.invert_matrix(matrix)

        # Display results
        self.output_adapter.print_matrix(result.original_matrix, "Original Matrix")

        if result.is_invertible:
            self.output_adapter.print_success("Matrix is invertible!")
            self.output_adapter.print_matrix(result.inverse_matrix, "Inverse Matrix")
            print(f"\\n📊 Inversion Analysis:")
            print(f"   Condition number: {result.condition_number:.2e}")

            if result.condition_number > 1e12:
                self.output_adapter.print_warning("Matrix is poorly conditioned (near singular)")

            # Show verification
            if result.verification_product is not None:
                max_error = np.max(np.abs(result.verification_product - np.eye(matrix.shape[0])))
                print(f"   Verification error (max): {max_error:.2e}")

                if max_error < 1e-10:
                    self.output_adapter.print_success("Inversion verified successfully!")
        else:
            self.output_adapter.print_error("Matrix is not invertible (singular)")

        # Optional visualization
        if self.input_adapter.get_yes_no_input("🎨 Show visualization?") and result.is_invertible:
            matrices = [
                (result.original_matrix, "Original"),
                (result.inverse_matrix, "Inverse")
            ]
            self.visualization_adapter.visualize_matrix_operation(
                result.original_matrix, result.inverse_matrix,
                result.verification_product, "inversion"
            )

    def run_exercise_6(self) -> None:
        """Exercise 6: Eigenvalues and Eigenvectors"""
        self.output_adapter.print_header("EXERCISE 6: EIGENVALUES AND EIGENVECTORS", "⚡", 70)

        matrix = self._get_or_create_square_matrix("matrix for eigendecomposition")
        result = self.eigen_analysis.calculate_eigenvalues_eigenvectors(matrix)

        # Display results
        self.output_adapter.print_matrix(result.matrix, "Matrix")
        self.output_adapter.print_eigenvalue_results(result.eigenvalues, result.eigenvectors)

        print(f"\\n📊 Eigenanalysis Summary:")
        print(f"   Matrix is symmetric: {'Yes' if result.is_symmetric else 'No'}")
        print(f"   Spectral radius: {result.spectral_radius:.6f}")

        if result.is_symmetric:
            self.output_adapter.print_info("Symmetric matrices have real eigenvalues and orthogonal eigenvectors")

        # Optional visualization
        if self.input_adapter.get_yes_no_input("🎨 Show visualization?"):
            self.visualization_adapter.visualize_eigenvalues_eigenvectors(
                result.matrix, result.eigenvalues, result.eigenvectors
            )

    def run_exercise_7(self) -> None:
        """Exercise 7: Linear System Solutions"""
        self.output_adapter.print_header("EXERCISE 7: LINEAR SYSTEM SOLUTIONS", "📈", 70)

        # Get coefficient matrix
        self.output_adapter.print_info("Setting up linear system Ax = b")
        matrix_a = self._get_or_create_matrix("coefficient matrix A")

        # Get constant vector
        vector_size = matrix_a.shape[0]
        constant_values = self.input_adapter.get_vector_input(vector_size, "constant vector b")
        vector_b = np.array(constant_values)

        result = self.linear_systems.solve_linear_system(matrix_a, vector_b)

        # Display results
        self.output_adapter.print_linear_system_result(
            result.coefficient_matrix, result.constant_vector,
            result.solution, result.solution_type, result.residual_norm
        )

        # Optional visualization
        if self.input_adapter.get_yes_no_input("🎨 Show system visualization?"):
            self.visualization_adapter.visualize_linear_system(
                result.coefficient_matrix, result.constant_vector, result.solution
            )

    def run_exercise_8(self) -> None:
        """Exercise 8: Geometric Transformations"""
        self.output_adapter.print_header("EXERCISE 8: GEOMETRIC TRANSFORMATIONS", "🌀", 70)

        # Choose transformation type
        transformations = ["Rotation", "Scaling", "Translation"]
        transform_choice = self.input_adapter.choose_from_options(
            "🔄 Choose transformation type:", transformations
        )

        transform_type = transformations[transform_choice].lower()

        # Get transformation parameters
        parameters = self.input_adapter.get_transformation_parameters(transform_type)

        # Create transformation matrix
        if transform_type == "rotation":
            matrix = self.transformations.create_rotation_matrix_2d(parameters["angle"])
        elif transform_type == "scaling":
            matrix = self.transformations.create_scaling_matrix_2d(parameters["scale_x"], parameters["scale_y"])
        elif transform_type == "translation":
            matrix = self.transformations.create_translation_matrix_2d(parameters["dx"], parameters["dy"])

        # Get points to transform
        num_points = self.input_adapter.get_int_input("📝 Enter number of points to transform: ", 3, 20)
        point_coords = self.input_adapter.get_points_input(num_points)
        points = np.array(point_coords)

        # Apply transformation
        result = self.transformations.apply_transformation(points, matrix, transform_type, parameters)

        # Display results
        self.output_adapter.print_transformation_result(
            result.transformation_type, result.parameters, len(result.original_points)
        )

        # Optional visualization
        if self.input_adapter.get_yes_no_input("🎨 Show transformation visualization?"):
            self.visualization_adapter.visualize_geometric_transformation(
                result.original_points, result.transformed_points,
                result.transformation_matrix, result.transformation_type
            )

    def run_exercise_9(self) -> None:
        """Exercise 9: Matrix Decompositions"""
        self.output_adapter.print_header("EXERCISE 9: MATRIX DECOMPOSITIONS", "🔬", 70)

        matrix = self._get_or_create_matrix("matrix for decomposition")

        # Choose decomposition type
        decompositions = ["LU Decomposition", "QR Decomposition", "SVD (Singular Value Decomposition)"]
        decomp_choice = self.input_adapter.choose_from_options(
            "🔧 Choose decomposition type:", decompositions
        )

        if decomp_choice == 0:  # LU
            result = self.decompositions.lu_decomposition(matrix)
        elif decomp_choice == 1:  # QR
            result = self.decompositions.qr_decomposition(matrix)
        elif decomp_choice == 2:  # SVD
            result = self.decompositions.svd_decomposition(matrix)

        # Display results
        self.output_adapter.print_decomposition_result(
            result.decomposition_type, result.factors, result.reconstruction_error
        )

        # Optional visualization
        if self.input_adapter.get_yes_no_input("🎨 Show decomposition visualization?"):
            self.visualization_adapter.visualize_matrix_decomposition(
                result.original_matrix, result.factors, result.decomposition_type
            )

    def run_exercise_10(self) -> None:
        """Exercise 10: Advanced Applications"""
        self.output_adapter.print_header("EXERCISE 10: ADVANCED APPLICATIONS", "🚀", 70)

        # Choose application
        applications = [
            "Least Squares Polynomial Fitting",
            "Principal Component Analysis (PCA)",
            "Distance Matrix Analysis"
        ]

        app_choice = self.input_adapter.choose_from_options(
            "🎯 Choose advanced application:", applications
        )

        if app_choice == 0:  # Least squares fitting
            self._run_least_squares_fitting()
        elif app_choice == 1:  # PCA
            self._run_pca_analysis()
        elif app_choice == 2:  # Distance matrix
            self._run_distance_matrix_analysis()

    def _run_least_squares_fitting(self) -> None:
        """Run least squares polynomial fitting"""
        self.output_adapter.print_info("Polynomial Least Squares Fitting")

        # Get data points
        num_points = self.input_adapter.get_int_input("📝 Enter number of data points: ", 5, 50)

        print("\n📝 Enter data points (x, y):")
        x_data = []
        y_data = []

        for i in range(num_points):
            while True:
                try:
                    point_input = input(f"Point {i+1} (x y): ").strip()
                    x, y = map(float, point_input.split())
                    x_data.append(x)
                    y_data.append(y)
                    break
                except ValueError:
                    print("❌ Please enter two numbers separated by space (x y).")

        x_array = np.array(x_data)
        y_array = np.array(y_data)

        degree = self.input_adapter.get_polynomial_degree()

        result = self.advanced_apps.least_squares_fitting(x_array, y_array, degree)

        # Display results
        self.output_adapter.print_advanced_application_result(
            result.application_type, result.parameters, result.metrics
        )

    def _run_pca_analysis(self) -> None:
        """Run PCA analysis"""
        self.output_adapter.print_info("Principal Component Analysis")

        # Get data generation parameters
        params = self.input_adapter.get_data_generation_parameters()

        # Generate synthetic data
        np.random.seed(42)  # For reproducibility
        data = np.random.randn(params["num_points"], params["num_features"])

        # Add some correlation and noise
        if params["num_features"] >= 2:
            data[:, 1] = 0.5 * data[:, 0] + params["noise_level"] * np.random.randn(params["num_points"])

        n_components = self.input_adapter.get_pca_components(min(params["num_features"], 5))

        result = self.advanced_apps.basic_pca(data, n_components)

        # Display results
        self.output_adapter.print_advanced_application_result(
            result.application_type, result.parameters, result.metrics
        )

    def _run_distance_matrix_analysis(self) -> None:
        """Run distance matrix analysis"""
        self.output_adapter.print_info("Distance Matrix Analysis")

        num_points = self.input_adapter.get_int_input("📝 Enter number of points: ", 3, 20)
        dimensions = self.input_adapter.get_int_input("📝 Enter number of dimensions: ", 2, 5)

        # Generate random points
        points = np.random.uniform(-10, 10, (num_points, dimensions))

        result = self.advanced_apps.distance_matrix_analysis(points)

        # Display results
        self.output_adapter.print_advanced_application_result(
            result.application_type, result.parameters, result.metrics
        )

    def _get_or_create_matrix(self, purpose: str) -> np.ndarray:
        """Get existing matrix or create new one"""
        if self.user_matrices:
            self.output_adapter.print_info("Available matrices:")
            for name, matrix in self.user_matrices.items():
                print(f"   {name}: {matrix.shape}")

            use_existing = self.input_adapter.get_yes_no_input(f"Use existing matrix for {purpose}?")

            if use_existing:
                matrix_names = list(self.user_matrices.keys())
                choice = self.input_adapter.choose_from_options("Choose matrix:", matrix_names)
                return self.user_matrices[matrix_names[choice]]

        # Create new matrix
        return self._create_new_matrix(purpose)

    def _get_or_create_square_matrix(self, purpose: str) -> np.ndarray:
        """Get existing square matrix or create new one"""
        if self.user_matrices:
            square_matrices = {name: matrix for name, matrix in self.user_matrices.items()
                             if matrix.shape[0] == matrix.shape[1]}

            if square_matrices:
                self.output_adapter.print_info("Available square matrices:")
                for name, matrix in square_matrices.items():
                    print(f"   {name}: {matrix.shape}")

                use_existing = self.input_adapter.get_yes_no_input(f"Use existing square matrix for {purpose}?")

                if use_existing:
                    matrix_names = list(square_matrices.keys())
                    choice = self.input_adapter.choose_from_options("Choose matrix:", matrix_names)
                    return square_matrices[matrix_names[choice]]

        # Create new square matrix
        size = self.input_adapter.get_square_matrix_size(f"📐 Enter size for {purpose}:")
        values = self.input_adapter.get_matrix_manual_input(size, size)
        return np.array(values, dtype=float)

    def _create_new_matrix(self, purpose: str) -> np.ndarray:
        """Create a new matrix"""
        rows, cols = self.input_adapter.get_matrix_dimensions(f"📐 Enter dimensions for {purpose}:")
        values = self.input_adapter.get_matrix_manual_input(rows, cols)
        return np.array(values, dtype=float)

    def _create_compatible_matrix(self, rows: int, cols: int, name: str) -> np.ndarray:
        """Create a matrix with specific dimensions"""
        values = self.input_adapter.get_matrix_manual_input(rows, cols)
        return np.array(values, dtype=float)

    def run_all_exercises(self) -> None:
        """Run all exercises in demonstration mode"""
        self.output_adapter.print_header("🚀 DEMONSTRATION MODE - ALL EXERCISES", "=", 80)

        try:
            # Create sample matrices for demonstration
            self._setup_demo_matrices()

            exercises = [
                ("Matrix Creation and Properties", self._demo_exercise_1),
                ("Basic Matrix Operations", self._demo_exercise_2),
                ("Matrix Transposition", self._demo_exercise_3),
                ("Determinant Calculation", self._demo_exercise_4),
                ("Matrix Inversion", self._demo_exercise_5),
                ("Eigenvalues and Eigenvectors", self._demo_exercise_6),
                ("Linear System Solutions", self._demo_exercise_7),
                ("Geometric Transformations", self._demo_exercise_8),
                ("Matrix Decompositions", self._demo_exercise_9),
                ("Advanced Applications", self._demo_exercise_10)
            ]

            for i, (name, exercise_func) in enumerate(exercises, 1):
                self.output_adapter.print_header(f"DEMO {i}: {name.upper()}", "🎯", 70)
                exercise_func()
                self.output_adapter.wait_for_enter(f"Press Enter to continue to next exercise...")

        except KeyboardInterrupt:
            self.output_adapter.print_info("\\nDemo interrupted by user.")

    def _setup_demo_matrices(self) -> None:
        """Setup sample matrices for demonstration"""
        # 3x3 sample matrix
        sample_3x3 = np.array([[2, 1, 3], [1, 4, 2], [3, 2, 5]], dtype=float)
        self.user_matrices['demo_3x3'] = sample_3x3

        # 2x2 sample matrix
        sample_2x2 = np.array([[3, 1], [2, 4]], dtype=float)
        self.user_matrices['demo_2x2'] = sample_2x2

    def _demo_exercise_1(self) -> None:
        """Demo: Matrix Creation"""
        result = self.matrix_creation.create_random_matrix(3, 3, 1, 10)
        self.output_adapter.print_matrix(result.matrix, result.description)
        self.visualization_adapter.visualize_matrix(result.matrix, result.description)

    def _demo_exercise_2(self) -> None:
        """Demo: Basic Operations"""
        matrix_a = self.user_matrices['demo_3x3']
        matrix_b = np.array([[1, 2, 1], [2, 1, 3], [1, 3, 2]], dtype=float)
        result = self.basic_operations.add_matrices(matrix_a, matrix_b)
        self.output_adapter.print_matrix_operation_result(
            result.operation, result.operand_a, result.operand_b,
            result.result_matrix, result.execution_time
        )

    def _demo_exercise_3(self) -> None:
        """Demo: Transposition"""
        matrix = self.user_matrices['demo_3x3']
        result = self.transposition.transpose_matrix(matrix)
        self.output_adapter.print_matrix(result.transformed_matrix, "Transposed Matrix")

    def _demo_exercise_4(self) -> None:
        """Demo: Determinant"""
        matrix = self.user_matrices['demo_2x2']
        result = self.determinant_calc.calculate_determinant(matrix)
        print(f"\\n🎯 Determinant: {result.determinant:.6f}")

    def _demo_exercise_5(self) -> None:
        """Demo: Matrix Inversion"""
        matrix = self.user_matrices['demo_2x2']
        result = self.matrix_inversion.invert_matrix(matrix)
        if result.is_invertible:
            self.output_adapter.print_success("Matrix successfully inverted!")

    def _demo_exercise_6(self) -> None:
        """Demo: Eigenvalues"""
        matrix = self.user_matrices['demo_2x2']
        result = self.eigen_analysis.calculate_eigenvalues_eigenvectors(matrix)
        self.output_adapter.print_eigenvalue_results(result.eigenvalues, result.eigenvectors)

    def _demo_exercise_7(self) -> None:
        """Demo: Linear Systems"""
        matrix = self.user_matrices['demo_2x2']
        vector = np.array([5, 7])
        result = self.linear_systems.solve_linear_system(matrix, vector)
        if result.is_solvable:
            self.output_adapter.print_success("Linear system solved!")

    def _demo_exercise_8(self) -> None:
        """Demo: Transformations"""
        points = np.array([[1, 0], [0, 1], [1, 1], [0, 0]])
        matrix = self.transformations.create_rotation_matrix_2d(45)
        result = self.transformations.apply_transformation(points, matrix, "rotation", {"angle": 45})
        print(f"\\n🌀 Applied 45° rotation to {len(points)} points")

    def _demo_exercise_9(self) -> None:
        """Demo: Decompositions"""
        matrix = self.user_matrices['demo_3x3']
        result = self.decompositions.qr_decomposition(matrix)
        self.output_adapter.print_decomposition_result(
            result.decomposition_type, result.factors, result.reconstruction_error
        )

    def _demo_exercise_10(self) -> None:
        """Demo: Advanced Applications"""
        # Demo PCA
        data = np.random.randn(20, 3)
        result = self.advanced_apps.basic_pca(data, 2)
        self.output_adapter.print_advanced_application_result(
            result.application_type, result.parameters, result.metrics
        )