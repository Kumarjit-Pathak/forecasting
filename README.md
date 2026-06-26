# Demand Forecasting Tutorial Series

A comprehensive, hands-on tutorial series covering demand forecasting from fundamentals to state-of-the-art techniques.

## 📚 Overview

This tutorial consists of **60 Jupyter notebooks** that progressively teach:
- Time series analysis and exploratory data analysis
- Classical statistical models (ARIMA, SARIMA, Prophet)
- Machine learning approaches
- Tree-based and ensemble methods
- Deep learning (RNN, LSTM, Transformers)
- Advanced techniques (Graph Neural Networks, Neural Additive Models)
- Model interpretation (SHAP, LIME)
- Hierarchical forecasting and reconciliation
- Uncertainty quantification
- Production deployment and MLOps

## 🎯 Target Audience

- Students learning time series forecasting
- Data scientists transitioning to demand forecasting
- ML engineers building forecasting systems
- Practitioners seeking comprehensive reference material

## 📊 Dataset

- **Sales Data**: 76K+ records (extendable to 10 years with MCMC)
- **Features**: 16 variables including sales, price, promotions, weather, inventory
- **Scope**: 5 stores × 20 products across 4 regions
- **Time Period**: 2022-2024 (original), extendable to 10 years

## 🚀 Quick Start

### Prerequisites

- **Python**: 3.9, 3.10, or 3.11
- **RAM**: 16 GB recommended (8 GB minimum)
- **Storage**: ~15 GB for all dependencies
- **GPU**: Optional (for deep learning acceleration)

### Option 1: Pip Installation (Recommended for Most Users)

```bash
# Create virtual environment
python -m venv forecasting_env

# Activate environment
# On Windows:
forecasting_env\Scripts\activate
# On Linux/Mac:
source forecasting_env/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Option 2: Minimal Installation (Start Small)

Install only core packages first, add others as needed:

```bash
pip install -r requirements-minimal.txt
```

This installs essentials for notebooks 01-20. Add deep learning packages later:

```bash
pip install tensorflow>=2.15.0 torch>=2.1.0 pytorch-lightning>=2.1.0
```

### Option 3: Conda Installation (Better for Compatibility)

```bash
# Create environment from file
conda env create -f environment.yml

# Activate environment
conda activate forecasting_tutorial
```

## 📁 Project Structure

```
forecasting/
├── README.md                          # This file
├── PROJECT_STATUS.md                  # Progress tracker
├── forecasting_tutorial_plan.md       # Detailed plan
├── requirements.txt                   # Full dependencies
├── requirements-minimal.txt           # Minimal dependencies
├── environment.yml                    # Conda environment
├── data/
│   ├── sales_data.csv                # Original dataset
│   └── sales_data_extended.csv       # Extended (generated)
├── notebooks/
│   ├── data_extention.ipynb          # MCMC data extension
│   └── ...                            # 59 more notebooks (coming)
└── outputs/                           # Results and plots
```

## 📖 Tutorial Roadmap

### ✅ Completed
- **data_extention.ipynb**: MCMC data extension with Bayesian methods

### 🟡 In Progress
- Setting up project infrastructure

### ⬜ Coming Soon
- Time Series EDA (Notebooks 01-04)
- Classical Models (Notebooks 05-09)
- Machine Learning (Notebooks 10-13)
- And 47 more notebooks...

See [PROJECT_STATUS.md](PROJECT_STATUS.md) for detailed progress.

## 🛠️ Installation Troubleshooting

### Common Issues

#### 1. PyTorch Installation Fails
```bash
# Try CPU-only version first
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

#### 2. TensorFlow Compatibility Issues
```bash
# Install specific compatible version
pip install tensorflow==2.15.0
```

#### 3. PyMC Installation Problems
```bash
# Install with conda (better dependency resolution)
conda install -c conda-forge pymc
```

#### 4. Memory Issues During Installation
```bash
# Install packages one at a time or use no-cache
pip install --no-cache-dir -r requirements.txt
```

### GPU Setup (NVIDIA)

For GPU acceleration:

1. Install [CUDA Toolkit](https://developer.nvidia.com/cuda-downloads) (11.8 or 12.1)
2. Install cuDNN
3. Install GPU versions:

```bash
# PyTorch with CUDA 11.8
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# TensorFlow with GPU
pip install tensorflow[and-cuda]
```

### Apple Silicon (M1/M2) Setup

```bash
# Use conda for better compatibility
conda create -n forecasting python=3.10
conda activate forecasting

# Install TensorFlow with Metal support
pip install tensorflow-macos tensorflow-metal

# Install PyTorch with MPS support
pip install torch torchvision torchaudio
```

## 📝 Usage

### Running Notebooks

```bash
# Activate environment
conda activate forecasting_tutorial  # or source forecasting_env/bin/activate

# Start Jupyter
jupyter notebook
```

### Running Specific Notebook

```bash
jupyter notebook data_extention.ipynb
```

## 📚 Learning Path

### Beginner Track
Start with: **data_extention.ipynb** → Notebooks 01-09 → 14-15 → 21-23

### Intermediate Track
Focus on: Notebooks 15-20 → 23-25 → 27-28 → 38-40 → 42-44

### Advanced Track
Deep dive: Notebooks 27-31 → 35-37 → 43-45 → 46-49 → 52-60

See [forecasting_tutorial_plan.md](forecasting_tutorial_plan.md) for complete roadmap.

## 📄 License

MIT License - Free to use for educational and commercial purposes.

## 📧 Support

- Check PROJECT_STATUS.md for current progress
- Open issues for bugs or questions

---

**Status**: 🟡 In Progress - Milestone 0
**Last Updated**: 2025-11-13
**Next**: Complete environment setup and begin EDA notebooks
