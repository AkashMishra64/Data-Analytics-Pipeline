import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def generate_insights(df):
    # Automating data prep for Tableau Dashboards
    insights = df.groupby('category').agg({'revenue': 'sum', 'margin': 'mean'})
    insights.to_csv('tableau_prep_layer.csv')