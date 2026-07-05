# Python ML Libraries Practice

This repository is a beginner-friendly hands-on practice project for learning the most important Python libraries used in data analysis, machine learning, and deep learning. It includes small examples for NumPy, Pandas, Matplotlib, Seaborn, scikit-learn, PyTorch, TensorFlow, SciPy, XGBoost, and LightGBM [1][2][3].

## Project goal

The purpose of this repository is to understand each library in simple terms, practice basic code, and learn where each tool fits in the machine learning workflow [1][4]. The examples focus on core concepts such as arrays, dataframes, visualization, regression, prediction, and model training [5][3].

## Libraries covered

| Library | Purpose | Category in ML/DS |
|---|---|---|
| NumPy | Fast numerical arrays and mathematical operations [1][3] | Numerical computing |
| Pandas | Data loading, cleaning, filtering, and analysis [1][5] | Data manipulation |
| Matplotlib | Basic plotting and chart creation [1][4] | Visualization |
| Seaborn | Statistical visualization with cleaner charts [6][3] | Visualization |
| scikit-learn | Classical machine learning models and utilities [2][3] | Machine learning |
| TensorFlow | Deep learning and neural networks [4][2] | Deep learning |
| PyTorch | Deep learning and tensor-based neural networks [2][3] | Deep learning |
| SciPy | Scientific computing, statistics, and optimization [7][4] | Scientific computing |
| XGBoost | High-performance gradient boosting for tabular data [2][8] | Machine learning |
| LightGBM | Fast gradient boosting for large datasets [2][8] | Machine learning |

## Suggested structure

```text
python-ml-libraries/
├── numpy/
├── pandas_practice/
├── matplotlib_seaborn/
├── sklearn/
├── tensorflow/
├── pytorch/
├── scipy/
├── xgboost_learn/
├── lightgbm/
├── input/
│   └── student_scores.csv
├── requirements.txt
└── README.md
```

## Installation

Create and activate a virtual environment, then install the required libraries.

```bash
python -m venv .venv
```

### Windows

```bash
.venv\Scripts\activate
pip install -r requirements.txt
```

### Linux / macOS

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

## Example requirements.txt

```txt
numpy
pandas
matplotlib
seaborn
scipy
scikit-learn
tensorflow
torch
xgboost
lightgbm
```

These package names match the standard Python ecosystem names used for installation with pip [9][10].

## Practice flow

A simple way to learn this repository is:

1. Start with NumPy for arrays and mathematical operations [1][3].
2. Move to Pandas for CSV handling and tabular data [1][5].
3. Use Matplotlib and Seaborn to visualize patterns in the data [1][6].
4. Use scikit-learn to train basic models such as linear regression [2][11].
5. Try XGBoost and LightGBM for stronger tabular prediction models [2][8].
6. Explore TensorFlow and PyTorch for neural networks and deep learning practice [4][3].

## Sample project

One practice project in this repository is a **Student Score Predictor**, where the goal is to predict exam scores from features such as study hours and related student attributes. This is a regression problem because the output is a continuous number rather than a class label [12][13].

### Typical workflow

- Load the dataset with Pandas.
- Visualize study hours vs exam score using Seaborn or Matplotlib.
- Split the dataset into training and test sets with `train_test_split()` [14][15].
- Train a model such as `LinearRegression()` from scikit-learn [11][16].
- Compare predicted and actual values using regression metrics.

## Common beginner issues

### 1. `module 'pandas' has no attribute 'read_csv'`

This usually happens when a local file or folder is named `pandas`, which shadows the real Pandas package [17][18]. Rename the file or folder and delete `__pycache__` if needed [17][19].

### 2. `Could not interpret value 'exam_score' for y`

This usually means the DataFrame does not contain a column with that exact name, or the CSV headers contain extra spaces [20][21]. Printing `df.columns` and stripping spaces often fixes it [22][23].

### 3. `NameError: X_train is not defined`

This means the dataset was not split before fitting the model. Create `X_train`, `X_test`, `y_train`, and `y_test` using `train_test_split()` before calling `fit()` [14][15].

## Why this repository is useful

This project helps build a strong foundation in the Python ML ecosystem by connecting theory with small working examples [1][2]. It is especially useful for beginners who want to understand not just code syntax, but also when and why each library is used in real machine learning workflows [5][3].

## Next improvements

Possible future additions:

- More datasets for classification and clustering.
- Jupyter notebooks for each library.
- Model evaluation reports and plots.
- Mini end-to-end projects using real-world datasets.
- GitHub Actions for automated testing.

## License

This repository is intended for learning and practice purposes.
