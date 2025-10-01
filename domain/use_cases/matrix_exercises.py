"""
Domain use cases for Workshop 5: Matrix Operations and Linear Transformations.
Implements all 10 matrix operation exercises with comprehensive functionality.
"""

import time
from typing import List, Tuple, Optional, Dict, Any
import numpy as np
from scipy import linalg
from scipy.spatial.distance import pdist, squareform

from domain.entities.matrix_data import (
    MatrixCreationResult,
    MatrixOperationResult,
    MatrixTransformationResult,
    DeterminantResult,
    MatrixInversionResult,
    EigenResult,
    LinearSystemResult,
    GeometricTransformationResult,
    MatrixDecompositionResult,
    AdvancedApplicationResult,
    MatrixProperties
)


class MatrixCreationUseCase:
    """Exercise 1: Matrix Creation and Properties"""

    def create_matrix_manual(self, rows: int, cols: int, values: List[List[float]]) -> MatrixCreationResult:
        """Create matrix from manual input"""
        matrix = np.array(values, dtype=float)
        return MatrixCreationResult(
            matrix=matrix,
            description=f"Manually created {rows}×{cols} matrix",
            shape=matrix.shape,
            size=matrix.size,
            dtype=str(matrix.dtype),
            creation_method="manual_input"
        )

    def create_matrix_zeros(self, rows: int, cols: int) -> MatrixCreationResult:
        """Create zero matrix"""
        matrix = np.zeros((rows, cols))
        return MatrixCreationResult(
            matrix=matrix,
            description=f"Zero matrix of size {rows}×{cols}",
            shape=matrix.shape,
            size=matrix.size,
            dtype=str(matrix.dtype),
            creation_method="zeros"
        )

    def create_matrix_ones(self, rows: int, cols: int) -> MatrixCreationResult:
        """Create ones matrix"""
        matrix = np.ones((rows, cols))
        return MatrixCreationResult(
            matrix=matrix,
            description=f"Ones matrix of size {rows}×{cols}",
            shape=matrix.shape,
            size=matrix.size,
            dtype=str(matrix.dtype),
            creation_method="ones"
        )

    def create_identity_matrix(self, size: int) -> MatrixCreationResult:
        """Create identity matrix"""
        matrix = np.eye(size)
        return MatrixCreationResult(
            matrix=matrix,
            description=f"Identity matrix of size {size}×{size}",
            shape=matrix.shape,
            size=matrix.size,
            dtype=str(matrix.dtype),
            creation_method="identity"
        )

    def create_random_matrix(self, rows: int, cols: int, min_val: float = 0, max_val: float = 10) -> MatrixCreationResult:
        """Create random matrix"""
        matrix = np.random.uniform(min_val, max_val, (rows, cols))
        return MatrixCreationResult(
            matrix=matrix,
            description=f"Random matrix of size {rows}×{cols} with values in [{min_val}, {max_val}]",
            shape=matrix.shape,
            size=matrix.size,
            dtype=str(matrix.dtype),
            creation_method="random"
        )


class MatrixBasicOperationsUseCase:
    """Exercise 2: Matrix Basic Operations"""

    def add_matrices(self, matrix_a: np.ndarray, matrix_b: np.ndarray) -> MatrixOperationResult:
        """Add two matrices"""
        start_time = time.time()
        result = matrix_a + matrix_b
        execution_time = time.time() - start_time

        return MatrixOperationResult(
            result_matrix=result,
            operand_a=matrix_a,
            operand_b=matrix_b,
            operation="addition",
            description=f"Matrix addition: A + B",
            execution_time=execution_time
        )

    def subtract_matrices(self, matrix_a: np.ndarray, matrix_b: np.ndarray) -> MatrixOperationResult:
        """Subtract two matrices"""
        start_time = time.time()
        result = matrix_a - matrix_b
        execution_time = time.time() - start_time

        return MatrixOperationResult(
            result_matrix=result,
            operand_a=matrix_a,
            operand_b=matrix_b,
            operation="subtraction",
            description=f"Matrix subtraction: A - B",
            execution_time=execution_time
        )

    def multiply_matrices(self, matrix_a: np.ndarray, matrix_b: np.ndarray) -> MatrixOperationResult:
        """Multiply two matrices"""
        start_time = time.time()
        result = np.dot(matrix_a, matrix_b)
        execution_time = time.time() - start_time

        return MatrixOperationResult(
            result_matrix=result,
            operand_a=matrix_a,
            operand_b=matrix_b,
            operation="multiplication",
            description=f"Matrix multiplication: A × B",
            execution_time=execution_time
        )

    def scalar_multiply(self, matrix: np.ndarray, scalar: float) -> MatrixOperationResult:
        """Multiply matrix by scalar"""
        start_time = time.time()
        result = scalar * matrix
        execution_time = time.time() - start_time

        return MatrixOperationResult(
            result_matrix=result,
            operand_a=matrix,
            operand_b=np.array([[scalar]]),
            operation="scalar_multiplication",
            description=f"Scalar multiplication: {scalar} × A",
            execution_time=execution_time
        )


