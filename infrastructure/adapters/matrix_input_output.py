"""
Infrastructure adapters for matrix input/output operations.
Handles console interaction and data validation for matrix exercises.
"""

from typing import List, Tuple, Any, Optional, Dict
import sys
import numpy as np


class MatrixInputAdapter:
    """Adapter for matrix input operations with comprehensive validation"""

    def get_int_input(self, prompt: str, min_value: Optional[int] = None, max_value: Optional[int] = None) -> int:
        """Get validated integer input from user"""
        while True:
            try:
                value = int(input(prompt))
                if min_value is not None and value < min_value:
                    print(f"❌ Value must be at least {min_value}.")
                    continue
                if max_value is not None and value > max_value:
                    print(f"❌ Value must be at most {max_value}.")
                    continue
                return value
            except ValueError:
                print("❌ Please enter a valid integer.")
            except KeyboardInterrupt:
                print("\n👋 Operation cancelled by user.")
                sys.exit(0)

    def get_float_input(self, prompt: str, min_value: Optional[float] = None, max_value: Optional[float] = None) -> float:
        """Get validated float input from user"""
        while True:
            try:
                value = float(input(prompt))
                if min_value is not None and value < min_value:
                    print(f"❌ Value must be at least {min_value}.")
                    continue
                if max_value is not None and value > max_value:
                    print(f"❌ Value must be at most {max_value}.")
                    continue
                return value
            except ValueError:
                print("❌ Please enter a valid number.")
            except KeyboardInterrupt:
                print("\n👋 Operation cancelled by user.")
                sys.exit(0)

    def get_matrix_dimensions(self, prompt: str, max_size: int = 10) -> Tuple[int, int]:
        """Get matrix dimensions from user"""
        print(prompt)
        rows = self.get_int_input("📝 Enter number of rows: ", min_value=1, max_value=max_size)
        cols = self.get_int_input("📝 Enter number of columns: ", min_value=1, max_value=max_size)
        return rows, cols

    def get_square_matrix_size(self, prompt: str, max_size: int = 10) -> int:
        """Get square matrix size from user"""
        return self.get_int_input(prompt, min_value=1, max_value=max_size)

    def get_matrix_manual_input(self, rows: int, cols: int) -> List[List[float]]:
        """Get matrix values manually from user"""
        print(f"\n📝 Enter matrix values ({rows}×{cols}):")
        matrix_values = []

        for i in range(rows):
            while True:
                try:
                    row_input = input(f"Row {i+1} (space-separated values): ").strip()
                    row_values = [float(x) for x in row_input.split()]

                    if len(row_values) != cols:
                        print(f"❌ Please enter exactly {cols} values.")
                        continue

                    matrix_values.append(row_values)
                    break
                except ValueError:
                    print("❌ Please enter valid numbers separated by spaces.")
                except KeyboardInterrupt:
                    print("\n👋 Operation cancelled by user.")
                    sys.exit(0)

        return matrix_values

    def get_vector_input(self, size: int, prompt: str = "vector") -> List[float]:
        """Get vector values from user"""
        print(f"\n📝 Enter {prompt} values ({size} elements):")

        while True:
            try:
                vector_input = input("Values (space-separated): ").strip()
                values = [float(x) for x in vector_input.split()]

                if len(values) != size:
                    print(f"❌ Please enter exactly {size} values.")
                    continue

                return values
            except ValueError:
                print("❌ Please enter valid numbers separated by spaces.")
            except KeyboardInterrupt:
                print("\n👋 Operation cancelled by user.")
                sys.exit(0)

    def get_transformation_parameters(self, transformation_type: str) -> Dict[str, float]:
        """Get transformation parameters based on type"""
        parameters = {}

        if transformation_type == "rotation":
            parameters["angle"] = self.get_float_input("📝 Enter rotation angle (degrees): ")
        elif transformation_type == "scaling":
            parameters["scale_x"] = self.get_float_input("📝 Enter X-axis scale factor: ")
            parameters["scale_y"] = self.get_float_input("📝 Enter Y-axis scale factor: ")
        elif transformation_type == "translation":
            parameters["dx"] = self.get_float_input("📝 Enter X translation: ")
            parameters["dy"] = self.get_float_input("📝 Enter Y translation: ")

        return parameters

    def get_points_input(self, num_points: int) -> List[Tuple[float, float]]:
        """Get 2D points from user"""
        print(f"\n📝 Enter {num_points} 2D points:")
        points = []

        for i in range(num_points):
            while True:
                try:
                    point_input = input(f"Point {i+1} (x y): ").strip()
                    x, y = map(float, point_input.split())
                    points.append((x, y))
                    break
                except ValueError:
                    print("❌ Please enter two numbers separated by space (x y).")
                except KeyboardInterrupt:
                    print("\n👋 Operation cancelled by user.")
                    sys.exit(0)

        return points

    def get_polynomial_degree(self, max_degree: int = 5) -> int:
        """Get polynomial degree for least squares fitting"""
        return self.get_int_input(f"📝 Enter polynomial degree (1-{max_degree}): ", min_value=1, max_value=max_degree)

    def get_pca_components(self, max_components: int) -> int:
        """Get number of PCA components"""
        return self.get_int_input(f"📝 Enter number of components (1-{max_components}): ", min_value=1, max_value=max_components)

    def get_data_generation_parameters(self) -> Dict[str, Any]:
        """Get parameters for random data generation"""
        print("\n📝 Random data generation parameters:")

        num_points = self.get_int_input("Number of data points: ", min_value=10, max_value=1000)
        num_features = self.get_int_input("Number of features: ", min_value=2, max_value=10)
        noise_level = self.get_float_input("Noise level (0-1): ", min_value=0, max_value=1)

        return {
            "num_points": num_points,
            "num_features": num_features,
            "noise_level": noise_level
        }

    def get_yes_no_input(self, prompt: str) -> bool:
        """Get yes/no input from user"""
        while True:
            try:
                response = input(f"{prompt} (y/n): ").strip().lower()
                if response in ['y', 'yes', 'si', 's']:
                    return True
                elif response in ['n', 'no']:
                    return False
                else:
                    print("❌ Please enter 'y' for yes or 'n' for no.")
            except KeyboardInterrupt:
                print("\n👋 Operation cancelled by user.")
                sys.exit(0)

    def choose_from_options(self, prompt: str, options: List[str]) -> int:
        """Let user choose from a list of options"""
        print(f"\n{prompt}")
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")

        return self.get_int_input("📝 Enter your choice: ", min_value=1, max_value=len(options)) - 1


