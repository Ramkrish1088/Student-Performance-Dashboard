import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Title
st.title("📊 Student Performance Dashboard")

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv(r'D:\DS\My_work\Student_Data\Data\student_performance.csv')

df_student = load_data()

# Show dataset preview
st.subheader("🔎 Dataset Preview")
st.dataframe(df_student.head())

# Show basic info
st.subheader("📌 Dataset Info")
st.write("Shape:", df_student.shape)
st.write("Columns:", list(df_student.columns))
st.write(df_student.describe(include="all"))

# Sidebar filters
st.sidebar.header("⚙️ Filters")
numeric_cols = df_student.select_dtypes(include=["int64", "float64"]).columns.tolist()
categorical_cols = df_student.select_dtypes(include=["object"]).columns.tolist()

# Categorical filter
for col in categorical_cols:
    options = st.sidebar.multiselect(f"Filter {col}", df_student[col].unique())
    if options:
        df_student = df_student[df_student[col].isin(options)]

st.subheader("🎯 Filtered Dataset")
st.dataframe(df_student)

# Visualization
st.subheader("📈 Visualizations")

# Histogram
st.write("### Histogram")
col = st.selectbox("Select column for histogram", numeric_cols)
fig, ax = plt.subplots()
sns.histplot(df_student[col], kde=True, ax=ax)
st.pyplot(fig)

# Boxplot
st.write("### Boxplot")
y_col = st.selectbox("Select column for boxplot", numeric_cols)
x_col = st.selectbox("Select categorical column", categorical_cols)
fig, ax = plt.subplots()
sns.boxplot(x=df_student[x_col], y=df_student[y_col], ax=ax)
st.pyplot(fig)

# Scatter plot
st.write("### Scatter Plot")
x_scatter = st.selectbox("X-axis", numeric_cols, key="scatter_x")
y_scatter = st.selectbox("Y-axis", numeric_cols, key="scatter_y")
fig, ax = plt.subplots()
sns.scatterplot(x=df_student[x_scatter], y=df_student[y_scatter], ax=ax)
st.pyplot(fig)

# Correlation Heatmap
st.write("### Correlation Heatmap")
fig, ax = plt.subplots(figsize=(10,6))
sns.heatmap(df_student[numeric_cols].corr(), annot=True, cmap="coolwarm", ax=ax)
st.pyplot(fig)

st.success("✅ Dashboard Ready")