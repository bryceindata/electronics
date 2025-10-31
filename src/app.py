
import streamlit as st
import pandas as pd
from pathlib import Path
import plotly.express as px

BASE = Path(__file__).resolve().parents[1] / 'data'

@st.cache_data
def load_inventory():
    return pd.read_csv(BASE / 'inventory_data.csv')

@st.cache_data
def load_risks():
    return pd.read_csv(BASE / 'risk_register.csv')

@st.cache_data
def load_schedule():
    return pd.read_excel(BASE / 'production_schedule.xlsx')

st.set_page_config(page_title='GoldieGroup Materials Dashboard', layout='wide')

st.title('GoldieGroup — Materials Flow Dashboard')

col1, col2 = st.columns([2,1])

with col1:
    st.header('Inventory Overview')
    inv = load_inventory()
    st.dataframe(inv)

    st.markdown('### Reorder Alerts')
    alerts = inv[inv['StockLevel'] <= inv['ReorderPoint']]
    if alerts.empty:
        st.success('No immediate reorder alerts. Stock levels above reorder points.')
    else:
        st.warning('Reorder needed for:')
        st.table(alerts[['ProductID','ProductName','StockLevel','ReorderPoint','Supplier']])

    st.markdown('### Inventory Visual (Stock vs Reorder)')
    fig = px.bar(inv, x='ProductName', y=['StockLevel','ReorderPoint'], barmode='group', title='Stock vs Reorder Point')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.header('Risk Register')
    risks = load_risks()
    st.dataframe(risks)
    st.markdown('### Risk Filters')
    lk = st.selectbox('Filter by Likelihood', options=['All'] + list(risks['Likelihood'].unique()))
    if lk != 'All':
        st.table(risks[risks['Likelihood']==lk])

st.markdown('---')
st.header('Weekly Alignment Gantt (Schedule)')
schedule = load_schedule()
# simple Gantt using plotly
schedule['StartDate'] = pd.to_datetime(schedule['StartDate'])
schedule['EndDate'] = pd.to_datetime(schedule['EndDate'])
fig2 = px.timeline(schedule, x_start='StartDate', x_end='EndDate', y='Team', color='Team', text='Task')
fig2.update_yaxes(autorange='reversed')
st.plotly_chart(fig2, use_container_width=True)

st.markdown('---')
st.header('ERP Workflow (Excel Template)')
st.markdown('Download and use the Excel template in `excel_tools/ERP_Workflow_Template.xlsx` to simulate Manager → Director approvals.')
