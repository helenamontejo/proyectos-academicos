# Spain salary analysis (1995-2022)

Coursework notebook, completed in December 2025 and revised in December 2026, going beyond the course requirements. It combines Spanish population data with seven editions of the Wage Structure Survey (*Encuesta de Estructura Salarial*) from the National Statistics Institute (INE).

[`salary_analysis.ipynb`](salary_analysis.ipynb) covers:

- Loading and reshaping the population data and the survey microdata
- Pre-processing variables across survey years
- Analysis of male and female respondents, part-time jobs and population change
- Visualisations of population change by region and of survey respondents
- Further analysis of salaries and education, early school leaving and graduate employment, using Eurostat data

Salary charts use the 2022 survey and annual gross salaries. They describe the survey sample: the survey weights are not applied.

Libraries: pandas (below version 3), NumPy, Matplotlib, seaborn, lxml. Install them with `pip install -r requirements.txt`.

## Data

The data files are not included in this repository. Download them and place them in this folder.

| Files | Source |
|---|---|
| `ResultadosINE2025.html` | Population data, [National Statistics Institute](https://www.ine.es) |
| `EES_cuatrienal_1995.csv`, `EES_cuatrienal_2002.csv`, `EES_cuatrienal_2006.csv`, `EES_2010.csv`, `EES_2014.csv`, `EES_2018.csv`, `EES_2022.tab` | [Wage Structure Survey microdata](https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736177025&menu=resultados&idp=1254735976596#!tabs-1254736195110), National Statistics Institute |
| `edat_lfse_14__custom_12249541_linear_2_0.csv`, `estat_tps00053.tsv` | [Eurostat database](https://ec.europa.eu/eurostat/web/education-and-training/data/database) (datasets `edat_lfse_14`, `tps00053`) |
