#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Installation Validation Script for Forecasting Tutorial
Tests all critical package imports and versions
"""

import sys
import os
import importlib
from typing import Dict, List, Tuple

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    try:
        # Try to set UTF-8 mode
        if hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(encoding='utf-8')
        # Enable ANSI color codes on Windows 10+
        os.system('color')
    except:
        pass

# Color codes for terminal output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'

def print_header(text: str):
    """Print formatted header"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{text.center(70)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.END}\n")

def print_success(text: str):
    """Print success message"""
    try:
        print(f"{Colors.GREEN}✓ {text}{Colors.END}")
    except UnicodeEncodeError:
        print(f"{Colors.GREEN}[OK] {text}{Colors.END}")

def print_error(text: str):
    """Print error message"""
    try:
        print(f"{Colors.RED}✗ {text}{Colors.END}")
    except UnicodeEncodeError:
        print(f"{Colors.RED}[ERROR] {text}{Colors.END}")

def print_warning(text: str):
    """Print warning message"""
    try:
        print(f"{Colors.YELLOW}⚠ {text}{Colors.END}")
    except UnicodeEncodeError:
        print(f"{Colors.YELLOW}[WARNING] {text}{Colors.END}")

def print_info(text: str):
    """Print info message"""
    try:
        print(f"{Colors.BLUE}ℹ {text}{Colors.END}")
    except UnicodeEncodeError:
        print(f"{Colors.BLUE}[INFO] {text}{Colors.END}")

def test_import(package_name: str, display_name: str = None) -> Tuple[bool, str]:
    """
    Test if a package can be imported and get its version

    Args:
        package_name: Name of the package to import
        display_name: Display name (if different from import name)

    Returns:
        Tuple of (success: bool, version: str)
    """
    if display_name is None:
        display_name = package_name

    try:
        module = importlib.import_module(package_name)
        version = getattr(module, '__version__', 'unknown')
        return True, version
    except ImportError as e:
        return False, str(e)

def test_category(category_name: str, packages: List[Tuple[str, str]]) -> Dict:
    """
    Test a category of packages

    Args:
        category_name: Name of the category
        packages: List of (import_name, display_name) tuples

    Returns:
        Dictionary with results
    """
    print(f"\n{Colors.BOLD}{category_name}:{Colors.END}")
    results = {'total': len(packages), 'passed': 0, 'failed': 0}

    for import_name, display_name in packages:
        success, version = test_import(import_name, display_name)
        if success:
            print_success(f"{display_name:30s} {version}")
            results['passed'] += 1
        else:
            print_error(f"{display_name:30s} FAILED")
            results['failed'] += 1

    return results

