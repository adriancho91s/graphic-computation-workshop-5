# 🔢 Workshop 5: Matrix Operations and Linear Transformations

📚 Comprehensive linear algebra workshop focusing on matrix fundamentals, operations, and geometric transformations for scientific computing and data analysis applications.

## 🏗️ Project Structure
```
workshop-5/
├── 🧠 domain/              # Business logic
│   ├── entities/           # Matrix data structures
│   └── use_cases/          # 10 matrix exercises
├── 🔧 infrastructure/      # External dependencies
│   └── adapters/           # I/O and visualization
├── 🎨 presentation/        # User interface
│   └── controllers/        # Interactive menu system
├── 🧪 tests/              # Unit tests
├── 📋 pyproject.toml      # Poetry configuration
└── 🚀 main.py            # Entry point
```

## ✨ Features

### 🏗️ Exercise 1: Matrix Creation and Properties
- 📊 Multiple matrix creation methods (manual, zeros, ones, identity, random)
- 🔧 Comprehensive matrix property analysis (shape, rank, determinant, etc.)
- 📈 Statistical analysis and structural properties
- 📊 Interactive matrix visualization with heatmaps and 3D views

### ➕ Exercise 2: Basic Matrix Operations
- 🧮 Matrix addition, subtraction, and multiplication
- ⚡ Scalar multiplication with performance timing
- 🔄 Automatic dimension compatibility checking
- 📊 Side-by-side operation visualization with statistical comparison

### 🔄 Exercise 3: Matrix Transposition
- 🔧 Matrix transpose operations with property preservation analysis
- 📐 Symmetry detection and trace preservation
- 🎨 Before/after transformation visualization
- 🔍 Advanced property analysis for mathematical insights

### 🎯 Exercise 4: Determinant Calculation
- 📈 Multiple calculation methods (NumPy and manual 2×2)
- 🔬 Singularity detection and condition analysis
- 📊 Visual determinant interpretation
- 🎯 Mathematical formula demonstration for 2×2 matrices

### 🔧 Exercise 5: Matrix Inversion
- 🏭 Complete matrix inversion with invertibility checking
- 📊 Condition number analysis and numerical stability
- ✅ Automatic verification through matrix multiplication
- ⚠️ Warning system for poorly conditioned matrices

### ⚡ Exercise 6: Eigenvalues and Eigenvectors
- 🎯 Complete eigendecomposition analysis
- 📈 Real and complex eigenvalue handling
- 🔍 Spectral radius and symmetry analysis
- 🎨 Interactive eigenvector visualization for 2D cases

### 📈 Exercise 7: Linear System Solutions
- 🧮 Multiple solution methods (direct, least squares)
- 📐 System type detection (overdetermined, underdetermined)
- 📊 Residual analysis and solution verification
- 🎯 Comprehensive system visualization and analysis

### 🌀 Exercise 8: Geometric Transformations
- 🔄 2D geometric transformations (rotation, scaling, translation)
- 📐 Interactive point transformation with arrow visualization
- 🎨 Basis vector transformation demonstration
- 📊 Transformation property analysis (area preservation, orthogonality)

### 🔬 Exercise 9: Matrix Decompositions
- 🧪 LU, QR, and SVD decomposition methods
- 📊 Reconstruction error analysis
- 🔧 Factor matrix visualization and interpretation
- 🎯 Advanced numerical linear algebra applications

### 🚀 Exercise 10: Advanced Applications
- 📈 Polynomial least squares fitting with R² analysis
- 🧠 Principal Component Analysis (PCA) with variance explanation
- 📐 Distance matrix analysis and statistical metrics
- 🎯 Real-world data science application examples

## 📦 Installation

### 📋 Prerequisites
- 🐍 Python 3.11+
- 📝 Poetry

### ⚙️ Setup
```bash
cd workshop-5
poetry install
```

## 🚀 Usage

### 🎮 Interactive Mode (Default)
```bash
poetry run python main.py
```

### 🎯 Demonstration Mode
```bash
poetry run python main.py --demo
```

## 🧪 Testing

### 🔍 Run Tests
```bash
poetry run pytest
```

### 🎨 Code Quality
```bash
# Code formatting
poetry run black .

# Linting
poetry run flake8

# Type checking
poetry run mypy .
```

## 🎓 Key Concepts Demonstrated

### 🔬 **Core Matrix Fundamentals**
- 🏗️ **Matrix Creation**: Multiple initialization methods and property analysis
- 📐 **Matrix Properties**: Shape, rank, determinant, trace, and condition numbers
- 🎯 **Element Operations**: Addition, multiplication, and scalar operations
- 🧮 **Advanced Analysis**: Eigendecomposition and matrix transformations

### 📊 **Linear Algebra Applications**
- 🔄 **Geometric Transformations**: Rotation, scaling, and translation matrices
- 📈 **System Solutions**: Linear equation solving with multiple methods
- 🏭 **Matrix Decompositions**: LU, QR, and SVD factorizations
- 🎲 **Numerical Stability**: Condition number analysis and error handling

