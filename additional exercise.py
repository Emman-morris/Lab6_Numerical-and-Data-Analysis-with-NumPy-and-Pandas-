import pandas as pd
import numpy as np

# --- 1. STUDENT CONFIGURATION ---
STUDENT_NAME = "Emmanuel B. Morris"
STUDENT_ID = 4170  
last_three = int(str(STUDENT_ID)[-3:])

# Absolute file path for the dataset
file_path = r"C:\Users\emmans laptop\Documents\lab6_additional data sheet\Most Popular Programming Languages.csv"

try:
    # --- 2. DATA LOADING & PREPARATION ---
    df_raw = pd.read_csv(file_path) #
    df_raw['Month'] = pd.to_datetime(df_raw['Month']) #
    
    # Sort and Assign Languages
    languages = sorted(list(df_raw.columns[1:]))
    idx1 = last_three % len(languages)
    lang1 = languages[idx1] # Primary language
    lang2 = languages[(idx1 + 1) % len(languages)] # Secondary language for comparison

    # --- 3. GROWTH ANALYSIS & LIFECYCLE (PART 1 & 2) ---
    # Working with the primary assigned language
    data = df_raw[['Month', lang1]].copy()
    data.columns = ['Month', 'Popularity']

    # Growth Rate and Rolling Stats
    data['Growth_Rate'] = data['Popularity'].pct_change() * 100 
    data['Moving_Avg'] = data['Popularity'].rolling(window=6).mean() 
    data['Moving_STD'] = data['Popularity'].rolling(window=6).std() 

    # Central Tendencies for Classification
    avg_growth = data['Growth_Rate'].mean()
    std_growth = data['Growth_Rate'].std()

    # Lifecycle Classification Logic
    conditions = [
        (data['Growth_Rate'] > avg_growth),                               # Growth
        (data['Growth_Rate'].abs() <= 1),                                 # Maturity
        (data['Growth_Rate'] < 0) & (data['Growth_Rate'] < -std_growth),  # Decline
        (data['Growth_Rate'] > 0) & (data['Growth_Rate'] <= avg_growth)   # Introduction
    ]
    choices = ['Growth', 'Maturity', 'Decline', 'Introduction']
    data['Lifecycle_Phase'] = np.select(conditions, choices, default='Stable')

    # --- 4. COMPARATIVE ANALYSIS (PART 3) ---
    # Correlation
    correlation = np.corrcoef(df_raw[lang1], df_raw[lang2])[0, 1]
    
    # Dominance Ratio
    dominance_A = (df_raw[lang1] > df_raw[lang2]).sum()
    dominance_ratio = (dominance_A / len(df_raw)) * 100

    # --- 5. OUTPUT GENERATION ---
    print(f"--- LAB 6 ADDITIONAL EXERCISES ---")
    print(f"Student: {STUDENT_NAME} | ID: {STUDENT_ID}")
    print(f"Primary Language: {lang1} | Comparative Language: {lang2}\n")

    print("--- PART 1 & 2: DATA & LIFECYCLE TABLE (LATEST 5) ---")
    print(data.tail(5))

    print("\n--- PART 3: COMPARATIVE SUMMARY ---")
    print(f"Correlation ({lang1} vs {lang2}): {correlation:.4f}")
    print(f"Dominance Ratio ({lang1} > {lang2}): {dominance_ratio:.2f}%")
    
    print("\n--- GROWTH PHASE DISTRIBUTION ---")
    print(data['Lifecycle_Phase'].value_counts()) #

    # Key Performance Metrics
    initial_val = data['Popularity'].iloc[0]
    final_val = data['Popularity'].iloc[-1]
    total_growth = ((final_val - initial_val) / initial_val) * 100
    print(f"\nOverall Growth for {lang1}: {total_growth:.2f}%")

except FileNotFoundError:
    print(f"Error: The file was not found at {file_path}. Please check the directory.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")