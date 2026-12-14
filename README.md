# Mouse protein expression classification

Can 77 protein-expression measurements from the cerebral cortex identify which of eight experimental groups a previously unseen mouse belongs to? This project uses the [UCI Mice Protein Expression dataset](https://archive.ics.uci.edu/dataset/342/mice+protein+expression) to compare logistic regression, a shallow decision tree, and a most-frequent-class baseline on held-out mice.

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

All three models use the same three stratified, mouse-grouped cross-validation folds. All 15 measurements from a mouse stay in the same fold, so the test fold contains mice the model has never seen. Logistic regression uses median imputation, standardization, and class weights. The decision tree uses median imputation and class weights, with its maximum depth fixed at three. Each pipeline learns its preprocessing from the training fold. The dummy classifier predicts the most frequent class in that fold. Each fold uses 48 training mice and 24 test mice, with zero overlap.

## Results

### One prediction per mouse

For each model, the 15 held-out predictions for a mouse are combined by averaging its class probabilities and choosing the class with the highest average. The table pools one prediction per mouse across the three folds.

| Model | Balanced accuracy | Macro F1 |
| --- | ---: | ---: |
| Logistic regression | 69.7% | 69.0% |
| Dummy (most frequent) | 11.2% | 4.8% |
| Decision tree (depth 3) | 47.8% | 44.6% |

Logistic regression performed best overall, correctly classifying 50 of 72 mice. The decision tree identified 8 of 9 mice in class `t-SC-m`, compared with 4 of 9 for logistic regression. The tree also assigned that label to seven mice from other classes, compared with two for logistic regression.
![Balanced accuracy and macro F1 for all three models](figures/mouse_level_model_scores.png)

![Mouse-level confusion matrix for logistic regression](figures/mouse_level_confusion_matrix.svg)

Rows show the true class, columns show the predicted class, and each cell counts mice. Correct predictions appear on the diagonal.

### Individual measurement rows

These scores were calculated separately on individual rows from held-out mice and averaged across the three folds.

| Model | Balanced accuracy | Macro F1 |
| --- | ---: | ---: |
| Logistic regression | 64.9% | 64.3% |
| Dummy (most frequent) | 12.5% | 2.8% |

#### Logistic regression by fold

| Held-out fold | Balanced accuracy | Macro F1 |
| --- | ---: | ---: |
| 1 | 61.0% | 61.2% |
| 2 | 65.8% | 65.7% |
| 3 | 67.9% | 66.1% |


### Sensitivity to the train/test split

With the logistic regression settings fixed, we repeated the three-fold, mouse-grouped evaluation using random seeds 0 through 19. Each repeat scored one held-out prediction per mouse. Median balanced accuracy was 67.4%, with scores ranging from about 56% to 74% across the 20 repeats.
![Logistic regression scores across 20 mouse-grouped reruns](figures/mouse_split_sensitivity.png)

### Why the split must be by mouse

Using the same logistic regression pipeline, we repeated the row-level evaluation with measurement rows shuffled across folds instead of grouped by mouse.

| How the data was split | Mice in both training and test (each fold) | Balanced accuracy | Macro F1 |
| --- | ---: | ---: | ---: |
| Keep each mouse's rows together | 0 | 64.9% | 64.3% |
| Shuffle individual measurement rows | 72 | 98.8% | 98.8% |

When rows are shuffled, every test mouse also contributes measurements to training, so the model is partly recognising mice it has already seen. Treating the 15 repeated measurements per mouse as independent inflated balanced accuracy by about 34 percentage points.
## Saved results

- [Mouse-level scores](results/mouse_level_scores.csv) contains the exported comparison scores.
- [Mouse-level confusion matrix](results/mouse_level_confusion_matrix.csv) counts true and predicted classes for logistic regression.
- [Cross-validation split summary](results/mouse_cv_splits.csv) records the training and test mouse counts and their overlap in every fold.

## Limitations

The evaluation uses 72 mice from one dataset, with 7–10 animals per class. A few errors can substantially change the recall for a class. Performance on an independent group of mice remains unknown.

## Run the notebooks

With Python 3.12 and Git installed, run the following commands. The notebooks fetch the data from UCI, so they need an internet connection.

```bash
git clone https://github.com/M00un/mouse-protein-ml.git
cd mouse-protein-ml
python -m pip install -r requirements.txt
python -m jupyterlab
```

1. [Data audit](notebooks/01_data_audit.ipynb) checks the experimental units, class balance, missing values, and feature distributions.
2. [Group-aware modeling](notebooks/02_group_aware_modeling.ipynb) compares the three models, evaluates one prediction per mouse, checks the stability of the result across 20 random splits, and demonstrates the effect of data leakage. Run all cells from top to bottom to regenerate the CSV files in `results/` and the figures in `figures/`.
The repository code is available under the [MIT License](LICENSE).
