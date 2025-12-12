# config.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
from scipy import stats
import warnings

warnings.filterwarnings('ignore')

# Настройки для всего проекта
plt.rcParams['figure.figsize'] = (12, 6)
sns.set_style('whitegrid')

# Константы проекта
DATA_FILE = 'ecommerce-data.csv'
ENCODING = 'latin1'