class MatrixOutputAdapter:
    """Adapter for matrix output operations with formatting"""

    def print_header(self, title: str, char: str = "=", width: int = 70) -> None:
        """Print a formatted header"""
        print("\n" + char * width)
        print(f" {title} ".center(width))
        print(char * width)

    def print_success(self, message: str) -> None:
        """Print success message with emoji"""
        print(f"✅ {message}")

    def print_error(self, message: str) -> None:
        """Print error message with emoji"""
        print(f"❌ {message}")

    def print_info(self, message: str) -> None:
        """Print info message with emoji"""
        print(f"ℹ️  {message}")

    def print_warning(self, message: str) -> None:
        """Print warning message with emoji"""
        print(f"⚠️  {message}")

    def print_matrix(self, matrix: np.ndarray, title: str = "Matrix", show_properties: bool = True) -> None:
        """Print a formatted matrix"""
        print(f"\n🔢 {title}:")

        if show_properties:
            print(f"   Shape: {matrix.shape}")
            print(f"   Size: {matrix.size}")
            print(f"   Data type: {matrix.dtype}")

            if matrix.shape[0] == matrix.shape[1]:
                try:
                    det = np.linalg.det(matrix)
                    print(f"   Determinant: {det:.6f}")
                    print(f"   Trace: {np.trace(matrix):.6f}")
                except:
                    pass

        # Display matrix values with appropriate formatting
        if matrix.size <= 64:  # Only show full matrix if reasonably small
            print("   Values:")
            if matrix.ndim == 1:
                print(f"      {self._format_array(matrix)}")
            else:
                for i, row in enumerate(matrix):
                    print(f"      Row {i+1}: {self._format_array(row)}")
        else:
            print(f"   Values: [Matrix with {matrix.size} elements - too large to display fully]")
            print(f"   Sample (top-left 3×3):")
            sample = matrix[:3, :3] if matrix.ndim == 2 else matrix[:9]
            for i, row in enumerate(sample):
                if matrix.ndim == 2:
                    print(f"      Row {i+1}: {self._format_array(row)}")
                else:
                    print(f"      {self._format_array(row)}")

    def print_matrix_operation_result(self, operation: str, matrix_a: np.ndarray,
                                    matrix_b: np.ndarray, result: np.ndarray, execution_time: float) -> None:
        """Print matrix operation results"""
        print(f"\\n🧮 Matrix Operation: {operation.upper()}")
        print(f"   Operation: A {self._get_operation_symbol(operation)} B = Result")
        print(f"   Execution time: {execution_time:.6f} seconds")
        print(f"   Matrix A shape: {matrix_a.shape}")
        print(f"   Matrix B shape: {matrix_b.shape}")
        print(f"   Result shape: {result.shape}")

        if result.size <= 16:
            print(f"\\n   Result:")
            self._print_matrix_compact(result)

    def print_eigenvalue_results(self, eigenvalues: np.ndarray, eigenvectors: np.ndarray) -> None:
        """Print eigenvalue decomposition results"""
        print(f"\\n🎯 Eigenvalue Decomposition Results:")
        print(f"   Number of eigenvalues: {len(eigenvalues)}")

        for i, (val, vec) in enumerate(zip(eigenvalues, eigenvectors.T)):
            if np.isreal(val):
                print(f"   λ{i+1} = {val.real:.6f}")
            else:
                print(f"   λ{i+1} = {val.real:.6f} + {val.imag:.6f}i")

        print(f"   Spectral radius: {np.max(np.abs(eigenvalues)):.6f}")

    def print_linear_system_result(self, coefficient_matrix: np.ndarray, constant_vector: np.ndarray,
                                 solution: Optional[np.ndarray], solution_type: str, residual_norm: Optional[float]) -> None:
        """Print linear system solution results"""
        print(f"\\n📐 Linear System Solution:")
        print(f"   System size: {coefficient_matrix.shape[0]}×{coefficient_matrix.shape[1]}")
        print(f"   Solution type: {solution_type}")

        if solution is not None:
            print(f"   Solution found: ✅")
            if solution.size <= 10:
                print(f"   Solution vector: {self._format_array(solution)}")
            else:
                print(f"   Solution vector (first 5 elements): {self._format_array(solution[:5])}")

            if residual_norm is not None:
                print(f"   Residual norm: {residual_norm:.2e}")
        else:
            print(f"   Solution found: ❌")

    def print_transformation_result(self, transformation_type: str, parameters: Dict[str, float],
                                  num_points: int) -> None:
        """Print geometric transformation results"""
        print(f"\\n🔄 Geometric Transformation: {transformation_type.title()}")
        print(f"   Points transformed: {num_points}")
        print(f"   Parameters:")
        for param, value in parameters.items():
            print(f"     {param}: {value}")

    def print_decomposition_result(self, decomposition_type: str, factors: Dict[str, np.ndarray],
                                 reconstruction_error: float) -> None:
        """Print matrix decomposition results"""
        print(f"\\n🔧 Matrix Decomposition: {decomposition_type}")
        print(f"   Factors: {', '.join(factors.keys())}")

        for name, factor in factors.items():
            print(f"   Factor {name}: {factor.shape}")

        print(f"   Reconstruction error: {reconstruction_error:.2e}")

    def print_advanced_application_result(self, application_type: str, parameters: Dict[str, Any],
                                        metrics: Dict[str, float]) -> None:
        """Print advanced application results"""
        print(f"\\n🚀 Advanced Application: {application_type.replace('_', ' ').title()}")

        print(f"   Parameters:")
        for param, value in parameters.items():
            if isinstance(value, np.ndarray):
                print(f"     {param}: array shape {value.shape}")
            else:
                print(f"     {param}: {value}")

        print(f"   Metrics:")
        for metric, value in metrics.items():
            if isinstance(value, float):
                print(f"     {metric}: {value:.6f}")
            else:
                print(f"     {metric}: {value}")

    def print_matrix_properties(self, matrix: np.ndarray, detailed: bool = True) -> None:
        """Print comprehensive matrix properties"""
        print(f"\\n📊 Matrix Properties Analysis:")
        print(f"   Shape: {matrix.shape}")
        print(f"   Size: {matrix.size}")
        print(f"   Data type: {matrix.dtype}")
        print(f"   Memory usage: {matrix.nbytes} bytes")

        if detailed:
            print(f"\\n   Statistical Properties:")
            print(f"     Mean: {np.mean(matrix):.6f}")
            print(f"     Standard deviation: {np.std(matrix):.6f}")
            print(f"     Minimum: {np.min(matrix):.6f}")
            print(f"     Maximum: {np.max(matrix):.6f}")
            print(f"     Range: {np.max(matrix) - np.min(matrix):.6f}")

            print(f"\\n   Structural Properties:")
            print(f"     Rank: {np.linalg.matrix_rank(matrix)}")
            print(f"     Is square: {matrix.shape[0] == matrix.shape[1]}")

            if matrix.shape[0] == matrix.shape[1]:
                print(f"     Is symmetric: {np.allclose(matrix, matrix.T)}")
                try:
                    det = np.linalg.det(matrix)
                    print(f"     Determinant: {det:.6f}")
                    print(f"     Is singular: {abs(det) < 1e-10}")
                    print(f"     Trace: {np.trace(matrix):.6f}")
                    print(f"     Condition number: {np.linalg.cond(matrix):.2e}")
                except:
                    print(f"     Advanced properties: Could not compute")

    def _format_array(self, arr: np.ndarray) -> str:
        """Format array for display"""
        if arr.size <= 10:
            return np.array2string(arr, precision=3, suppress_small=True, separator=', ')
        else:
            return f"[{arr[0]:.3f}, {arr[1]:.3f}, ..., {arr[-1]:.3f}]"

    def _print_matrix_compact(self, matrix: np.ndarray) -> None:
        """Print matrix in compact format"""
        for row in matrix:
            print(f"      {self._format_array(row)}")

    def _get_operation_symbol(self, operation: str) -> str:
        """Get symbol for operation"""
        symbols = {
            "addition": "+",
            "subtraction": "-",
            "multiplication": "×",
            "scalar_multiplication": "·"
        }
        return symbols.get(operation, "?")

    def wait_for_enter(self, message: str = "Press Enter to continue...") -> None:
        """Wait for user to press Enter"""
        try:
            input(f"\n⏸️  {message}")
        except KeyboardInterrupt:
            print("\\n👋 Operation cancelled by user.")
            sys.exit(0)

    def clear_screen(self) -> None:
        """Clear console screen (basic implementation)"""
        print("\n" * 50)  # Simple clear by printing newlines