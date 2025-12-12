# СТАТИСТИЧЕСКИЙ АНАЛИЗ
from config import *

def analyze_revenue_trends(df):
    """Анализ динамики выручки"""
    monthly_revenue = df.groupby('Month')['Revenue'].sum()
    
    plt.figure(figsize=(14, 6))
    monthly_revenue.plot(kind='line', marker='o', color='steelblue')
    plt.title('Динамика выручки по месяцам', fontsize=14)
    plt.ylabel('Выручка ($)')
    plt.xlabel('Месяц')
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    
    return monthly_revenue

def analyze_categorical_patterns(df):
    """Анализ по категориям"""
    fig, axes = plt.subplots(1, 2, figsize=(15, 5))
    
    # Дни недели
    weekday_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    df['Weekday'] = pd.Categorical(df['Weekday'], categories=weekday_order, ordered=True)
    weekday_revenue = df.groupby('Weekday')['Revenue'].sum()
    weekday_revenue.plot(kind='bar', ax=axes[0], color='lightcoral')
    axes[0].set_title('Выручка по дням недели')
    axes[0].set_ylabel('Выручка ($)')
    
    # Время суток
    time_revenue = df.groupby('Time_of_Day')['Revenue'].sum()
    time_revenue.plot(kind='bar', ax=axes[1], color='mediumseagreen')
    axes[1].set_title('Выручка по времени суток')
    axes[1].set_ylabel('Выручка ($)')
    
    plt.tight_layout()
    plt.show()
    
    return weekday_revenue, time_revenue