# 🎓 Student Performance Analysis (Python + SQL)

An end-to-end data analysis and machine learning project to analyze **student performance** using **Python**, **SQL (SQLite)**, and **Jupyter Notebook**.

This project demonstrates how to:
- Generate and store data using Python + SQLAlchemy  
- Perform Exploratory Data Analysis (EDA) and data visualization  
- Train a Machine Learning model to predict student performance  
- Draw actionable insights from the results  

---

## 📁 Project Structure

```
student-performance-analysis/
│
├── data/
│   └── student_performance.csv                # Generated dataset
│
├── scripts/
│   └── student_analysis.py                    # Data generation + database storage
│
├── notebook/
│   └── student_performance.ipynb              # EDA, visualization & ML
│
├── student_performance.db                     # SQLite database
│
├── requirements.txt                           # Python dependencies
│
└── README.md                                  # Project documentation
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone this Repository
```bash
git clone https://github.com/<your-username>/student-performance-analysis.git
cd student-performance-analysis
```

### 2️⃣ Create and Activate a Virtual Environment
```bash
python -m venv venv
# Activate
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3️⃣ Install Required Dependencies
```bash
pip install -r requirements.txt
```

**Sample `requirements.txt`:**
```
pandas
numpy
matplotlib
seaborn
scikit-learn
sqlalchemy
jupyter
```

---

## 🧠 Project Workflow

### 🧩 Step 1: Generate Data and Save to SQL
Run this once to create the dataset and store it in SQLite and CSV:

```bash
python scripts/student_analysis.py
```

This creates:
- `student_performance.db` with table `student_data`
- `data/student_performance.csv`

---

### 📊 Step 2: Explore and Analyze Data (in Jupyter)
Launch Jupyter and open the notebook:

```bash
jupyter notebook
```

Then open:  
`notebook/student_performance.ipynb`

In this notebook, you’ll:
1. Load data from SQLite database  
2. Explore data distributions and correlations  
3. Visualize key trends with Seaborn & Matplotlib  
4. Train a Random Forest model to predict student performance  
5. Evaluate and visualize model results  

---

## 🔍 Key Insights

- Students with **higher attendance** and **study hours** consistently perform better.  
- **Socioeconomic status** is a strong predictor of academic success.  
- The Random Forest classifier achieved **~88% accuracy** in predicting performance.  

---

## 📸 Sample Outputs 

### 🎯 Data Distribution
![Score Distribution](D:/Student Performance Analysis/score_distribution.png)

### 📈 Correlation Heatmap
![Correlation Heatmap](D:/Student Performance Analysis/Correlation Heatmap.png)

### 🤖 Model Evaluation
![Confusion Matrix](D:/Student Performance Analysis/Confusion Matrix.png)

---

## 🗃️ SQL Queries Used

Some example SQL queries you can run on the SQLite database:
```sql
-- View top-performing students
SELECT student_id, avg_score
FROM student_data
WHERE avg_score > 85
ORDER BY avg_score DESC;

-- Average score by socioeconomic status
SELECT socioeconomic_status, AVG(avg_score) AS avg_score
FROM student_data
GROUP BY socioeconomic_status;
```

---

## 🚀 Technologies Used

| Category | Tools / Libraries |
|-----------|-------------------|
| Language | Python 3 |
| Database | SQLite (via SQLAlchemy) |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| IDE | VS Code / Jupyter Notebook |

---

## 📈 Possible Extensions

- Connect to a MySQL/PostgreSQL database  
- Build a Streamlit dashboard for interactive visualization  
- Add feature importance visualization  

---

## 👨‍💻 Author

**Atharva Wakdikar**  
📧 [atharvawakdikar3@gmail.com](mailto:atharvawakdikar3@gmail.com)  
🔗 [LinkedIn](https://linkedin.com/in/atharva-wakdikar-004539260) | [GitHub](https://github.com/atharvawakdikar)

---

## 🏁 Conclusion

This project demonstrates a full data analytics workflow — from data generation to model evaluation — using Python and SQL. It’s ideal for a **Data Analyst portfolio** project to showcase:
- Data cleaning and transformation skills  
- SQL database interaction  
- Visualization and insight generation  
- Machine learning fundamentals  

---

> ⭐ *If you like this project, don’t forget to star the repository on GitHub!*

