import streamlit as st
import pandas as pd
import numpy as np

# Title of the app
st.title("Portfolio Profile of Realeboga")

# Collect basic information
name = "Realeboga Sandra Moshotetsi"
field = "Computer Science"
unit = "Unit for Data Science and Computing"
department =" Department of Computer Science"
school = "Computer Science and Information Systems"
institution = "North-West University"


# Display basic profile information
st.header("Researcher Overview")
st.write(f"**Name:** {name}")
st.write(f"**Field of Research:** {field}")
st.write(f"**Unit:** {unit}")
st.write(f"**Department:** {department}")
st.write(f"**School:** {school}")
st.write(f"**Institution:** {institution}")

st.image(
    "https://youthincmag.com/wp-content/uploads/2021/06/2-1024x683-1.jpg",
    caption="Data Analyst and Software Developer Enthusiastic"
)

# Add a section for publications
st.header("Publications")
uploaded_file = st.file_uploader("Upload a CSV of Publications", type="csv")

if uploaded_file:
    publications = pd.read_csv(uploaded_file)
    st.dataframe(publications)

    # Add filtering for year or keyword
    keyword = st.text_input("Filter by keyword", "")
    if keyword:
        filtered = publications[
            publications.apply(lambda row: keyword.lower() in row.astype(str).str.lower().values, axis=1)
        ]
        st.write(f"Filtered Results for '{keyword}':")
        st.dataframe(filtered)
    else:
        st.write("Showing all publications")

# Add a section for visualizing publication trends
st.header("Publication Trends")
if uploaded_file:
    if "Year" in publications.columns:
        year_counts = publications["Year"].value_counts().sort_index()
        st.bar_chart(year_counts)
    else:
        st.write("The CSV does not have a 'Year' column to visualize trends.")

# Add STEM Data Section
st.header("Explore Projects Done")

# Generate dummy data
ml_data = pd.DataFrame({
    "Machine Learning Experiment": ["Random Forest", "XGBoots", "SVM", "Linear Regression", "LightGBM"],
    "Accuracy": [4.2, 1.5, 2.9, 3.4, 7.1],
    "Date": pd.date_range(start="2024-01-01", periods=5),
})

dl_data = pd.DataFrame({
    "Deep Learning": ["KNN", "CNN", "MLP", "RNN", "GAN"],
    "Recall": [-2.0, -4.6, -1.8, 0.2, -12.7],
    "Observation Date": pd.date_range(start="2024-01-01", periods=5),
})

weather_data = pd.DataFrame({
    "City": ["Fourways", "Centurion", "Pretoria North", "Pretoria West", "Pretoria East"],
    "Temperature (°C)": [25, 10, -3, 15, 30],
    "Humidity (%)": [65, 70, 55, 80, 50],
    "Recorded Date": pd.date_range(start="2024-01-01", periods=5),
})

# Tabbed view for STEM data
st.subheader("STEM Data Viewer")
data_option = st.selectbox(
    "Choose a dataset to explore", 
    ["Machine Learning Experiments", "Deep Learning Experiments", "Weather Forecast"]
)

if data_option == "Machine Learning Experiments":
    st.write("### Machine Learning Experiments Data")
    st.dataframe(ml_data)
    # Add widget to filter by Energy levels
    energy_filter = st.slider("Filter by accuracy", 0.0, 10.0, (0.0, 10.0))
    filtered_ml = ml_data[
        ml_data["Accuracy"].between(energy_filter[0], energy_filter[1])
    ]
    st.write(f"Filtered Results for Energy Range {energy_filter}:")
    st.dataframe(filtered_ml)

elif data_option == "Deep Learning Experiments":
    st.write("### Deep Learning Experiments data")
    st.dataframe(dl_data)
    # Add widget to filter by Brightness
    brightness_filter = st.slider("Filter by Brightness (Recall)", -15.0, 5.0, (-15.0, 5.0))
    filtered_dl = dl_data[
      dl_data["Recall"].between(brightness_filter[0], brightness_filter[1])
    ]
    st.write(f"Filtered Results for Brightness Range {brightness_filter}:")
    st.dataframe(filtered_dl)

elif data_option == "Weather Forecast":
    st.write("### Weather Forecast")
    st.dataframe(weather_data)
    # Add widgets to filter by temperature and humidity
    temp_filter = st.slider("Filter by Temperature (°C)", -10.0, 40.0, (-10.0, 40.0))
    humidity_filter = st.slider("Filter by Humidity (%)", 0, 100, (0, 100))
    filtered_weather = weather_data[
        weather_data["Temperature (°C)"].between(temp_filter[0], temp_filter[1]) &
        weather_data["Humidity (%)"].between(humidity_filter[0], humidity_filter[1])
    ]
    st.write(f"Filtered Results for Temperature {temp_filter} and Humidity {humidity_filter}:")
    st.dataframe(filtered_weather)


#Skills
   
st.header("Technical Skills")

skills = {
    "Python": 90,
    "React": 60,
    "Streamlit": 50,
    "Machine Learning": 85,
    "ETL Data Pipeline"
    "Data Visualization": 80,
    "SQL": 75,
    "Deep Learning": 70,
}

for skill, level in skills.items():
    st.write(skill)
    st.progress(level)

# Add a contact section
st.header("Contact Information")
Email = "moshotetsirealeboga@gmail.com"
LinkedIn = "linkedin.com/in/realeboga-moshotetsi-191237241"
GitHub = "github.com/Realeboga7"
st.write(f"You can reach {name} at {Email}.")
st.write(f"LinkedIn: {LinkedIn}.")
st.write(f"GitHub: {GitHub}.")