# ОЧИСТКА ДАННЫХ
from config import *

def clean_categorical_data(df):
    """Очистка категориальных данных"""
    df['Country'] = df['Country'].str.title()
    country_counts = df['Country'].value_counts()
    rare_countries = country_counts[country_counts < 100].index
    df['Country'] = df['Country'].replace(rare_countries, 'Other')
    return df

def handle_outliers(df):
    """Обработка выбросов"""
    print("До обработки выбросов:", df.shape)
    
    # Удаляем отрицательные Quantity
    df = df[df['Quantity'] > 0]
    
    # Обрабатываем выбросы в UnitPrice
    Q1 = df['UnitPrice'].quantile(0.25)
    Q3 = df['UnitPrice'].quantile(0.75)
    IQR = Q3 - Q1
    upper_bound = Q3 + 1.5 * IQR
    df = df[df['UnitPrice'] <= upper_bound]
    
    print("После обработки выбросов:", df.shape)
    return df

def handle_missing_duplicates(df):
    """Обработка пропусков и дубликатов"""
    # Заполняем пропуски
    df['Description'].fillna(df['Description'].mode()[0], inplace=True)
    df = df.dropna(subset=['CustomerID'])
    
    # Удаляем дубликаты
    initial_rows = len(df)
    df = df.drop_duplicates()
    final_rows = len(df)
    
    print(f"Удалено дубликатов: {initial_rows - final_rows}")
    return df