Which one to use first

For a student score predictor, the best flow is:

    1.Pandas to load and clean the dataset.
    2.NumPy for numeric handling if needed.
    3.Seaborn/Matplotlib to visualize study hours vs score.
    4.scikit-learn to train the regression model.
    5.XGBoost/LightGBM later if you want better accuracy on tabular data.
    6.TensorFlow/PyTorch only if the problem becomes image, text, or neural-network based.
    7.SciPy when you need scientific/statistical support beyond the basics.

Simple rule of thumb

Need to read and clean data → Pandas.

Need to do math fast → NumPy.

Need to see patterns → Matplotlib / Seaborn.

Need to build classical ML → scikit-learn.

Need deep learning → TensorFlow or PyTorch.

Need advanced math/stats → SciPy.

Need top performance on tabular data → XGBoost or LightGBM.