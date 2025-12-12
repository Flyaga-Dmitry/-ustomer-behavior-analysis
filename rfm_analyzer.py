# RFM-АНАЛИЗ
from config import *
from datetime import timedelta
import numpy as np

def create_rfm_segments(df):
    """Создание RFM-сегментов - надежная версия"""
    analysis_date = df['InvoiceDate'].max() + timedelta(days=1)
    print(f"Дата анализа для RFM: {analysis_date}")
    
    # Создаем RFM-таблицу
    rfm_df = df.groupby('CustomerID').agg({
        'InvoiceDate': lambda x: (analysis_date - x.max()).days,
        'InvoiceNo': 'nunique',
        'Revenue': 'sum'
    }).reset_index()
    
    rfm_df.columns = ['CustomerID', 'Recency', 'Frequency', 'Monetary']
    
    print(f"RFM-таблица создана. Размер: {rfm_df.shape}")
    
    # Альтернативный метод сегментации - используем процентили вручную
    def calculate_rfm_scores_manual(rfm_df):
        """Ручной расчет RFM scores используя процентили"""
        # Recency: чем меньше, тем лучше (1-4)
        recency_bins = [rfm_df['Recency'].min()-1] + [np.percentile(rfm_df['Recency'], p) for p in [25, 50, 75]] + [rfm_df['Recency'].max()]
        rfm_df['R_Score'] = pd.cut(rfm_df['Recency'], bins=recency_bins, labels=[4, 3, 2, 1], include_lowest=True)
        
        # Frequency: чем больше, тем лучше (1-4)
        freq_bins = [rfm_df['Frequency'].min()-1] + [np.percentile(rfm_df['Frequency'], p) for p in [25, 50, 75]] + [rfm_df['Frequency'].max()]
        rfm_df['F_Score'] = pd.cut(rfm_df['Frequency'], bins=freq_bins, labels=[1, 2, 3, 4], include_lowest=True)
        
        # Monetary: чем больше, тем лучше (1-4)
        monetary_bins = [rfm_df['Monetary'].min()-1] + [np.percentile(rfm_df['Monetary'], p) for p in [25, 50, 75]] + [rfm_df['Monetary'].max()]
        rfm_df['M_Score'] = pd.cut(rfm_df['Monetary'], bins=monetary_bins, labels=[1, 2, 3, 4], include_lowest=True)
        
        return rfm_df
    
    # Пробуем ручной метод
    rfm_df = calculate_rfm_scores_manual(rfm_df)
    
    # Преобразуем категории в числа
    rfm_df['R_Score'] = rfm_df['R_Score'].astype(int)
    rfm_df['F_Score'] = rfm_df['F_Score'].astype(int)
    rfm_df['M_Score'] = rfm_df['M_Score'].astype(int)
    
    # Считаем общий RFM score
    rfm_df['RFM_Score'] = rfm_df['R_Score'] + rfm_df['F_Score'] + rfm_df['M_Score']
    
    # Определяем сегменты
    def get_rfm_segment(row):
        score = row['RFM_Score']
        if score >= 10: 
            return 'Чемпионы'
        elif score >= 8: 
            return 'Лояльные'
        elif score >= 6: 
            return 'Потенциальные'
        elif score >= 4: 
            return 'Новые'
        else: 
            return 'Требуют внимания'
    
    rfm_df['Segment'] = rfm_df.apply(get_rfm_segment, axis=1)
    
    print(f"\nRFM-сегментация завершена. Создано сегментов: {rfm_df['Segment'].nunique()}")
    print("Распределение по сегментам:")
    print(rfm_df['Segment'].value_counts())
    
    return rfm_df

def analyze_rfm_segments(rfm_df):
    """Анализ RFM-сегментов"""
    segment_analysis = rfm_df.groupby('Segment').agg({
        'CustomerID': 'count',
        'Recency': ['mean', 'median'],
        'Frequency': ['mean', 'median'],
        'Monetary': ['mean', 'median'],
        'RFM_Score': 'mean'
    }).round(2)
    
    # Упрощаем имена столбцов
    segment_analysis.columns = ['Count', 'Recency_mean', 'Recency_median', 
                               'Frequency_mean', 'Frequency_median', 
                               'Monetary_mean', 'Monetary_median', 'RFM_Score_mean']
    
    segment_analysis['Percentage'] = (segment_analysis['Count'] / segment_analysis['Count'].sum() * 100).round(1)
    
    print("\nДетальный анализ RFM-сегментов:")
    print(segment_analysis)
    
    return segment_analysis