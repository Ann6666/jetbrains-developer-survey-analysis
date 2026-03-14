
# Developer Role Multiplicity Analysis

Analysis of how often developers report multiple professional roles using data from the JetBrains Developer Ecosystem Survey (2022–2025).

The project explores whether developers are increasingly taking on multiple responsibilities and how this pattern differs across seniority levels.

## Research Questions

Has the share of developers with multiple roles increased over time?

How common are multi-role profiles among developers?

Do senior developers report multiple roles more often than junior developers?

Is the growth in multi-role profiles evenly distributed across seniority levels?

## Dataset

The analysis uses publicly available data from the [JetBrains Developer Ecosystem Survey.](https://devecosystem-2025.jetbrains.com/)

### Years included:

2022

2023

2024

2025

### Each dataset contains responses from developers worldwide and includes information about:

job roles

position level

experience

developer tools

## Data Preparation

#### The following preprocessing steps were applied:

1. Restructuring the raw dataset

2. The original survey data contains a very large number of columns because many answers are stored in separate fields.
A Python script(src/main.py) was written to reorganize the dataset and reduce the number of columns while preserving all information.

3. Extracting job role information from multiple columns

4. Combining role selections into a single list per respondent

5. Calculating the number of roles per respondent

6. Standardizing seniority categories

7. Handling missing values

8. Data validation and consistency checks

9. Reusable data transformation pipeline

## Key Findings

- The share of developers reporting multiple roles increased between 2022 and 2025.

- The proportion of respondents with four or more roles grew from 5.8% to 9.4%.

- The distribution shifted slightly away from single-role profiles.

- Multi-role profiles are significantly more common among senior developers.

- The growth in role multiplicity appears to be concentrated among more experienced professionals.

### Visualizations

#### Distribution of number of roles

<img src="./figures/distrib_role_count.png" width="500">

Most developers report one or two roles, but a notable share report multiple professional responsibilities.

#### Average number of roles by seniority

<img src="./figures/avg_roles_bylevel.png" width="500">

More experienced developers tend to report more roles on average, 
although the “Other” category shows the highest value.

#### Share of developers with multiple roles by seniority

<img src="./figures/resp_3+roles.png" width="500">

Multi-role profiles are substantially more common among senior developers.

### Limitations

The JetBrains Developer Ecosystem Survey is conducted annually with different respondents each year. Because of this, some changes over time may reflect differences in the sample rather than true longitudinal changes.

All responses are self-reported, and interpretations of job roles may vary across respondents.

The “Other” seniority category may include hybrid or leadership roles that are not captured by standard seniority levels.

### Tools Used

- Python

- Pandas

- Seaborn

- Matplotlib

- Jupyter Notebook