### 🎨 **Advanced Computational Techniques**
- 🔧 **Matrix Inversion**: Complete inversion with stability analysis
- ⚡ **Eigenanalysis**: Eigenvalue and eigenvector computation
- 📊 **Data Analysis**: PCA and least squares applications
- 🌐 **Real-world Applications**: Scientific computing and data science

### 🏗️ **Software Engineering Excellence**
- 🏛️ **Clean Architecture**: Domain-driven design with proper layer separation
- 🎯 **Type Safety**: Comprehensive type hints throughout codebase
- 🧪 **Testability**: Unit-testable components with dependency injection
- 📚 **Documentation**: Comprehensive docstrings and mathematical explanations

## 📚 Dependencies

- 🔢 **numpy**: Core numerical computing library for matrix operations
- 🧪 **scipy**: Advanced scientific computing and linear algebra functions
- 📊 **matplotlib**: Advanced visualization and plotting capabilities
- 🎨 **seaborn**: Statistical data visualization enhancements
- 🧪 **pytest**: Professional testing framework
- 🎨 **black**: Code formatting for consistency
- 🔍 **flake8**: Code linting and style checking
- 🏷️ **mypy**: Static type checking for reliability

## 🎯 Learning Objectives

### 🌟 **Primary Skills**
- ✅ Master matrix creation, manipulation, and property analysis
- ✅ Perform advanced matrix operations (multiplication, inversion, decomposition)
- ✅ Apply eigenvalue analysis and geometric transformations
- ✅ Solve linear systems using multiple mathematical approaches

### 🚀 **Advanced Applications**
- 🔬 **Scientific Computing**: Apply linear algebra in research and analysis contexts
- 📊 **Data Science**: Implement PCA, least squares, and statistical analysis
- 🎯 **Numerical Methods**: Understand matrix decompositions and stability
- 🌐 **Engineering Applications**: Bridge theory with practical implementation

## 💡 Educational Features

### 🎪 **Interactive Learning**
- 🎮 **Menu-driven Interface**: User-friendly navigation system
- 🎨 **Optional Visualizations**: Choose when to see visual representations
- 🔄 **Custom Parameters**: Experiment with different matrix sizes and values
- 📊 **Immediate Feedback**: See results instantly with mathematical explanations

### 🌈 **Visual Learning Support**
- 📈 **Multiple Visualization Types**: Heatmaps, 3D surfaces, scatter plots, vector fields
- 🎭 **Color-coded Results**: Easy differentiation between matrices and operations
- 📊 **Mathematical Overlays**: Visual representation of eigenvalues, transformations
- 🔍 **Interactive Exploration**: Matplotlib's built-in zoom and pan features

## 🔧 **Matrix Operation Categories**

### 🏗️ **Creation and Analysis**
- 📊 **Multiple Creation Methods**: Manual input, factory functions, random generation
- 🏭 **Property Analysis**: Rank, determinant, condition number, symmetry detection
- 🎲 **Statistical Analysis**: Mean, variance, norm calculations
- 📐 **Structural Properties**: Square, symmetric, positive definite detection

### 🧮 **Linear Algebra Operations**
- ➕ **Basic Operations**: Addition, subtraction, multiplication, transposition
- 📈 **Advanced Operations**: Inversion, eigendecomposition, determinant calculation
- 📊 **Decompositions**: LU, QR, SVD factorizations with reconstruction analysis
- 🔄 **Transformations**: Geometric transformations and coordinate mappings

### 🔍 **System Solutions and Applications**
- 🎯 **Linear Systems**: Direct solutions, least squares, overdetermined systems
- ✂️ **Advanced Applications**: PCA, polynomial fitting, distance analysis
- 🔧 **Numerical Methods**: Stability analysis and error quantification
- 🔄 **Data Science**: Real-world applications in machine learning contexts

## 🤝 Contributing

Want to extend this workshop? Here are enhancement opportunities:

### 🚀 **Potential Extensions**
- 🧠 **Advanced Decompositions**: Cholesky, Schur, Jordan normal form
- 📊 **Optimization Methods**: Gradient descent, Newton's method applications
- 🎯 **Machine Learning**: Support vector machines, neural network foundations
- 🌐 **Computer Graphics**: 3D transformations, projection matrices
- 🎨 **Interactive Widgets**: Real-time parameter adjustment interfaces

### 📝 **Contribution Guidelines**
1. Follow clean architecture patterns established in the codebase
2. Maintain comprehensive type hints for all functions
3. Add appropriate error handling and numerical stability checks
4. Include docstrings following NumPy documentation style
5. Create corresponding matplotlib visualizations for new operations
6. Add unit tests with mathematical verification
7. Ensure educational value with clear explanations

## 📖 **Linear Algebra Best Practices Demonstrated**
- 🎯 **Numerical Stability**: Condition number monitoring and singular matrix detection
- 📊 **Memory Efficiency**: Appropriate data types and in-place operations where possible
- 🔧 **Error Handling**: Comprehensive validation and mathematical constraint checking
- 🧹 **Code Organization**: Separation of mathematical operations from visualization
- 💾 **Performance**: Leveraging NumPy and SciPy optimized implementations

## 📄 License

🎓 Educational use for learning linear algebra fundamentals and scientific computing with Python.