# Mouse protein expression classification

Can 77 protein-expression measurements from the cerebral cortex identify which of eight experimental groups a previously unseen mouse belongs to? This project uses the [UCI Mice Protein Expression dataset](https://archive.ics.uci.edu/dataset/342/mice+protein+expression) to compare logistic regression with a most-frequent-class baseline on held-out mice.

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

Both models use three-fold stratified group cross-validation. All 15 measurements from a mouse stay in the same fold, so the test fold contains mice the model has never seen. Within each fold, the pipeline learns median imputation and standardization from the training rows, then fits class-weighted logistic regression. The dummy classifier predicts the most frequent class in each training fold.

## Preliminary results

The table shows mean scores across the three folds. Both metrics are calculated on individual measurement rows from held-out mice.

| Model | Balanced accuracy | Macro F1 |
| --- | ---: | ---: |
| Logistic regression | 64.9% | 64.3% |
| Dummy (most frequent) | 12.5% | 2.8% |

### Logistic regression by fold

| Held-out fold | Balanced accuracy | Macro F1 |
| --- | ---: | ---: |
| 1 | 61.0% | 61.2% |
| 2 | 65.8% | 65.7% |
| 3 | 67.9% | 66.1% |

With 72 animals in a single dataset, the estimates are preliminary.

## Next evaluation

Average each model’s 15 held-out class probability vectors per mouse, then use one prediction per mouse to calculate balanced accuracy, macro F1, and a confusion matrix.

## Run the notebooks

With Python 3 and Git installed, run the following commands. The notebooks fetch the data from UCI, so they need an internet connection.

```bash
git clone https://github.com/M00un/mouse-protein-ml.git
cd mouse-protein-ml
python -m pip install jupyterlab ipykernel pandas scikit-learn ucimlrepo
python -m jupyterlab
```

1. [Data audit](notebooks/01_data_audit.ipynb) checks the experimental units, class balance, missing values, and feature distributions.
2. [Group-aware modeling](notebooks/02_group_aware_modeling.ipynb) compares the logistic regression pipeline with the dummy classifier. It loads the source data independently and can be run on its own.

The repository code is available under the [MIT License](LICENSE).
