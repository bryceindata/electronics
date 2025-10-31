
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / 'data'

def load_inventory():
    return pd.read_csv(BASE / 'inventory_data.csv')

def load_risks():
    return pd.read_csv(BASE / 'risk_register.csv')

def load_schedule():
    return pd.read_excel(BASE / 'production_schedule.xlsx')