def main():
    """Main validation function"""
    print_header("FORECASTING TUTORIAL - INSTALLATION VALIDATION")

    print_info(f"Python Version: {sys.version}")
    print_info(f"Python Executable: {sys.executable}\n")

    # Track overall results
    all_results = []

    # =========================================================================
    # CORE DATA SCIENCE
    # =========================================================================
    core_packages = [
        ('numpy', 'NumPy'),
        ('pandas', 'Pandas'),
        ('scipy', 'SciPy'),
        ('sklearn', 'Scikit-learn'),
        ('statsmodels', 'Statsmodels'),
    ]
    all_results.append(test_category("Core Data Science", core_packages))

    # =========================================================================
    # VISUALIZATION
    # =========================================================================
    viz_packages = [
        ('matplotlib', 'Matplotlib'),
        ('seaborn', 'Seaborn'),
        ('plotly', 'Plotly'),
        ('bokeh', 'Bokeh'),
    ]
    all_results.append(test_category("Visualization", viz_packages))

    # =========================================================================
    # JUPYTER
    # =========================================================================
    jupyter_packages = [
        ('jupyter', 'Jupyter'),
        ('notebook', 'Notebook'),
        ('IPython', 'IPython'),
        ('ipywidgets', 'IPyWidgets'),
    ]
    all_results.append(test_category("Jupyter Environment", jupyter_packages))

    # =========================================================================
    # TIME SERIES - CLASSICAL
    # =========================================================================
    ts_classical = [
        ('pmdarima', 'PMDArima'),
        ('prophet', 'Prophet'),
        ('neuralprophet', 'NeuralProphet'),
    ]
    all_results.append(test_category("Time Series - Classical", ts_classical))

    # =========================================================================
    # GRADIENT BOOSTING
    # =========================================================================
    boosting_packages = [
        ('xgboost', 'XGBoost'),
        ('lightgbm', 'LightGBM'),
        ('catboost', 'CatBoost'),
        ('mlxtend', 'MLxtend'),
    ]
    all_results.append(test_category("Gradient Boosting & Ensembles", boosting_packages))

    # =========================================================================
    # DEEP LEARNING - CORE
    # =========================================================================
    dl_core = [
        ('torch', 'PyTorch'),
        ('torchvision', 'TorchVision'),
        ('tensorflow', 'TensorFlow'),
        ('keras', 'Keras'),
    ]
    all_results.append(test_category("Deep Learning - Core Frameworks", dl_core))

    # =========================================================================
    # DEEP LEARNING - SPECIALIZED
    # =========================================================================
    dl_specialized = [
        ('pytorch_forecasting', 'PyTorch Forecasting'),
        ('pytorch_lightning', 'PyTorch Lightning'),
        ('darts', 'Darts'),
        ('gluonts', 'GluonTS'),
    ]
    all_results.append(test_category("Deep Learning - Specialized", dl_specialized))

    # =========================================================================
    # GRAPH NEURAL NETWORKS
    # =========================================================================
    gnn_packages = [
        ('torch_geometric', 'PyTorch Geometric'),
        ('torch_scatter', 'Torch Scatter'),
        ('torch_sparse', 'Torch Sparse'),
        ('dgl', 'DGL'),
    ]
    all_results.append(test_category("Graph Neural Networks", gnn_packages))

    # =========================================================================
    # BAYESIAN & PROBABILISTIC
    # =========================================================================
    bayesian_packages = [
        ('pymc', 'PyMC'),
        ('arviz', 'ArviZ'),
        ('pyro', 'Pyro'),
    ]
    all_results.append(test_category("Bayesian & Probabilistic", bayesian_packages))

    # =========================================================================
    # MODEL INTERPRETATION
    # =========================================================================
    interpretation_packages = [
        ('shap', 'SHAP'),
        ('lime', 'LIME'),
        ('interpret', 'InterpretML'),
    ]
    all_results.append(test_category("Model Interpretation", interpretation_packages))

    # =========================================================================
    # HIERARCHICAL FORECASTING
    # =========================================================================
    hierarchical_packages = [
        ('hts', 'Scikit-HTS'),
    ]
    all_results.append(test_category("Hierarchical Forecasting", hierarchical_packages))

    # =========================================================================
    # UNCERTAINTY QUANTIFICATION
    # =========================================================================
    uncertainty_packages = [
        ('mapie', 'MAPIE'),
    ]
    all_results.append(test_category("Uncertainty Quantification", uncertainty_packages))

    # =========================================================================
    # CAUSAL INFERENCE
    # =========================================================================
    causal_packages = [
        ('dowhy', 'DoWhy'),
        ('causalml', 'CausalML'),
        ('tigramite', 'Tigramite'),
    ]
    all_results.append(test_category("Causal Inference", causal_packages))

    # =========================================================================
    # ONLINE LEARNING
    # =========================================================================
    online_packages = [
        ('river', 'River'),
    ]
    all_results.append(test_category("Online Learning", online_packages))

    # =========================================================================
    # HYPERPARAMETER OPTIMIZATION
    # =========================================================================
    hpo_packages = [
        ('optuna', 'Optuna'),
        ('hyperopt', 'Hyperopt'),
    ]
    all_results.append(test_category("Hyperparameter Optimization", hpo_packages))

    # =========================================================================
    # MLOPS
    # =========================================================================
    mlops_packages = [
        ('mlflow', 'MLflow'),
        ('wandb', 'Weights & Biases'),
        ('tensorboard', 'TensorBoard'),
    ]
    all_results.append(test_category("MLOps & Experiment Tracking", mlops_packages))

    # =========================================================================
    # MODEL SERVING
    # =========================================================================
    serving_packages = [
        ('fastapi', 'FastAPI'),
        ('uvicorn', 'Uvicorn'),
        ('streamlit', 'Streamlit'),
        ('gradio', 'Gradio'),
        ('dash', 'Dash'),
    ]
    all_results.append(test_category("Model Serving & Deployment", serving_packages))

    # =========================================================================
    # UTILITIES
    # =========================================================================
    utility_packages = [
        ('tqdm', 'tqdm'),
        ('yaml', 'PyYAML'),
        ('dotenv', 'python-dotenv'),
        ('requests', 'Requests'),
    ]
    all_results.append(test_category("Utilities", utility_packages))

    # =========================================================================
    # GPU CHECKS
    # =========================================================================
    print_header("GPU AVAILABILITY CHECK")

    # PyTorch GPU
    try:
        import torch
        if torch.cuda.is_available():
            print_success(f"PyTorch CUDA Available: {torch.cuda.get_device_name(0)}")
            print_info(f"  CUDA Version: {torch.version.cuda}")
            print_info(f"  GPU Count: {torch.cuda.device_count()}")
        elif hasattr(torch.backends, 'mps') and torch.backends.mps.is_available():
            print_success("PyTorch MPS (Apple Silicon) Available")
        else:
            print_warning("PyTorch: CPU only (no GPU detected)")
    except Exception as e:
        print_error(f"PyTorch GPU check failed: {e}")

    # TensorFlow GPU
    try:
        import tensorflow as tf
        gpus = tf.config.list_physical_devices('GPU')
        if gpus:
            print_success(f"TensorFlow GPU Available: {len(gpus)} device(s)")
            for gpu in gpus:
                print_info(f"  {gpu.name}")
        else:
            print_warning("TensorFlow: CPU only (no GPU detected)")
    except Exception as e:
        print_error(f"TensorFlow GPU check failed: {e}")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_header("VALIDATION SUMMARY")

    total_packages = sum(r['total'] for r in all_results)
    total_passed = sum(r['passed'] for r in all_results)
    total_failed = sum(r['failed'] for r in all_results)
    success_rate = (total_passed / total_packages * 100) if total_packages > 0 else 0

    print(f"Total Packages Tested: {total_packages}")
    print_success(f"Passed: {total_passed}")
    if total_failed > 0:
        print_error(f"Failed: {total_failed}")
    print(f"\nSuccess Rate: {success_rate:.1f}%\n")

    if success_rate == 100:
        try:
            print_success("🎉 All packages installed successfully!")
        except:
            print_success("SUCCESS! All packages installed successfully!")
        print_info("\nYou're ready to start the forecasting tutorial!")
        print_info("Next steps:")
        print_info("  1. jupyter lab")
        print_info("  2. Open data_extention.ipynb")
        return 0
    elif success_rate >= 90:
        print_warning("Most packages installed, but some are missing.")
        print_info("\nYou can proceed with caution. Some advanced notebooks may not work.")
        print_info("To fix missing packages:")
        print_info("  uv sync")
        return 1
    else:
        print_error("Installation incomplete. Many packages are missing.")
        print_info("\nPlease run the setup again:")
        print_info("  Windows: setup_uv.bat")
        print_info("  Linux/Mac: ./setup_uv.sh")
        return 2

if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print_warning("\n\nValidation interrupted by user.")
        sys.exit(130)
    except Exception as e:
        print_error(f"\n\nUnexpected error during validation: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
