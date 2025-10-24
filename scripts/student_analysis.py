import pandas as pd
import numpy as np
from sqlalchemy import create_engine

def generate_student_data(num_students=300, seed=42):
    """Generate synthetic student performance dataset."""
    np.random.seed(seed)
    students = pd.DataFrame({
        'student_id': range(1, num_students + 1),
        'gender': np.random.choice(['Male', 'Female'], num_students),
        'grade_level': np.random.choice([9, 10, 11, 12], num_students),
        'socioeconomic_status': np.random.choice(['Low','Medium','High'], num_students, p=[0.3,0.5,0.2]),
        'attendance_rate': np.random.uniform(0.6, 1.0, num_students),
        'avg_study_hours': np.random.uniform(1, 5, num_students)
    })

    # Calculate average score based on attendance, study hours, SES
    students['avg_score'] = (
        50 + students['attendance_rate'] * 40 + students['avg_study_hours'] * 3 +
        students['socioeconomic_status'].map({'Low': -5, 'Medium': 0, 'High': 5}) +
        np.random.normal(0, 5, num_students)
    ).clip(0, 100)

    # Label performance
    students['performance_label'] = np.where(students['avg_score'] >= 70, 'Good', 'Poor')
    return students


def save_to_database(df, db_name='student_performance.db', table_name='student_data'):
    """Save dataframe to SQLite database."""
    engine = create_engine(f'sqlite:///{db_name}')
    df.to_sql(table_name, engine, index=False, if_exists='replace')
    print(f"✅ Data saved to {db_name} (table: {table_name})")


def save_to_csv(df, csv_path='data/student_performance.csv'):
    """Save dataframe to CSV."""
    df.to_csv(csv_path, index=False)
    print(f"📁 Data saved to CSV at {csv_path}")


def main():
    students = generate_student_data()
    save_to_csv(students)
    save_to_database(students)
    print("🎉 Data generation complete! You can now open student_performance.ipynb to analyze it.")


if __name__ == "__main__":
    main()