class MatrixTranspositionUseCase:
    """Exercise 3: Matrix Transposition"""

    def transpose_matrix(self, matrix: np.ndarray) -> MatrixTransformationResult:
        """Transpose a matrix"""
        transposed = matrix.T

        # Check preserved properties
        properties_preserved = []
        if self._is_symmetric(matrix):
            properties_preserved.append("symmetry")
        if np.allclose(np.trace(matrix), np.trace(transposed)) and matrix.shape[0] == matrix.shape[1]:
            properties_preserved.append("trace")

        return MatrixTransformationResult(
            original_matrix=matrix,
            transformed_matrix=transposed,
            transformation_type="transpose",
            description=f"Matrix transpose: A^T",
            properties_preserved=properties_preserved
        )

    def _is_symmetric(self, matrix: np.ndarray) -> bool:
        """Check if matrix is symmetric"""
        if matrix.shape[0] != matrix.shape[1]:
            return False
        return np.allclose(matrix, matrix.T)


class DeterminantCalculationUseCase:
    """Exercise 4: Determinant Calculation"""

    def calculate_determinant(self, matrix: np.ndarray) -> DeterminantResult:
        """Calculate matrix determinant"""
        if matrix.shape[0] != matrix.shape[1]:
            raise ValueError("Determinant can only be calculated for square matrices")

        det = np.linalg.det(matrix)
        is_singular = abs(det) < 1e-10

        return DeterminantResult(
            matrix=matrix,
            determinant=det,
            is_singular=is_singular,
            description=f"Determinant calculation for {matrix.shape[0]}×{matrix.shape[1]} matrix",
            calculation_method="numpy_linalg"
        )

    def calculate_determinant_manual_2x2(self, matrix: np.ndarray) -> DeterminantResult:
        """Calculate determinant manually for 2x2 matrix"""
        if matrix.shape != (2, 2):
            raise ValueError("Manual calculation is only implemented for 2x2 matrices")

        det = matrix[0, 0] * matrix[1, 1] - matrix[0, 1] * matrix[1, 0]
        is_singular = abs(det) < 1e-10

        return DeterminantResult(
            matrix=matrix,
            determinant=det,
            is_singular=is_singular,
            description="Manual determinant calculation for 2×2 matrix: ad - bc",
            calculation_method="manual_2x2"
        )


class MatrixInversionUseCase:
    """Exercise 5: Matrix Inversion"""

    def invert_matrix(self, matrix: np.ndarray) -> MatrixInversionResult:
        """Invert a matrix"""
        if matrix.shape[0] != matrix.shape[1]:
            raise ValueError("Only square matrices can be inverted")

        try:
            inverse = np.linalg.inv(matrix)
            is_invertible = True
            condition_number = np.linalg.cond(matrix)

            # Verify inversion
            verification = np.dot(matrix, inverse)

        except np.linalg.LinAlgError:
            inverse = None
            is_invertible = False
            condition_number = np.inf
            verification = None

        return MatrixInversionResult(
            original_matrix=matrix,
            inverse_matrix=inverse,
            is_invertible=is_invertible,
            condition_number=condition_number,
            description=f"Matrix inversion for {matrix.shape[0]}×{matrix.shape[1]} matrix",
            verification_product=verification
        )


class EigenvaluesEigenvectorsUseCase:
    """Exercise 6: Eigenvalues and Eigenvectors"""

    def calculate_eigenvalues_eigenvectors(self, matrix: np.ndarray) -> EigenResult:
        """Calculate eigenvalues and eigenvectors"""
        if matrix.shape[0] != matrix.shape[1]:
            raise ValueError("Eigenvalues can only be calculated for square matrices")

        eigenvalues, eigenvectors = np.linalg.eig(matrix)
        is_symmetric = np.allclose(matrix, matrix.T)
        spectral_radius = np.max(np.abs(eigenvalues))

        return EigenResult(
            matrix=matrix,
            eigenvalues=eigenvalues,
            eigenvectors=eigenvectors,
            description=f"Eigendecomposition of {matrix.shape[0]}×{matrix.shape[1]} matrix",
            is_symmetric=is_symmetric,
            spectral_radius=spectral_radius
        )


