# Notebook revision summary

## Reviewer comments

| Reviewer concern | Original notebook | Revision and evidence |
| --- | --- | --- |
| Evaluate on independent data | No. The forest was fitted and scored on all rows. | Chronological hold-out with 344 training months, 99 validation months, and 49 test months. Feature screening, encoding, and forest fitting use training data. Validation selects the cutoff. The frozen model is scored on the last 49 months. See Tables 2 and 5, and `output/dataset_split_summary.csv`. |
| Add figures and improve tables | Partially. It plotted training-fit predictions and feature importance. | Added five 300 DPI PNGs, including observed versus predicted on the test period, and numbered notebook tables with units and explanations. See `output/figures/`. |
| Replace the five example predictions with representative statistics | Partially. It reported training-fit R² and RMSE and showed five predictions. | Tables 5 and 6 report full-partition metrics and test residual statistics. All 49 test predictions are in `output/test_predictions_and_residuals.csv`. Figures 1, 2 and 5 use the entire test period. |
| Explain the 1% feature-importance cutoff | No. The notebook removed `pv_500` without validation sensitivity analysis. | Table 3 and Figure 4 compare no removal, 0.5%, 1%, 2% and 5%. The 0.5% and 1% cutoffs selected the same ten predictors and tied for lowest validation RMSE (0.266764 CSV units). The documented tie-break selected 0.5%. See `output/feature_threshold_sensitivity.csv` and `output/feature_importance_scores.csv`. |

## Experimental results

| Partition | Dates | N | MAE | MSE | RMSE | R² | Mean residual | Median absolute error |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Training | 1983-10 to 2012-05 | 344 | 0.068268 | 0.010269 | 0.101335 | 0.857429 | 0.007033 | 0.043316 |
| Validation | 2012-06 to 2020-08 | 99 | 0.173588 | 0.071163 | 0.266764 | 0.037983 | 0.004070 | 0.112775 |
| Test | 2020-09 to 2024-09 | 49 | 0.202998 | 0.091192 | 0.301979 | -0.042560 | 0.001511 | 0.137202 |

Errors are in CSV units, MSE is in squared CSV units, and R² is dimensionless. A residual equals observed minus predicted. Test residual standard deviation was 0.300521, and residuals ranged from −1.018802 to 0.322423. Full results appear in `output/model_evaluation_metrics.csv` and `output/test_residual_summary.csv`.

The validation RMSE was 2.63 times the training RMSE, consistent with possible overfitting, temporal changes, or both. The negative test R² means the model had higher squared error than the constant reference defined by the observed test-period mean. That reference defines R² and does not represent a forecast issued before the test period. The legacy metrics in `rf_model.original.ipynb` remain a record of training-set fit.

## Figures

1. `output/figures/01_observed_vs_predicted.png`
2. `output/figures/02_test_residuals.png`
3. `output/figures/03_feature_importance.png`
4. `output/figures/04_threshold_sensitivity.png`
5. `output/figures/05_test_precipitation_over_time.png`

## Remaining limitations

- The supplied monthly tables contain 501 distinct months. The revised experiment follows the requested sample rule and excludes January through September 1983 before splitting. The remaining 492 months run from October 1983 through September 2024. This matches the manuscript sample count and shifts its reported start date. The source CSVs and manuscript were kept intact.
- NASA's GPCP metadata identifies `sat_gauge_precip` in mm/day. The Copernicus ECV dataset cited in the manuscript lists its precipitation variable in m/day. The original precipitation file and upstream preprocessing code are unavailable, so the exact source product, unit conversion, and spatial and temporal aggregation of the study target remain unverified. The notebook applies no unit conversion and labels outputs in CSV units. [NASA GPCP metadata](https://ntrs.nasa.gov/api/citations/20220018559/downloads/AGU_gpcp_zl2%20%20-%20Read-Only.pdf#page=1) · [Copernicus ECV metadata](https://cds.climate.copernicus.eu/datasets/ecv-for-climate-change?tab=overview)
- The available notebook and scripts can verify the revised train-only transformations and the absence of the target and timestamp from the predictors. Verification of upstream time alignment, spatial extraction, and conversion requires the original data and preprocessing records.
- The model uses same-month atmospheric observations. The independent evaluation supports conclusions about retrospective estimation conditioned on those inputs. Advance forecasts require inputs available by the issue date. Flash flood prediction generally requires finer temporal resolution and hydrological variables.

## Reproduction

Open `rf_model.ipynb` from the project directory and run all cells with a Python kernel that has NumPy, pandas, SciPy, scikit-learn, Matplotlib, and IPython. The notebook reads `climate_dataset_with_season.csv` and regenerates the CSVs and PNGs under `output/`. The verified run used Python 3.12, pandas 3.0.1, NumPy 2.3.5, SciPy 1.18.1, scikit-learn 1.9.1, and Matplotlib 3.11.2.
