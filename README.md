**# Student-Performance-Dashboard**
----------------------------------------

**📌 Project Overview**
-------------------------

This project focuses on analyzing and predicting student performance using a dataset. The workflow includes data cleaning, preprocessing, model training, and dashboard creation. A Random Forest Classifier was trained to predict student grades, and an interactive Streamlit application was built to showcase results.

**🛠️ Key Steps**
-------------------

🔹 Data Cleaning & Preprocessing

    Handled null values and missing data
    
    Removed duplicate records
    
    Applied label encoding to categorical columns

🔹 Model Training

    Used Random Forest Classifier to train on the preprocessed dataset
    
    Evaluated model performance using accuracy and other metrics

🔹 Dashboard (Streamlit App)

    Displays the top five students from the dataset with their details
    
    Provides an interactive interface for exploring predictions

📊 Data Visualization

    To better understand the distribution of weekly self-study hours, the following plots were created:
    
    Histogram → Shows the frequency distribution of weekly self-study hours.
    
    Boxplot → Highlights the median, quartiles, and possible outliers.
    
    Scatter Plot → Plots each student’s weekly self-study hours against their student ID.

    Example:
    X-axis: student_id
    Y-axis: weekly_self_study_hours

**🛠️ Tools & Technologies**
-------------------------------

    Python (Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn)
    
    Random Forest Classifier
    
    Streamlit for dashboard development

**✅ Results**
--------------------

    Achieved reliable predictions of student grades
    
    Built a user-friendly Streamlit dashboard for data exploration and insights
    
    Visualized study patterns with histogram, boxplot, and scatter plots    