class LinearSystemSolutionUseCase:
    """Exercise 7: Linear System Solutions"""

    def solve_linear_system(self, coefficient_matrix: np.ndarray, constant_vector: np.ndarray) -> LinearSystemResult:
        """Solve linear system Ax = b"""
        try:
            solution = np.linalg.solve(coefficient_matrix, constant_vector)
            is_solvable = True
            solution_type = "unique"
            residual_norm = np.linalg.norm(np.dot(coefficient_matrix, solution) - constant_vector)

        except np.linalg.LinAlgError:
            # Check if system is inconsistent or has infinite solutions
            augmented = np.column_stack([coefficient_matrix, constant_vector])
            rank_coeff = np.linalg.matrix_rank(coefficient_matrix)
            rank_augmented = np.linalg.matrix_rank(augmented)

            if rank_coeff < rank_augmented:
                solution = None
                is_solvable = False
                solution_type = "no_solution"
                residual_norm = None
            else:
                # Try least squares solution
                solution = np.linalg.lstsq(coefficient_matrix, constant_vector, rcond=None)[0]
                is_solvable = True
                solution_type = "least_squares"
                residual_norm = np.linalg.norm(np.dot(coefficient_matrix, solution) - constant_vector)

        return LinearSystemResult(
            coefficient_matrix=coefficient_matrix,
            constant_vector=constant_vector,
            solution=solution,
            is_solvable=is_solvable,
            solution_type=solution_type,
            residual_norm=residual_norm,
            description=f"Linear system solution for {coefficient_matrix.shape[0]}×{coefficient_matrix.shape[1]} system"
        )


class GeometricTransformationsUseCase:
    """Exercise 8: Geometric Transformations"""

    def create_rotation_matrix_2d(self, angle_degrees: float) -> np.ndarray:
        """Create 2D rotation matrix"""
        angle_rad = np.radians(angle_degrees)
        cos_a, sin_a = np.cos(angle_rad), np.sin(angle_rad)
        return np.array([[cos_a, -sin_a], [sin_a, cos_a]])

    def create_scaling_matrix_2d(self, scale_x: float, scale_y: float) -> np.ndarray:
        """Create 2D scaling matrix"""
        return np.array([[scale_x, 0], [0, scale_y]])

    def create_translation_matrix_2d(self, dx: float, dy: float) -> np.ndarray:
        """Create 2D translation matrix (homogeneous coordinates)"""
        return np.array([[1, 0, dx], [0, 1, dy], [0, 0, 1]])

    def apply_transformation(self, points: np.ndarray, transformation_matrix: np.ndarray,
                           transformation_type: str, parameters: dict) -> GeometricTransformationResult:
        """Apply geometric transformation to points"""
        if transformation_type == "translation":
            # Convert points to homogeneous coordinates
            homogeneous_points = np.column_stack([points, np.ones(points.shape[0])])
            transformed_homogeneous = np.dot(transformation_matrix, homogeneous_points.T).T
            transformed_points = transformed_homogeneous[:, :2]
        else:
            transformed_points = np.dot(transformation_matrix, points.T).T

        return GeometricTransformationResult(
            original_points=points,
            transformed_points=transformed_points,
            transformation_matrix=transformation_matrix,
            transformation_type=transformation_type,
            parameters=parameters,
            description=f"{transformation_type.title()} transformation applied to {points.shape[0]} points"
        )


