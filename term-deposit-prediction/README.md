# Term deposit subscription prediction

Group machine learning coursework. A highly imbalanced binary classification problem (11.23 % positives) on bank marketing data. The metric is Macro F1 and the `duration` variable is not used, to avoid data leakage.

## Contents
- `analysis.ipynb`: exploratory analysis, preprocessing with `Pipeline`, validation (hold-out and stratified CV), comparison of KNN, decision tree, bagging, Random Forest, Extra Trees and AdaBoost, and Kaggle results. Chart labels and printed messages are in Spanish.

## Results
Best private score on Kaggle: 0.6870 (optimised decision tree with a 0.73 threshold).

## Data
The data files (`train.csv`, `test_nolabel.csv`, `sample_submission.csv`) are not included because they are course material. To run the notebook, place them in the same folder.

## Authors
Group work by Helena Montejo, Icíar Guerrero, Belén Tejido and Flavia Buitrón.
