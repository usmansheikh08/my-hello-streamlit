import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Streamlit Demo App", layout="wide")


st.title("Automotive Engineering Center")
st.header("Vehicle Instrumentation")
st.subheader("Sensors and Instrumentation")
st.text("This coures teaches about the fundamentals of sensors, actutaor, electronics, etc.")

st.subheader("Student details")
name = st.text_input("Enter your name")
sess= st.text_input("Enter your session")
reg= st.number_input("Enter age", min_value=1, max_value=120, value=18)
level = st.slider("Select your difficulty level", 0,5,2)
if st.button("Register"):
	st.success(f"Hello{name}, session {sess}, registration {reg}")
choice = st.radio("Pick One", ["CAT", "Dog", "Bird"])
option = st.selectbox("Select animal:", ["Cat", "Dog", "Bird"])
selected = st.multiselect("Choose colors:", ["Red", "Green", "Blue"])
if st.checkbox("Show details"):
    st.info(f"Animal: {option}, Color: {selected}...")

st.header("3. Media & Data Display")

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Score": [85, 92, 78]
})
st.write("### Table Example")
st.dataframe(df)

st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRuKpO8XMuNL856uGm_5GadMFeJPrKMJvesLA&s", caption="Sample Image")

st.header("4. Charts")

chart_data = pd.DataFrame(np.random.randn(20, 3), columns=["a", "b", "c"])
st.line_chart(chart_data)
st.bar_chart(chart_data)
st.area_chart(chart_data)

x = np.linspace(0,10,500)
y = np.sin(x)+0.1*np.cos(10*x)
fig, ax = plt.subplots( )
ax.plot(x, y, color="blue")
ax.set_title("Matplotlib Sine Wave")
st.pyplot(fig)

st.header("5. Layouts")

col1, col2 = st.columns(2)
with col1:
    st.slider("evel", 0,5,2)



with col2:
    fig, ax = plt.subplots()
    ax.plot(x, y, color="blue")
    ax.set_title("Matplotlib Sine Wave")
    st.pyplot(fig)

with st.expander("Expand for details"):
    st.header("Sidebar adf")


# 8. FILE UPLOAD & DOWNLOAD
# ------------------------------
st.header("8. File Upload & Download")

uploaded = st.file_uploader("Upload a CSV", type=["csv"])

if uploaded is not None:
    df_uploaded = pd.read_csv(uploaded)
    st.dataframe(df_uploaded)

# 9. FORMS
# ------------------------------
st.header("9. Forms")

with st.form("my_form"):
    fname = st.text_input("First Name")
    lname = st.text_input("Last Name")
    submitted = st.form_submit_button("Submit")
if submitted:
    st.write("Submitted:", fname, lname)

parent_col1, parent_col2 = st.columns(2)

with parent_col1:
    st.write("Content in parent column 1")
    nested_col1, nested_col2 = st.columns(2)
    with nested_col1:
        st.write("Content in nested column 1")
    with nested_col2:
        st.write("Content in nested column 2")

with parent_col2:
    st.write("Content in parent column 2") 


# Create a top-level two-column layout
main_col1, main_col2 = st.columns(2)

with main_col1:
    st.header("Column 1")
    st.write("This is the first main column, which contains nested columns.")

    # Create two nested columns inside the first main column
    nested_col1, nested_col2 = st.columns(2)

    with nested_col1:
        st.subheader("Nested Column 1.1")
        st.write("This contains a bar chart.")
        
        # Create a bar chart using st.bar_chart()
        chart_data = pd.DataFrame(
            np.random.randn(20, 3),
            columns=['a', 'b', 'c']
        )
        st.bar_chart(chart_data)

    with nested_col2:
        st.subheader("Nested Column 1.2")
        st.write("This contains a line chart.")

        # Create a line chart using st.line_chart()
        chart_data = pd.DataFrame(
            np.random.randn(20, 2),
            columns=['y1', 'y2']
        )
        st.line_chart(chart_data)

with main_col2:
    st.header("Column 2")
    st.write("This is the second main column, which contains a single graph.")
    
    # Create an Altair chart in the second main column
    df = pd.DataFrame(
        np.random.randn(200, 3),
        columns=['x', 'y', 'z']
    )
    st.vega_lite_chart(df, {
        'mark': {'type': 'circle', 'tooltip': True},
        'encoding': {
            'x': {'field': 'x', 'type': 'quantitative'},
            'y': {'field': 'y', 'type': 'quantitative'},
            'size': {'field': 'z', 'type': 'quantitative'},
            'color': {'field': 'z', 'type': 'quantitative'},
        },
    }, use_container_width=True)



# Create a top-level two-column layout
main_col1, main_col2 = st.columns(2)

with main_col1:
    st.header("Column 1 (2x2 Graph Grid)")
    
    # Create the first row of two nested columns
    nested_col1, nested_col2 = st.columns(2)
    
    with nested_col1:
        st.subheader("Graph 1: Bar Chart")
        chart_data = pd.DataFrame(
            np.random.randn(20, 3),
            columns=['a', 'b', 'c']
        )
        st.bar_chart(chart_data)

    with nested_col2:
        st.subheader("Graph 2: Line Chart")
        chart_data = pd.DataFrame(
            np.random.randn(20, 2),
            columns=['y1', 'y2']
        )
        st.line_chart(chart_data)
        
    # Create the second row of two nested columns
    nested_col3, nested_col4 = st.columns(2)
    
    with nested_col3:
        st.subheader("Graph 3: Area Chart")
        chart_data = pd.DataFrame(
            np.random.randn(20, 3),
            columns=['a', 'b', 'c']
        )
        st.area_chart(chart_data)

    with nested_col4:
        st.subheader("Graph 4: Scatter Chart")
        chart_data = pd.DataFrame(
            np.random.randn(200, 3),
            columns=['x', 'y', 'z']
        )
        st.scatter_chart(chart_data, x="x", y="y", size="z", color="#0000ff")


with main_col2:
    st.header("Column 2 (Single Graph)")
    st.write("This is the second main column with a single large graph.")
    
    # Create an Altair chart in the second main column
    df = pd.DataFrame(
        np.random.randn(200, 3),
        columns=['x', 'y', 'z']
    )
    st.vega_lite_chart(df, {
        'mark': {'type': 'circle', 'tooltip': True},
        'encoding': {
            'x': {'field': 'x', 'type': 'quantitative'},
            'y': {'field': 'y', 'type': 'quantitative'},
            'size': {'field': 'z', 'type': 'quantitative'},
            'color': {'field': 'z', 'type': 'quantitative'},
        },
    }, use_container_width=True)