class MatrixDecompositionsUseCase:
    """Exercise 9: Matrix Decompositions"""

    def lu_decomposition(self, matrix: np.ndarray) -> MatrixDecompositionResult:
        """Perform LU decomposition"""
        P, L, U = linalg.lu(matrix)

        # Calculate reconstruction error
        reconstructed = np.dot(P, np.dot(L, U))
        reconstruction_error = np.linalg.norm(matrix - reconstructed)

        return MatrixDecompositionResult(
            original_matrix=matrix,
            decomposition_type="LU",
            factors={"P": P, "L": L, "U": U},
            description=f"LU decomposition: PA = LU",
            reconstruction_error=reconstruction_error
        )

    def qr_decomposition(self, matrix: np.ndarray) -> MatrixDecompositionResult:
        """Perform QR decomposition"""
        Q, R = np.linalg.qr(matrix)

        # Calculate reconstruction error
        reconstructed = np.dot(Q, R)
        reconstruction_error = np.linalg.norm(matrix - reconstructed)

        return MatrixDecompositionResult(
            original_matrix=matrix,
            decomposition_type="QR",
            factors={"Q": Q, "R": R},
            description=f"QR decomposition: A = QR",
            reconstruction_error=reconstruction_error
        )

    def svd_decomposition(self, matrix: np.ndarray) -> MatrixDecompositionResult:
        """Perform Singular Value Decomposition"""
        U, s, Vt = np.linalg.svd(matrix)

        # Calculate reconstruction error
        reconstructed = np.dot(U, np.dot(np.diag(s), Vt))
        reconstruction_error = np.linalg.norm(matrix - reconstructed)

        return MatrixDecompositionResult(
            original_matrix=matrix,
            decomposition_type="SVD",
            factors={"U": U, "s": s, "Vt": Vt},
            description=f"Singular Value Decomposition: A = UΣV^T",
            reconstruction_error=reconstruction_error
        )


class AdvancedApplicationsUseCase:
    """Exercise 10: Advanced Applications"""

    def least_squares_fitting(self, x_data: np.ndarray, y_data: np.ndarray, degree: int = 1) -> AdvancedApplicationResult:
        """Polynomial least squares fitting"""
        # Create Vandermonde matrix
        A = np.vander(x_data, degree + 1, increasing=True)

        # Solve least squares problem
        coefficients = np.linalg.lstsq(A, y_data, rcond=None)[0]

        # Calculate fitted values and metrics
        y_fitted = np.dot(A, coefficients)
        r_squared = 1 - np.sum((y_data - y_fitted)**2) / np.sum((y_data - np.mean(y_data))**2)
        rmse = np.sqrt(np.mean((y_data - y_fitted)**2))

        return AdvancedApplicationResult(
            input_data=np.column_stack([x_data, y_data]),
            result_data=np.column_stack([x_data, y_fitted]),
            application_type="least_squares_fitting",
            parameters={"degree": degree, "coefficients": coefficients},
            metrics={"r_squared": r_squared, "rmse": rmse},
            description=f"Polynomial least squares fitting (degree {degree})"
        )

    def basic_pca(self, data: np.ndarray, n_components: int = 2) -> AdvancedApplicationResult:
        """Basic Principal Component Analysis"""
        # Center the data
        data_centered = data - np.mean(data, axis=0)

        # Compute covariance matrix
        cov_matrix = np.cov(data_centered, rowvar=False)

        # Compute eigenvalues and eigenvectors
        eigenvalues, eigenvectors = np.linalg.eig(cov_matrix)

        # Sort by eigenvalues (descending)
        idx = np.argsort(eigenvalues)[::-1]
        eigenvalues = eigenvalues[idx]
        eigenvectors = eigenvectors[:, idx]

        # Project data onto principal components
        principal_components = eigenvectors[:, :n_components]
        projected_data = np.dot(data_centered, principal_components)

        # Calculate explained variance ratio
        explained_variance_ratio = eigenvalues[:n_components] / np.sum(eigenvalues)

        return AdvancedApplicationResult(
            input_data=data,
            result_data=projected_data,
            application_type="principal_component_analysis",
            parameters={
                "n_components": n_components,
                "principal_components": principal_components,
                "eigenvalues": eigenvalues
            },
            metrics={
                "explained_variance_ratio": explained_variance_ratio,
                "total_explained_variance": np.sum(explained_variance_ratio)
            },
            description=f"Principal Component Analysis (keeping {n_components} components)"
        )

    def distance_matrix_analysis(self, points: np.ndarray) -> AdvancedApplicationResult:
        """Compute and analyze distance matrix"""
        # Compute pairwise distances
        distances = pdist(points)
        distance_matrix = squareform(distances)

        # Calculate statistics
        metrics = {
            "mean_distance": np.mean(distances),
            "std_distance": np.std(distances),
            "min_distance": np.min(distances),
            "max_distance": np.max(distances),
            "total_points": points.shape[0]
        }

        return AdvancedApplicationResult(
            input_data=points,
            result_data=distance_matrix,
            application_type="distance_matrix_analysis",
            parameters={"metric": "euclidean"},
            metrics=metrics,
            description=f"Euclidean distance matrix for {points.shape[0]} points in {points.shape[1]}D space"
        )