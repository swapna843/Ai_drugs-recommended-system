import pandas as pd

try:
    df = pd.read_excel('Drug_Recommendations_Dataset (1).xlsx')
    print('Dataset shape:', df.shape)
    print('Columns:', list(df.columns))
    print('First few rows:')
    print(df.head(2).to_string())
except Exception as e:
    print('Error:', e)
