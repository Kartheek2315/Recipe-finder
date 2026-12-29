# Recipe Finder — Recipe Dataset Generator

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![CSV](https://img.shields.io/badge/CSV-Data-green?style=flat-square)

This project is a small Python script which generates a recipe dataset.
I made this dataset for practicing data analysis — like cleaning data,
filtering recipes, and finding patterns using Pandas.

## What the script generates

Running the script creates `recipe_finder.csv` with **1,000 recipes**.
Each recipe has these details:

| Column | Meaning |
| --- | --- |
| `recipe_id` | Unique ID for each recipe |
| `recipe_name` | Name of the recipe |
| `cuisine` | Indian, Italian, Chinese, Mexican, American, Thai, Japanese or French |
| `meal_type` | Breakfast, Lunch, Dinner, Snack or Dessert |
| `difficulty` | Easy, Medium or Hard |
| `cook_time_minutes` | Cooking time, between 10 and 180 minutes |
| `num_ingredients` | Number of ingredients, from 4 to 12 |
| `ingredients` | List of ingredients |
| `calories` | Calories, between 100 and 900 kcal |

Note: this is generated sample data for learning purpose. It is not
collected from any real website.

## How to run

You need Python 3. No extra libraries are needed.

```bash
python generate_dataset.py
```

This will create `recipe_finder.csv` in the same folder.

## What I can do with this data

- Practice CSV data cleaning and analysis using Pandas
- Filter recipes by cuisine, meal type, difficulty or cooking time
- Find which cuisine has more recipes, average cooking time, etc.
- Later, build a small recipe search or recommendation project

## Tech used

- Python 3
- Built-in `csv` and `random` modules

## My other projects

- [Sales Data Analysis](https://github.com/Kartheek2315/sales-data-analysis) — analysing one year sales data using Python and Pandas
- [FMML Labs](https://github.com/Kartheek2315/FMMLLABS) — my machine learning lab notebooks

## Author

**Duba Sri Siva Mani Kartheek** — [@Kartheek2315](https://github.com/Kartheek2315)
