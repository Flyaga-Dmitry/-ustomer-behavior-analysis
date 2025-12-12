# СОЗДАНИЕ НОВЫХ ПРИЗНАКОВ
from config import *

def create_features(df):
    """Создание новых признаков"""
    # Выручка
    df['Revenue'] = df['Quantity'] * df['UnitPrice']
    
    # Временные признаки
    df['Month'] = df['InvoiceDate'].dt.to_period('M')
    df['Weekday'] = df['InvoiceDate'].dt.day_name()
    df['Hour'] = df['InvoiceDate'].dt.hour
    
    # Время суток
    def get_time_of_day(hour):
        if 5 <= hour < 12: return 'Утро'
        elif 12 <= hour < 17: return 'День'
        elif 17 <= hour < 22: return 'Вечер'
        else: return 'Ночь'
    
    df['Time_of_Day'] = df['Hour'].apply(get_time_of_day)
    
    # Сезоны
    def get_season(month):
        if month in [12, 1, 2]: return 'Зима'
        elif month in [3, 4, 5]: return 'Весна'
        elif month in [6, 7, 8]: return 'Лето'
        else: return 'Осень'
    
    df['Season'] = df['InvoiceDate'].dt.month.apply(get_season)
    
    print("Признаки созданы. Общая выручка: ${:,.2f}".format(df['Revenue'].sum()))
    return df