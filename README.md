# Python-
Python-based IPL Match Analyzer using Pandas, NumPy and Matplotlib.

# 🏏 IPL Match Analyzer

## 📌 Project Overview

IPL Match Analyzer is a menu-driven Python application that analyses historical Indian Premier League (IPL) match data.

The main purpose of this project is to analyse whether winning the toss helps a team win the match.

It also provides information about team performance, venue performance, player achievements and head-to-head records between teams.

## 🎯 Objectives

- Load and analyse real IPL match data.
- Clean missing and inconsistent data.
- Calculate team-wise wins and win percentages.
- Analyse the relationship between toss results and match results.
- Compare batting-first and fielding-first performance at different venues.
- Identify the top 10 Player of the Match award winners.
- Compare the performance of two IPL teams.
- Display results using charts.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- VS Code

## 📂 Project Structure

```text
IPL-Match-Analyzer/
│
├── main.py
├── ipl_analysis.py
├── matches.csv
├── summary.txt
└── README.md
```

## ⚙️ Features

1. Dataset Overview – Displays dataset rows, columns, data types and missing values.
2. Team Performance – Calculates matches played, matches won and win percentage.
3. Toss Analysis – Calculates how often the toss winner also wins the match.
4. Venue Analysis – Compares batting-first and fielding-first results.
5. Top 10 Players – Displays the most frequent Player of the Match award winners.
6. Head-to-Head Record – Compares the historical performance of two IPL teams.
7. Data Visualization – Displays three different charts.
8. Save Report – Saves the analysis results into a text file.

## 📊 Charts and Their Explanation

### 1. Bar Chart – Wins by Each Team

The bar chart displays the total number of matches won by each IPL team.

**Explanation:** It helps compare team performance and identify teams with the highest number of wins.

### 2. Pie Chart – Toss Winner Match Result

The pie chart represents whether the team winning the toss also won the match.

**Explanation:** It compares the number and percentage of matches where the toss winner won or lost the match.

### 3. Line Chart – Matches Played in Each Season

The line chart shows the number of IPL matches played in different seasons.

**Explanation:** It helps understand changes in the number of matches played across IPL seasons.

## ▶️ How to Run the Project

### Step 1: Install Required Libraries

```bash
pip install pandas numpy matplotlib
```

### Step 2: Download the Dataset

Download the IPL Complete Dataset from Kaggle and place `matches.csv` in the project folder.

Dataset source: https://www.kaggle.com/datasets/patrickb1912/ipl-complete-dataset-20082020

### Step 3: Run the Program

Open the terminal in the project folder and execute:

```bash
python main.py
```

### Step 4: Select an Option

Use the menu to select the required analysis.

## 📋 Main Menu

```text
========== IPL MATCH ANALYZER ==========

1. Dataset overview
2. Team performance
3. Toss analysis
4. Venue analysis
5. Top Player of the Match winners
6. Head-to-head record
7. Show charts
8. Save report
0. Exit
```

## 📈 Conclusion

IPL Match Analyzer provides a simple way to analyse historical IPL match data.

It helps understand the relationship between toss decisions and match results, team performance, venue statistics and player achievements.

The final conclusion about whether winning the toss provides an advantage is based on the actual results calculated from the dataset.

## 👩‍💻 Project Information

**Project Name:** IPL Match Analyzer

**Programming Language:** Python

**Project Type:** Data Analysis

**Libraries:** Pandas, NumPy and Matplotlib
