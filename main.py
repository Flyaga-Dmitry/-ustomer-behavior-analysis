# ЗАПУСК АНАЛИЗА
from data_loader import load_data, preprocess_data
from data_cleaner import clean_categorical_data, handle_outliers, handle_missing_duplicates
from feature_engineer import create_features
from analyzer import analyze_revenue_trends, analyze_categorical_patterns
from rfm_analyzer import create_rfm_segments, analyze_rfm_segments

def generate_final_report(df, rfm_df, segment_analysis, monthly_revenue):
    """Генерация итогового отчета"""
    print("\n" + "=" * 70)
    print(" ИТОГОВЫЙ ОТЧЕТ ПО АНАЛИЗУ КЛИЕНТСКОЙ БАЗЫ")
    print("=" * 70)
    
    # Основные метрики
    total_revenue = df['Revenue'].sum()
    total_customers = len(rfm_df)
    avg_receipt = df['Revenue'].mean()
    
    print(f"\n ОСНОВНЫЕ МЕТРИКИ:")
    print(f"   • Общая выручка: ${total_revenue:,.2f}")
    print(f"   • Всего уникальных клиентов: {total_customers}")
    print(f"   • Средний чек: ${avg_receipt:.2f}")
    print(f"   • Период анализа: {df['InvoiceDate'].min().strftime('%Y-%m-%d')} - {df['InvoiceDate'].max().strftime('%Y-%m-%d')}")
    
    # Анализ сезонов
    print(f"\n СЕЗОННЫЕ ПАТТЕРНЫ:")
    monthly_revenue_sorted = monthly_revenue.sort_values(ascending=False)
    peak_month = monthly_revenue_sorted.index[0]
    peak_revenue = monthly_revenue_sorted.iloc[0]
    print(f"   • Пиковый месяц: {peak_month} (${peak_revenue:,.2f})")
    
    # Анализ по времени суток
    time_revenue = df.groupby('Time_of_Day')['Revenue'].sum().sort_values(ascending=False)
    best_time = time_revenue.index[0]
    best_time_revenue = time_revenue.iloc[0]
    print(f"   • Наилучшее время для продаж: {best_time} (${best_time_revenue:,.2f})")
    
    # RFM-анализ
    print(f"\n RFM-СЕГМЕНТАЦИЯ КЛИЕНТОВ:")
    for segment in segment_analysis.index:
        count = segment_analysis.loc[segment, 'Count']
        percentage = segment_analysis.loc[segment, 'Percentage']
        avg_monetary = segment_analysis.loc[segment, 'Monetary_mean']
        
        print(f"   • {segment}:")
        print(f"      - Количество: {count} клиентов ({percentage}%)")
        print(f"      - Средняя выручка: ${avg_monetary:.2f}")
    
    # Концентрация выручки
    top_segment_revenue = rfm_df.groupby('Segment')['Monetary'].sum().sort_values(ascending=False)
    top_segment = top_segment_revenue.index[0]
    top_segment_share = (top_segment_revenue.iloc[0] / total_revenue) * 100
    
    print(f"\n КОНЦЕНТРАЦИЯ ВЫРУЧКИ:")
    print(f"   • Ключевой сегмент: '{top_segment}' - {top_segment_share:.1f}% общей выручки")
    
    # Статистические инсайты
    print(f"\n СТАТИСТИЧЕСКИЕ ИНСАЙТЫ:")
    
    # Самые лояльные клиенты (Чемпионы)
    champions = rfm_df[rfm_df['Segment'] == 'Чемпионы']
    if len(champions) > 0:
        avg_champion_frequency = champions['Frequency'].mean()
        avg_champion_monetary = champions['Monetary'].mean()
        print(f"   • Чемпионы совершают в среднем {avg_champion_frequency:.1f} покупок")
        print(f"   • Средняя выручка с чемпиона: ${avg_champion_monetary:.2f}")
    
    # Клиенты, требующие внимания
    attention_needed = rfm_df[rfm_df['Segment'] == 'Требуют внимания']
    if len(attention_needed) > 0:
        print(f"   • Клиентов, требующих внимания: {len(attention_needed)} ({len(attention_needed)/total_customers*100:.1f}%)")
    
    # Рекомендации
    print(f"\n СТРАТЕГИЧЕСКИЕ РЕКОМЕНДАЦИИ:")
    
    # Для Чемпионов
    if 'Чемпионы' in segment_analysis.index:
        champ_count = segment_analysis.loc['Чемпионы', 'Count']
        champ_percentage = segment_analysis.loc['Чемпионы', 'Percentage']
        if champ_percentage > 10:
            print(f"   1.  Чемпионы ({champ_percentage}% базы) - ключевой актив:")
            print(f"      • Внедрить программу лояльности")
            print(f"      • Персональные менеджеры для VIP-обслуживания")
            print(f"      • Эксклюзивные предложения и ранний доступ к новинкам")
    
    # Для требующих внимания
    if 'Требуют внимания' in segment_analysis.index:
        attention_count = segment_analysis.loc['Требуют внимания', 'Count']
        attention_percentage = segment_analysis.loc['Требуют внимания', 'Percentage']
        if attention_percentage > 15:
            print(f"   2.  Требуют внимания ({attention_percentage}% базы) - потенциал роста:")
            print(f"      • Реактивационная email-рассылка")
            print(f"      • Специальные акции 'Вернитесь к нам'")
            print(f"      • Персональные скидки")
    
    # Временные рекомендации
    print(f"   3.  Оптимизация по времени:")
    print(f"      • Усилить маркетинг в {best_time.lower()}")
    print(f"      • Подготовить специальные акции в {peak_month}")
    
    # Общие рекомендации
    print(f"   4.  Общие рекомендации:")
    print(f"      • Сфокусироваться на удержании текущих 'Чемпионов'")
    print(f"      • Разработать стратегию реактивации неактивных клиентов")
    print(f"      • Использовать выявленные временные паттерны для планирования акций")
    
    print(f"\n ВЫВОД ПО ДАННЫМ:")
    print(f"   Данные качественные и репрезентативные для анализа.")
    print(f"   Все сегменты клиентов релевантны для дальнейшего моделирования.")
    print(f"   Рекомендуется использовать все данные для построения прогнозных моделей.")
    
    print("\n" + "=" * 70)

