"""
Domain entities for matrix operations and linear transformations.
Contains data structures for representing matrix operation results.
"""

from dataclasses import dataclass
from typing import List, Tuple, Optional, Union
import numpy as np


@dataclass
class MatrixCreationResult:
    """Result of matrix creation operation"""
    matrix: np.ndarray
    description: str
    shape: Tuple[int, ...]
    size: int
    dtype: str
    creation_method: str


@dataclass
class MatrixOperationResult:
    """Result of basic matrix operations (addition, subtraction, multiplication)"""
    result_matrix: np.ndarray
    operand_a: np.ndarray
    operand_b: np.ndarray
    operation: str
    description: str
    execution_time: float


@dataclass
class MatrixTransformationResult:
    """Result of matrix transformation operations"""
    original_matrix: np.ndarray
    transformed_matrix: np.ndarray
    transformation_type: str
    description: str
    properties_preserved: List[str]


@dataclass
class DeterminantResult:
    """Result of determinant calculation"""
    matrix: np.ndarray
    determinant: float
    is_singular: bool
    description: str
    calculation_method: str


@dataclass
class MatrixInversionResult:
    """Result of matrix inversion operation"""
    original_matrix: np.ndarray
    inverse_matrix: Optional[np.ndarray]
    is_invertible: bool
    condition_number: float
    description: str
    verification_product: Optional[np.ndarray]


@dataclass
class EigenResult:
    """Result of eigenvalue and eigenvector calculation"""
    matrix: np.ndarray
    eigenvalues: np.ndarray
    eigenvectors: np.ndarray
    description: str
    is_symmetric: bool
    spectral_radius: float


@dataclass
class LinearSystemResult:
    """Result of linear system solution"""
    coefficient_matrix: np.ndarray
    constant_vector: np.ndarray
    solution: Optional[np.ndarray]
    is_solvable: bool
    solution_type: str  # "unique", "infinite", "no_solution"
    residual_norm: Optional[float]
    description: str


@dataclass
class GeometricTransformationResult:
    """Result of geometric transformation operations"""
    original_points: np.ndarray
    transformed_points: np.ndarray
    transformation_matrix: np.ndarray
    transformation_type: str
    parameters: dict
    description: str


@dataclass
class MatrixDecompositionResult:
    """Result of matrix decomposition operations"""
    original_matrix: np.ndarray
    decomposition_type: str
    factors: dict  # Dictionary containing decomposition factors (L, U, Q, R, etc.)
    description: str
    reconstruction_error: float


@dataclass
class AdvancedApplicationResult:
    """Result of advanced matrix applications"""
    input_data: np.ndarray
    result_data: np.ndarray
    application_type: str
    parameters: dict
    metrics: dict
    description: str


@dataclass
class MatrixProperties:
    """Comprehensive matrix properties analysis"""
    matrix: np.ndarray
    shape: Tuple[int, ...]
    rank: int
    determinant: Optional[float]
    trace: Optional[float]
    norm_frobenius: float
    norm_spectral: Optional[float]
    condition_number: Optional[float]
    is_square: bool
    is_symmetric: bool
    is_positive_definite: bool
    is_orthogonal: bool
    eigenvalue_summary: Optional[dict]


@dataclass
class VisualizationData:
    """Data structure for visualization requirements"""
    matrices: List[Tuple[np.ndarray, str]]
    plot_type: str
    title: str
    subtitle: Optional[str]
    additional_info: dict
    comparison_mode: bool