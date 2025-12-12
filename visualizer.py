# visualizer.py
from config import *

def create_final_dashboard(df, rfm_df, segment_analysis):
    """Создание итоговой дашборда визуализаций"""
    
    # 1. RFM сегменты - круговая диаграмма
    plt.figure(figsize=(15, 10))
    
    plt.subplot(2, 2, 1)
    segment_counts = rfm_df['Segment'].value_counts()
    colors = ['#2E8B57', '#3CB371', '#90EE90', '#F0E68C', '#FFA07A']  # зеленые для хороших, желтые/оранжевые для проблемных
    plt.pie(segment_counts.values, labels=segment_counts.index, autopct='%1.1f%%', colors=colors)
    plt.title('Распределение клиентов по RFM-сегментам')
    
    # 2. Выручка по сегментам
    plt.subplot(2, 2, 2)
    segment_revenue = rfm_df.groupby('Segment')['Monetary'].sum().sort_values(ascending=False)
    plt.bar(segment_revenue.index, segment_revenue.values, color=colors[:len(segment_revenue)])
    plt.title('Общая выручка по сегментам')
    plt.ylabel('Выручка ($)')
    plt.xticks(rotation=45)
    
    # 3. Динамика выручки по месяцам
    plt.subplot(2, 2, 3)
    monthly_revenue = df.groupby('Month')['Revenue'].sum()
    plt.plot(monthly_revenue.index.astype(str), monthly_revenue.values, marker='o', linewidth=2)
    plt.title('Динамика выручки по месяцам')
    plt.ylabel('Выручка ($)')
    plt.xticks(rotation=45)
    
    # 4. Средние показатели по сегментам
    plt.subplot(2, 2, 4)
    segments = segment_analysis.index
    frequency_means = [segment_analysis.loc[seg, 'Frequency_mean'] for seg in segments]
    monetary_means = [segment_analysis.loc[seg, 'Monetary_mean'] for seg in segments]
    
    x = np.arange(len(segments))
    width = 0.35
    
    plt.bar(x - width/2, frequency_means, width, label='Средняя частота', alpha=0.8)
    plt.bar(x + width/2, monetary_means, width, label='Средняя выручка ($)', alpha=0.8)
    
    plt.xlabel('Сегменты')
    plt.title('Средние показатели по сегментам')
    plt.xticks(x, segments, rotation=45)
    plt.legend()
    
    plt.tight_layout()
    plt.show()
    
    # 5. Дополнительная визуализация - матрица RFM
    print("\n RFM-МАТРИЦА (топ-5 клиентов в каждом сегменте):")
    for segment in ['Чемпионы', 'Лояльные', 'Потенциальные', 'Новые', 'Требуют внимания']:
        if segment in rfm_df['Segment'].values:
            segment_data = rfm_df[rfm_df['Segment'] == segment].nlargest(5, 'Monetary')[['CustomerID', 'Recency', 'Frequency', 'Monetary']]
            print(f"\n{segment}:")
            print(segment_data.to_string(index=False))

def save_final_results(df, rfm_df, segment_analysis):
    """Сохранение итоговых результатов в файлы"""
    
    # Сохраняем обработанные данные
    df.to_csv('processed_data.csv', index=False)
    rfm_df.to_csv('rfm_analysis.csv', index=False)
    segment_analysis.to_csv('segment_analysis.csv')
    
    # Сохраняем сводный отчет
    with open('final_report.txt', 'w', encoding='utf-8') as f:
        f.write("ИТОГОВЫЙ ОТЧЕТ ПО АНАЛИЗУ КЛИЕНТСКОЙ БАЗЫ\n")
        f.write("=" * 50 + "\n")
        f.write(f"Общая выручка: ${df['Revenue'].sum():,.2f}\n")
        f.write(f"Всего клиентов: {len(rfm_df)}\n")
        f.write(f"Средний чек: ${df['Revenue'].mean():.2f}\n\n")
        
        f.write("РАСПРЕДЕЛЕНИЕ ПО СЕГМЕНТАМ:\n")
        for segment in segment_analysis.index:
            count = segment_analysis.loc[segment, 'Count']
            percentage = segment_analysis.loc[segment, 'Percentage']
            f.write(f"{segment}: {count} клиентов ({percentage}%)\n")
    
    print(" Результаты сохранены в файлы:")
    print("   - processed_data.csv (обработанные данные)")
    print("   - rfm_analysis.csv (RFM-анализ)")
    print("   - segment_analysis.csv (анализ сегментов)")
    print("   - final_report.txt (итоговый отчет)")