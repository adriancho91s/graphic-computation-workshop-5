"""
Infrastructure adapter for matrix visualization using matplotlib.
Handles comprehensive matrix visualization as required by CLAUDE.md guidelines.
"""

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D
from typing import List, Optional, Tuple, Dict, Any
import matplotlib
from matplotlib.patches import FancyBboxPatch
import seaborn as sns

# Configure matplotlib for interactive display with fallback
try:
    matplotlib.use('TkAgg')  # Interactive backend
except ImportError:
    # Fallback to Agg backend if TkAgg is not available
    matplotlib.use('Agg')
plt.ion()  # Interactive mode

# Set style
plt.style.use('default')
sns.set_palette("husl")


class MatrixVisualizationAdapter:
    """Adapter for visualizing matrices and linear transformations using matplotlib"""

    def __init__(self):
        self.figure_count = 0
        self.default_figsize = (15, 10)

    def visualize_matrix(self, matrix: np.ndarray, title: str = "Matrix Visualization") -> None:
        """Visualize a single matrix with multiple representations"""
        self.figure_count += 1

        fig, axes = plt.subplots(2, 2, figsize=self.default_figsize)
        fig.suptitle(title, fontsize=16, fontweight='bold')

        # Heatmap representation
        im1 = axes[0, 0].imshow(matrix, cmap='RdYlBu_r', aspect='auto')
        axes[0, 0].set_title("Heatmap View")
        plt.colorbar(im1, ax=axes[0, 0])

        # Numerical values overlay (if matrix is small enough)
        if matrix.shape[0] <= 8 and matrix.shape[1] <= 8:
            for i in range(matrix.shape[0]):
                for j in range(matrix.shape[1]):
                    axes[0, 0].text(j, i, f'{matrix[i, j]:.2f}',
                                   ha='center', va='center', fontsize=9)

        # 3D surface plot (if matrix is suitable)
        if matrix.shape[0] <= 20 and matrix.shape[1] <= 20:
            ax_3d = fig.add_subplot(2, 2, 2, projection='3d')
            X, Y = np.meshgrid(range(matrix.shape[1]), range(matrix.shape[0]))
            surf = ax_3d.plot_surface(X, Y, matrix, cmap='viridis', alpha=0.8)
            ax_3d.set_title("3D Surface View")
            ax_3d.set_xlabel("Column")
            ax_3d.set_ylabel("Row")
            ax_3d.set_zlabel("Value")
        else:
            axes[0, 1].imshow(matrix, cmap='viridis', aspect='auto')
            axes[0, 1].set_title("Alternative Colormap")

        # Matrix properties
        props_text = self._get_matrix_properties_text(matrix)
        axes[1, 0].text(0.1, 0.5, props_text, fontsize=10, verticalalignment='center',
                       bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue", alpha=0.7))
        axes[1, 0].set_title("Matrix Properties")
        axes[1, 0].axis('off')

        # Eigenvalues visualization (if square matrix)
        if matrix.shape[0] == matrix.shape[1] and matrix.shape[0] <= 50:
            try:
                eigenvals = np.linalg.eigvals(matrix)
                if np.all(np.isreal(eigenvals)):
                    axes[1, 1].bar(range(len(eigenvals)), np.real(eigenvals), alpha=0.7)
                    axes[1, 1].set_title("Eigenvalues")
                    axes[1, 1].set_xlabel("Index")
                    axes[1, 1].set_ylabel("Value")
                else:
                    # Plot complex eigenvalues in complex plane
                    axes[1, 1].scatter(np.real(eigenvals), np.imag(eigenvals), alpha=0.7, s=50)
                    axes[1, 1].set_title("Eigenvalues (Complex Plane)")
                    axes[1, 1].set_xlabel("Real Part")
                    axes[1, 1].set_ylabel("Imaginary Part")
                    axes[1, 1].grid(True, alpha=0.3)
            except:
                axes[1, 1].text(0.5, 0.5, "Eigenvalue computation\nnot available",
                               ha='center', va='center', fontsize=12)
                axes[1, 1].set_title("Eigenvalues")
        else:
            axes[1, 1].text(0.5, 0.5, f"Matrix size: {matrix.shape}\nEigenvalue plot not\navailable for this size",
                           ha='center', va='center', fontsize=12)
            axes[1, 1].set_title("Eigenvalues")

        axes[1, 1].axis('off') if matrix.shape[0] != matrix.shape[1] or matrix.shape[0] > 50 else None

        plt.tight_layout()
        plt.show()

    def visualize_matrix_operation(self, matrix_a: np.ndarray, matrix_b: np.ndarray,
                                 result: np.ndarray, operation: str) -> None:
        """Visualize matrix operation with before/after comparison"""
        self.figure_count += 1

        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle(f"Matrix Operation: {operation.upper()}", fontsize=16, fontweight='bold')

        # First matrix
        im1 = axes[0, 0].imshow(matrix_a, cmap='Blues', aspect='auto')
        axes[0, 0].set_title("Matrix A")
        plt.colorbar(im1, ax=axes[0, 0])

        # Second matrix (if not scalar)
        if matrix_b.size > 1:
            im2 = axes[0, 1].imshow(matrix_b, cmap='Reds', aspect='auto')
            axes[0, 1].set_title("Matrix B")
            plt.colorbar(im2, ax=axes[0, 1])
        else:
            axes[0, 1].text(0.5, 0.5, f"Scalar: {matrix_b.flat[0]:.2f}",
                           ha='center', va='center', fontsize=20,
                           bbox=dict(boxstyle="round,pad=0.3", facecolor="lightcoral"))
            axes[0, 1].set_title("Scalar Value")
            axes[0, 1].axis('off')

        # Result matrix
        im3 = axes[0, 2].imshow(result, cmap='Greens', aspect='auto')
        axes[0, 2].set_title("Result")
        plt.colorbar(im3, ax=axes[0, 2])

        # Matrix dimensions and operation info
        operation_info = f"""
        Operation: {operation}

        Matrix A: {matrix_a.shape}
        Matrix B: {matrix_b.shape}
        Result: {result.shape}

        A Properties:
        • Mean: {np.mean(matrix_a):.3f}
        • Std: {np.std(matrix_a):.3f}

        Result Properties:
        • Mean: {np.mean(result):.3f}
        • Std: {np.std(result):.3f}
        """

        axes[1, 0].text(0.1, 0.5, operation_info, fontsize=10, verticalalignment='center',
                       bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow"))
        axes[1, 0].set_title("Operation Details")
        axes[1, 0].axis('off')

        # Difference visualization (if same dimensions)
        if operation in ['addition', 'subtraction'] and matrix_a.shape == result.shape:
            diff = result - matrix_a
            im4 = axes[1, 1].imshow(diff, cmap='RdBu_r', aspect='auto')
            axes[1, 1].set_title("Difference (Result - A)")
            plt.colorbar(im4, ax=axes[1, 1])
        else:
            axes[1, 1].text(0.5, 0.5, "Difference visualization\nnot applicable",
                           ha='center', va='center', fontsize=12)
            axes[1, 1].set_title("Difference Analysis")
            axes[1, 1].axis('off')

        # Statistical comparison
        stats = self._create_operation_statistics_plot(axes[1, 2], matrix_a, matrix_b, result, operation)

        plt.tight_layout()
        plt.show()

    def visualize_geometric_transformation(self, original_points: np.ndarray,
                                         transformed_points: np.ndarray,
                                         transformation_matrix: np.ndarray,
                                         transformation_type: str) -> None:
        """Visualize geometric transformation effects"""
        self.figure_count += 1

        fig, axes = plt.subplots(2, 2, figsize=self.default_figsize)
        fig.suptitle(f"Geometric Transformation: {transformation_type.title()}",
                    fontsize=16, fontweight='bold')

        # Original and transformed points
        axes[0, 0].scatter(original_points[:, 0], original_points[:, 1],
                          c='blue', alpha=0.7, s=50, label='Original')
        axes[0, 0].scatter(transformed_points[:, 0], transformed_points[:, 1],
                          c='red', alpha=0.7, s=50, label='Transformed')

        # Draw arrows showing transformation
        for i in range(min(len(original_points), 20)):  # Limit arrows for clarity
            axes[0, 0].arrow(original_points[i, 0], original_points[i, 1],
                            transformed_points[i, 0] - original_points[i, 0],
                            transformed_points[i, 1] - original_points[i, 1],
                            alpha=0.5, width=0.01, color='gray')

        axes[0, 0].set_title("Point Transformation")
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        axes[0, 0].set_aspect('equal')

        # Transformation matrix visualization
        im = axes[0, 1].imshow(transformation_matrix, cmap='RdYlBu_r', aspect='auto')
        axes[0, 1].set_title("Transformation Matrix")
        plt.colorbar(im, ax=axes[0, 1])

        # Add matrix values as text
        for i in range(transformation_matrix.shape[0]):
            for j in range(transformation_matrix.shape[1]):
                axes[0, 1].text(j, i, f'{transformation_matrix[i, j]:.2f}',
                               ha='center', va='center', fontsize=10, fontweight='bold')

        # Unit vectors transformation (basis visualization)
        if transformation_matrix.shape == (2, 2):
            # Original unit vectors
            unit_vectors = np.array([[1, 0], [0, 1]])
            transformed_unit = np.dot(transformation_matrix, unit_vectors.T).T

            axes[1, 0].quiver([0, 0], [0, 0], [1, 0], [0, 1],
                             angles='xy', scale_units='xy', scale=1,
                             color=['blue', 'blue'], alpha=0.7, width=0.005, label='Original basis')
            axes[1, 0].quiver([0, 0], [0, 0],
                             [transformed_unit[0, 0], transformed_unit[1, 0]],
                             [transformed_unit[0, 1], transformed_unit[1, 1]],
                             angles='xy', scale_units='xy', scale=1,
                             color=['red', 'red'], alpha=0.7, width=0.005, label='Transformed basis')

            axes[1, 0].set_title("Basis Vector Transformation")
            axes[1, 0].legend()
            axes[1, 0].grid(True, alpha=0.3)
            axes[1, 0].set_aspect('equal')
            axes[1, 0].set_xlim(-2, 2)
            axes[1, 0].set_ylim(-2, 2)

        # Transformation properties
        props_text = self._get_transformation_properties_text(transformation_matrix, transformation_type)
        axes[1, 1].text(0.1, 0.5, props_text, fontsize=10, verticalalignment='center',
                       bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgreen", alpha=0.7))
        axes[1, 1].set_title("Transformation Properties")
        axes[1, 1].axis('off')

        plt.tight_layout()
        plt.show()

    def visualize_eigenvalues_eigenvectors(self, matrix: np.ndarray, eigenvalues: np.ndarray,
                                         eigenvectors: np.ndarray) -> None:
        """Visualize eigenvalues and eigenvectors"""
        self.figure_count += 1

        fig, axes = plt.subplots(2, 2, figsize=self.default_figsize)
        fig.suptitle("Eigenvalue Decomposition Analysis", fontsize=16, fontweight='bold')

        # Original matrix
        im1 = axes[0, 0].imshow(matrix, cmap='viridis', aspect='auto')
        axes[0, 0].set_title("Original Matrix")
        plt.colorbar(im1, ax=axes[0, 0])

        # Eigenvalues plot
        if np.all(np.isreal(eigenvalues)):
            axes[0, 1].bar(range(len(eigenvalues)), np.real(eigenvalues), alpha=0.7, color='steelblue')
            axes[0, 1].set_title("Eigenvalues")
            axes[0, 1].set_xlabel("Index")
            axes[0, 1].set_ylabel("Value")
        else:
            axes[0, 1].scatter(np.real(eigenvalues), np.imag(eigenvalues), alpha=0.7, s=50, c='red')
            axes[0, 1].set_title("Eigenvalues (Complex Plane)")
            axes[0, 1].set_xlabel("Real Part")
            axes[0, 1].set_ylabel("Imaginary Part")
            axes[0, 1].grid(True, alpha=0.3)

        # Eigenvectors visualization (for 2D case)
        if matrix.shape == (2, 2) and np.all(np.isreal(eigenvalues)) and np.all(np.isreal(eigenvectors)):
            colors = ['red', 'blue']
            for i in range(len(eigenvalues)):
                vec = eigenvectors[:, i]
                axes[1, 0].quiver(0, 0, vec[0], vec[1], angles='xy', scale_units='xy',
                                 scale=1, color=colors[i], alpha=0.8, width=0.005,
                                 label=f'λ={eigenvalues[i]:.2f}')
                # Draw negative direction too
                axes[1, 0].quiver(0, 0, -vec[0], -vec[1], angles='xy', scale_units='xy',
                                 scale=1, color=colors[i], alpha=0.5, width=0.003, linestyle='--')

            axes[1, 0].set_title("Eigenvectors")
            axes[1, 0].legend()
            axes[1, 0].grid(True, alpha=0.3)
            axes[1, 0].set_aspect('equal')
            axes[1, 0].set_xlim(-1.5, 1.5)
            axes[1, 0].set_ylim(-1.5, 1.5)
        else:
            # Heatmap of eigenvectors
            im2 = axes[1, 0].imshow(np.real(eigenvectors), cmap='RdBu_r', aspect='auto')
            axes[1, 0].set_title("Eigenvectors (Real Part)")
            plt.colorbar(im2, ax=axes[1, 0])

        # Eigenvalue statistics and properties
        eigen_info = f"""
        Matrix size: {matrix.shape}
        Number of eigenvalues: {len(eigenvalues)}

        Eigenvalue Statistics:
        • Max eigenvalue: {np.max(np.abs(eigenvalues)):.4f}
        • Min eigenvalue: {np.min(np.abs(eigenvalues)):.4f}
        • Spectral radius: {np.max(np.abs(eigenvalues)):.4f}
        • Condition number: {np.max(np.abs(eigenvalues))/np.min(np.abs(eigenvalues)):.4f}

        Matrix Properties:
        • Trace: {np.trace(matrix):.4f}
        • Determinant: {np.linalg.det(matrix):.4f}
        • Symmetric: {np.allclose(matrix, matrix.T)}
        """

        axes[1, 1].text(0.1, 0.5, eigen_info, fontsize=9, verticalalignment='center',
                       bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow"))
        axes[1, 1].set_title("Eigenvalue Analysis")
        axes[1, 1].axis('off')

        plt.tight_layout()
        plt.show()

    def visualize_matrix_decomposition(self, original: np.ndarray, factors: Dict[str, np.ndarray],
                                     decomposition_type: str) -> None:
        """Visualize matrix decomposition results"""
        self.figure_count += 1

        n_factors = len(factors)
        cols = min(4, n_factors + 1)
        rows = (n_factors + 1 + cols - 1) // cols

        fig, axes = plt.subplots(rows, cols, figsize=(4*cols, 4*rows))
        if rows == 1:
            axes = axes.reshape(1, -1)
        fig.suptitle(f"{decomposition_type} Decomposition", fontsize=16, fontweight='bold')

        # Original matrix
        im1 = axes[0, 0].imshow(original, cmap='viridis', aspect='auto')
        axes[0, 0].set_title("Original Matrix")
        plt.colorbar(im1, ax=axes[0, 0])

        # Factor matrices
        factor_names = list(factors.keys())
        for i, (name, factor) in enumerate(factors.items()):
            row, col = divmod(i + 1, cols)
            if row < rows and col < cols:
                if factor.ndim == 1:
                    # Plot 1D array as bar chart
                    axes[row, col].bar(range(len(factor)), factor, alpha=0.7)
                    axes[row, col].set_title(f"Factor {name}")
                else:
                    im = axes[row, col].imshow(factor, cmap='RdBu_r', aspect='auto')
                    axes[row, col].set_title(f"Factor {name}")
                    plt.colorbar(im, ax=axes[row, col])

        # Hide unused subplots
        for i in range(n_factors + 1, rows * cols):
            row, col = divmod(i, cols)
            if row < rows and col < cols:
                axes[row, col].axis('off')

        plt.tight_layout()
        plt.show()

    def visualize_linear_system(self, A: np.ndarray, b: np.ndarray, x: Optional[np.ndarray] = None) -> None:
        """Visualize linear system Ax = b"""
        self.figure_count += 1

        fig, axes = plt.subplots(2, 2, figsize=self.default_figsize)
        fig.suptitle("Linear System Analysis: Ax = b", fontsize=16, fontweight='bold')

        # Coefficient matrix A
        im1 = axes[0, 0].imshow(A, cmap='Blues', aspect='auto')
        axes[0, 0].set_title("Coefficient Matrix A")
        plt.colorbar(im1, ax=axes[0, 0])

        # Right-hand side vector b
        if b.ndim == 1:
            axes[0, 1].bar(range(len(b)), b, alpha=0.7, color='orange')
            axes[0, 1].set_title("Right-hand side vector b")
            axes[0, 1].set_xlabel("Index")
            axes[0, 1].set_ylabel("Value")
        else:
            im2 = axes[0, 1].imshow(b, cmap='Oranges', aspect='auto')
            axes[0, 1].set_title("Right-hand side matrix B")
            plt.colorbar(im2, ax=axes[0, 1])

        # Solution vector x (if available)
        if x is not None:
            if x.ndim == 1:
                axes[1, 0].bar(range(len(x)), x, alpha=0.7, color='green')
                axes[1, 0].set_title("Solution vector x")
                axes[1, 0].set_xlabel("Index")
                axes[1, 0].set_ylabel("Value")
            else:
                im3 = axes[1, 0].imshow(x, cmap='Greens', aspect='auto')
                axes[1, 0].set_title("Solution matrix X")
                plt.colorbar(im3, ax=axes[1, 0])
        else:
            axes[1, 0].text(0.5, 0.5, "No solution\navailable", ha='center', va='center', fontsize=14)
            axes[1, 0].set_title("Solution")
            axes[1, 0].axis('off')

        # System properties
        system_info = f"""
        System Properties:

        Matrix A: {A.shape}
        Vector b: {b.shape}

        Matrix Properties:
        • Rank: {np.linalg.matrix_rank(A)}
        • Condition number: {np.linalg.cond(A):.2e}
        • Determinant: {np.linalg.det(A) if A.shape[0] == A.shape[1] else 'N/A'}

        System Type:
        • {'Square' if A.shape[0] == A.shape[1] else 'Rectangular'}
        • {'Overdetermined' if A.shape[0] > A.shape[1] else 'Underdetermined' if A.shape[0] < A.shape[1] else 'Square'}
        """

        axes[1, 1].text(0.1, 0.5, system_info, fontsize=10, verticalalignment='center',
                       bbox=dict(boxstyle="round,pad=0.3", facecolor="lightcyan"))
        axes[1, 1].set_title("System Analysis")
        axes[1, 1].axis('off')

        plt.tight_layout()
        plt.show()

    def _get_matrix_properties_text(self, matrix: np.ndarray) -> str:
        """Generate matrix properties text"""
        props = f"""
        Matrix Properties:

        Shape: {matrix.shape}
        Size: {matrix.size}
        Dtype: {matrix.dtype}

        Statistical Properties:
        • Mean: {np.mean(matrix):.4f}
        • Std: {np.std(matrix):.4f}
        • Min: {np.min(matrix):.4f}
        • Max: {np.max(matrix):.4f}

        Structural Properties:
        • Square: {matrix.shape[0] == matrix.shape[1]}
        • Symmetric: {np.allclose(matrix, matrix.T) if matrix.shape[0] == matrix.shape[1] else False}
        • Rank: {np.linalg.matrix_rank(matrix)}
        """

        if matrix.shape[0] == matrix.shape[1]:
            try:
                det = np.linalg.det(matrix)
                props += f"• Determinant: {det:.4f}\n"
                props += f"• Trace: {np.trace(matrix):.4f}\n"
                props += f"• Condition: {np.linalg.cond(matrix):.2e}"
            except:
                props += "• Advanced properties: Computation failed"

        return props

    def _get_transformation_properties_text(self, matrix: np.ndarray, transform_type: str) -> str:
        """Generate transformation properties text"""
        props = f"""
        Transformation: {transform_type.title()}

        Matrix: {matrix.shape}

        Properties:
        • Determinant: {np.linalg.det(matrix):.4f}
        • Preserves area: {abs(abs(np.linalg.det(matrix)) - 1) < 0.001}
        • Orthogonal: {np.allclose(np.dot(matrix, matrix.T), np.eye(matrix.shape[0]))}
        """

        if transform_type == "rotation":
            props += f"\n• Pure rotation: {np.allclose(np.linalg.det(matrix), 1)}"
        elif transform_type == "scaling":
            props += f"\n• Scale factors: diagonal elements"
        elif transform_type == "translation":
            props += f"\n• Translation: preserves distances"

        return props

    def _create_operation_statistics_plot(self, ax: plt.Axes, matrix_a: np.ndarray,
                                        matrix_b: np.ndarray, result: np.ndarray, operation: str) -> None:
        """Create statistical comparison plot for matrix operations"""
        if operation == 'scalar_multiplication':
            # For scalar multiplication, compare original vs result
            stats = ['Mean', 'Std', 'Min', 'Max']
            a_stats = [np.mean(matrix_a), np.std(matrix_a), np.min(matrix_a), np.max(matrix_a)]
            r_stats = [np.mean(result), np.std(result), np.min(result), np.max(result)]

            x = np.arange(len(stats))
            width = 0.35

            ax.bar(x - width/2, a_stats, width, label='Original', alpha=0.7)
            ax.bar(x + width/2, r_stats, width, label='Result', alpha=0.7)
        else:
            # For other operations, compare all three matrices
            stats = ['Mean', 'Std', 'Min', 'Max']
            a_stats = [np.mean(matrix_a), np.std(matrix_a), np.min(matrix_a), np.max(matrix_a)]
            b_stats = [np.mean(matrix_b), np.std(matrix_b), np.min(matrix_b), np.max(matrix_b)]
            r_stats = [np.mean(result), np.std(result), np.min(result), np.max(result)]

            x = np.arange(len(stats))
            width = 0.25

            ax.bar(x - width, a_stats, width, label='Matrix A', alpha=0.7)
            ax.bar(x, b_stats, width, label='Matrix B', alpha=0.7)
            ax.bar(x + width, r_stats, width, label='Result', alpha=0.7)

        ax.set_xlabel('Statistics')
        ax.set_ylabel('Value')
        ax.set_title('Statistical Comparison')
        ax.set_xticks(x)
        ax.set_xticklabels(stats)
        ax.legend()
        ax.grid(True, alpha=0.3)

    def close_all_figures(self) -> None:
        """Close all open matplotlib figures"""
        plt.close('all')
        self.figure_count = 0