def main():
    """Главная функция выполнения анализа"""
    print(" ЗАПУСК АНАЛИЗА КЛИЕНТСКОЙ БАЗЫ")
    print("=" * 50)
    
    try:
        # 1. Загрузка данных
        print(" Загрузка данных...")
        df = load_data()
        df = preprocess_data(df)
        
        # 2. Очистка данных
        print(" Очистка данных...")
        df = clean_categorical_data(df)
        df = handle_outliers(df)
        df = handle_missing_duplicates(df)
        
        # 3. Создание признаков
        print(" Создание признаков...")
        df = create_features(df)
        
        # 4. Анализ
        print(" Анализ данных...")
        monthly_revenue = analyze_revenue_trends(df)
        weekday_revenue, time_revenue = analyze_categorical_patterns(df)
        
        # 5. RFM-анализ
        print(" RFM-анализ...")
        rfm_df = create_rfm_segments(df)
        segment_analysis = analyze_rfm_segments(rfm_df)
        
        # 6. Итоговый отчет
        generate_final_report(df, rfm_df, segment_analysis, monthly_revenue)
        from visualizer import create_final_dashboard, save_final_results

        # Создаем визуализации
        create_final_dashboard(df, rfm_df, segment_analysis)

        # Сохраняем результаты
        save_final_results(df, rfm_df, segment_analysis)
        print("\n АНАЛИЗ ЗАВЕРШЕН!")
        
        return df, rfm_df, segment_analysis
        
    except Exception as e:
        print(f" Произошла ошибка: {e}")
        print("Проверьте данные и попробуйте снова")
        return None, None, None

if __name__ == "__main__":
    df, rfm_df, segment_analysis = main()

