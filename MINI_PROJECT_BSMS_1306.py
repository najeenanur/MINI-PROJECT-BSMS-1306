import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Project Charts Dashboard",
    layout="wide"
)
# This coding is for page configuration.

st.image('picture1.jpg')
st.title("📊 Mini Project BSMS 1306")
st.subheader("Factors Associated with Teenagers' Mental Health and Well-Being")
#This coding is for displaying header and title.

@st.cache_data
def load_data():
    df = pd.read_csv("Clean_Teen_Mental_Health_Dataset.csv")
# This coding is for loading the data.
    
    df = df.rename(columns={
        'daily_social_media_hours': 'Daily Social Media (Hours)',
        'anxiety_level': 'Anxiety Level (1-10)',
        'sleep_hours': 'Sleep Duration (Hours)',
        'depression_risk': 'Depression Risk',
        'screen_time_before_sleep': 'Screen Time Before Sleep (Hours)',
        'academic_performance': 'Academic Performance (GPA)'
    })
    return df
# This coding is to ensure consistent column naming to match project variables.

df = load_data()

tab1, tab2, tab3 = st.tabs([
    "🧠 Objective 1", 
    "🧠 Objective 2", 
    "🧠 Objective 3"
])
# This coding is for creating 3 clickable tabs.

with tab1:
    st.markdown("### Objective 1: To investigate the relationship between social media usage hours and anxiety levels among teenagers.")
    obj1_data = df.groupby('Anxiety Level (1-10)')['Daily Social Media (Hours)'].mean().reset_index()

    fig1 = px.line(
        obj1_data, 
        x='Anxiety Level (1-10)', 
        y='Daily Social Media (Hours)', 
        markers=True,
        title="Average Daily Social Media Hours by Anxiety Level",
        color_discrete_sequence=['#0000FF'] # Blue
    )
    fig1.update_layout(
        xaxis=dict(tickmode='linear', tick0=1, dtick=1), 
        yaxis=dict(range=[0, obj1_data['Daily Social Media (Hours)'].max() + 1], title="Average Daily Social Media (Hours)"),
        margin=dict(t=40, b=40)
    )
    st.plotly_chart(fig1, use_container_width=True)
# This coding is for creating the line chart for objective 1.

with tab2:
    st.markdown("### Objective 2: To analyze the effect of sleep duration on teenagers' depression risk.")
    obj2_data = df.groupby(['Sleep Duration (Hours)', 'Depression Risk']).size().reset_index(name='Count')

    risk_order = {"Depression Risk": ["high", "medium", "low"]}

    fig2 = px.bar(
        obj2_data, 
        x='Sleep Duration (Hours)', 
        y='Count', 
        color='Depression Risk',
        title="Depression Risk Distribution across Sleep Durations",
        barmode='group',
        category_orders=risk_order,
        color_discrete_map={'high': '#FF0000', 'medium': '#0000FF', 'low': '#008000'} # Pure Red, Blue, Green
    )
    
    fig2.update_layout(
        yaxis=dict(title="Number of Teenagers (Count)"),
        xaxis=dict(title="Sleep Duration (Hours)"),
        margin=dict(t=40, b=40)
    )
    st.plotly_chart(fig2, use_container_width=True)
# This coding is for creating the bar chart for objective 2.

with tab3:
    st.markdown("### Objective 3: To determine whether screen time before sleep affects teenagers' academic performance.")
    obj3_data = df.groupby('Screen Time Before Sleep (Hours)')['Academic Performance (GPA)'].mean().reset_index()

    fig3 = px.scatter(
        obj3_data, 
        x='Screen Time Before Sleep (Hours)', 
        y='Academic Performance (GPA)',
        title="Average Academic Performance by Screen Time Before Sleep",
        trendline="ols",
        trendline_color_override="#0000FF" # Blue
    )

    fig3.update_layout(
        xaxis=dict(
            tickmode='linear',
            tick0=0,
            dtick=0.5,  
            title="Screen Time Before Sleep (Hours)"
        ),
        yaxis=dict(
            range=[0, 4.2],  
            tickmode='linear',
            tick0=0,
            dtick=0.5,  
            title="Average Academic Performance (GPA)"
        ),
        margin=dict(t=40, b=40)
    )
    st.plotly_chart(fig3, use_container_width=True)
# This coding is for creating the scatter plot for objective 3.