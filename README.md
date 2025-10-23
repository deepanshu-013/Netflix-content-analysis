# Netflix Content Analysis Project

## Project Overview

This project provides an in-depth analysis of Netflix's content library, including data cleaning, exploratory data analysis, statistical testing, content-based recommender system, and advanced visualizations. The primary goal is to extract insights about Netflix's catalog and provide recommendations.

---

## Folder Structure

Netflix-content-analysis/
│
├── Visualization/ # Contains images and charts generated during analysis
├── 01_data_cleaning_info.ipynb # Data cleaning and preprocessing notebook
├── 02_eda_visualization.ipynb # Exploratory Data Analysis and visualization notebook
├── 03_statistical_analysis.ipynb # Statistical testing and correlation analysis notebook
├── 04_content_recommender_system.ipynb # Content-based recommendation system notebook
├── 05_advance_visuaization.ipynb # Advanced, interactive visualizations notebook
├── cleaned_netflix_titles.csv # Cleaned and processed Netflix dataset (CSV)
├── netflix_titles.csv # Raw Netflix dataset CSV
├── main_run_all.py # Main script to run all notebooks sequentially
└── README.md # Project documentation (this file)

---

## Getting Started

### Prerequisites

- Python 3.7 or higher
- Recommended to create a virtual environment

### Installation

1. Clone this repository:

git clone https://github.com/your-username/Netflix-content-analysis.git
cd Netflix-content-analysis

2. Create and activate a virtual environment:
python -m venv venv
source venv/bin/activate # On Windows: venv\Scripts\activate

3. Install the required packages:
pip install -r requirements.txt

---

## Usage

### Running the Entire Pipeline

Run the main driver script to execute all notebooks in the correct order. This script uses `papermill` to execute notebooks and saves output versions.

python main_run_all.py

### Alternatively, manually running notebooks

You can open each `.ipynb` notebook in Jupyter or VS Code (with Jupyter extension) and run them individually in the following order:

1. `01_data_cleaning_info.ipynb`  
2. `02_eda_visualization.ipynb`  
3. `03_statistical_analysis.ipynb`  
4. `04_content_recommender_system.ipynb`  
5. `05_advance_visuaization.ipynb`

---

## Project Details

### Data Cleaning

- `01_data_cleaning_info.ipynb` loads `netflix_titles.csv`, handles missing data, formats columns, and creates the cleaned dataset saved as `cleaned_netflix_titles.csv`.

### Exploratory Data Analysis & Visualization

- `02_eda_visualization.ipynb` imports the cleaned data and explores temporal trends, genre distribution, content ratings, and more with static visualizations saved in the `Visualization` folder.

### Statistical Analysis

- `03_statistical_analysis.ipynb` runs correlation matrices, hypothesis testing (chi-square, t-tests) and interprets statistical significance.

### Recommender System

- `04_content_recommender_system.ipynb` builds a simple content-based recommendation system using TF-IDF and cosine similarity on combined textual content features.

### Advanced Visualizations

- `05_advance_visuaization.ipynb` creates advanced and interactive visualizations using Plotly and network graphing techniques.














