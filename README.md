# Monthly Precipitation in Kerrville, Texas

A student research project using Random Forest regression to estimate monthly precipitation from atmospheric conditions and season. The model uses weather variables from the same month, so this is a retrospective estimation study rather than an advance weather forecast.

## Run the analysis

Use Python 3.12. From the project directory:

```sh
python -m venv .venv
# On Windows PowerShell:
.venv\Scripts\Activate.ps1
# On macOS or Linux:
# source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyter lab rf_model.ipynb
```

Run all notebook cells with the project directory as the working directory. The notebook reads `climate_dataset_with_season.csv`, excludes the earliest nine records, and regenerates the CSVs and plots in `output/`.

## Data and evaluation

The input is an already merged monthly climate table. The original source files and the full upstream merge procedure are unavailable. The analysis uses 492 months (October 1983 through September 2024), split chronologically into 344 training, 99 validation, and 49 test months. Feature screening uses training months, and threshold selection uses validation months. Test MAE was 0.2030 and test RMSE was 0.3020 in the paper's adopted reporting unit of mm/day. Test R² was −0.0426. The paper uses mm/day based on the matching precipitation field's expected unit, without a numerical conversion; the source export does not independently verify that unit.

## Project files

| Path | Purpose |
| --- | --- |
| [rf_model.ipynb](rf_model.ipynb) | Executed notebook for preprocessing, model fitting, threshold comparison, and independent testing |
| [climate_dataset_with_season.csv](climate_dataset_with_season.csv) | Monthly input table used by the notebook and the supplementary script |
| [project.py](project.py) | Original supplementary correlation and seasonal ANOVA script for the full input table |
| [output/](output/) | Evaluation tables, test predictions, residuals, and five 300 DPI figures |
| [paper_revised/](paper_revised/) | Revised PDF, LaTeX source, ACL style, manuscript figures, and annotated change list |
| [REVISION_SUMMARY.md](REVISION_SUMMARY.md) | Reviewer comments, revisions, results, and remaining limitations |

To recompile the manuscript, run `latexmk -pdf revised_paper.tex` from `paper_revised/`, or import that directory's source, style, and figures into a LaTeX editor.
