# ЗАГРУЗКА ДАННЫХ
from config import *

def load_data():
    """Загрузка и первичная обработка данных"""
    df = pd.read_csv(DATA_FILE, encoding=ENCODING)
    print("Данные загружены. Размер:", df.shape)
    return df

def preprocess_data(df):
    """Предобработка данных"""
    # Преобразование типов
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df['CustomerID'] = df['CustomerID'].astype(str)
    df['StockCode'] = df['StockCode'].astype('category')
    df['Description'] = df['Description'].astype('category')
    df['Country'] = df['Country'].astype('category')
    
    return df