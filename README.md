# Mouse protein expression classification

Can 77 protein-expression measurements from the cerebral cortex identify which of eight experimental groups a previously unseen mouse belongs to? This project uses the [UCI Mice Protein Expression dataset](https://archive.ics.uci.edu/dataset/342/mice+protein+expression) to build a logistic regression baseline and evaluate it on held-out animals.

## Dataset

| Item | Count |
| --- | ---: |
| Biological mice | 72 |
| Repeated measurements per mouse | 15 |
| Total measurement rows | 1,080 |
| Protein-expression predictors | 77 |
| Experimental classes | 8 |

Each class contains 7–10 mice. Genotype, treatment, and behavior define the class label, so those columns are excluded from the predictors. The mouse ID is used only to group repeated measurements during validation.

## Modeling and validation

The model uses three-fold stratified group cross-validation. All 15 measurements from a mouse stay in the same fold, so the test fold contains mice the model has never seen. Within each fold, the pipeline learns median imputation and standardization from the training rows, then fits class-weighted logistic regression.

## Preliminary results

| Held-out fold | Balanced accuracy | Macro F1 |
| --- | ---: | ---: |
| 1 | 61.0% | 61.2% |
| 2 | 65.8% | 65.7% |
| 3 | 67.9% | 66.1% |
| **Mean** | **64.9%** | **64.3%** |

These are the saved modeling notebook scores for individual measurement rows from held-out mice. With 72 animals in a single dataset, the estimates are preliminary. The next evaluation will compare logistic regression with a dummy classifier on the same folds, average held-out class probabilities within each mouse, and report a confusion matrix and scores using one prediction per mouse.

## Run the notebooks

With Python 3 and Git installed, run the following commands. The notebooks fetch the data from UCI, so they need an internet connection.

```bash
git clone https://github.com/M00un/mouse-protein-ml.git
cd mouse-protein-ml
python -m pip install jupyterlab ipykernel pandas scikit-learn ucimlrepo
python -m jupyterlab
```

1. [Data audit](notebooks/01_data_audit.ipynb) checks the experimental units, class balance, missing values, and feature distributions.
2. [Group-aware modeling](notebooks/02_group_aware_modeling.ipynb) builds and evaluates the logistic regression pipeline. It loads the source data independently and can be run on its own.

The repository code is available under the [MIT License](LICENSE).
