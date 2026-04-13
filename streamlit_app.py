import streamlit as st
import pandas as pd
import numpy as np

# st.title("🎈 My new Streamlit App")

"""
# My first app
Here's our first attempt at using data to create a table:
"""

df = pd.DataFrame({
  'first column': [1, 2, 3, 4],
  'second column': [10, 20, 30, 40]
})
df


dataframe = np.random.randn(10, 20)
st.dataframe(dataframe)

# styler object highlighting
dataframe = pd.DataFrame(
    np.random.randn(10, 20),
    columns=('col %d' % i for i in range(20)))

st.dataframe(dataframe.style.highlight_max(axis=0))

# static table
dataframe = pd.DataFrame(
    np.random.randn(10, 20),
    columns=('col %d' % i for i in range(20)))
st.table(dataframe)

# add a line chart
chart_data = pd.DataFrame(
     np.random.randn(20, 3),
     columns=['a', 'b', 'c'])

st.line_chart(chart_data)


# add a map 30.3298° N, 81.6592° W
map_data = pd.DataFrame(
    np.random.randn(1000, 2) / [50, 50] + [30.33, -81.66],
    columns=['lat', 'lon'])

st.map(map_data)


