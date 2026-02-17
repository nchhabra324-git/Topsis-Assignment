import sys
import pandas as pd
import numpy as np

def topsis(inputFileName, weights, impacts, resultFileName):
    try:
        try:
            df = pd.read_csv(inputFileName)
        except FileNotFoundError:
            print("Error: File not found.")
            return

        if len(df.columns) < 3:
            print("Error: Input file must contain three or more columns.")
            return

        data = df.iloc[:, 1:].values

        if not np.issubdtype(data.dtype, np.number):
            print("Error: Columns from 2nd to last must contain numeric values only.")
            return

        weight_list = [float(w) for w in weights.split(',')]
        impact_list = impacts.split(',')

        if len(weight_list) != len(impact_list) or len(weight_list) != data.shape[1]:
            print("Error: Number of weights, impacts, and columns must be the same.")
            return

        if not all(i in ['+', '-'] for i in impact_list):
            print("Error: Impacts must be either +ve or -ve.")
            return

        rss = np.sqrt(np.sum(data**2, axis=0))
        normalized_data = data / rss

        weighted_data = normalized_data * weight_list

        ideal_best = []
        ideal_worst = []

        for i in range(len(impact_list)):
            if impact_list[i] == '+':
                ideal_best.append(np.max(weighted_data[:, i]))
                ideal_worst.append(np.min(weighted_data[:, i]))
            else:
                ideal_best.append(np.min(weighted_data[:, i]))
                ideal_worst.append(np.max(weighted_data[:, i]))

        s_plus = np.sqrt(np.sum((weighted_data - ideal_best)**2, axis=1))
        s_minus = np.sqrt(np.sum((weighted_data - ideal_worst)**2, axis=1))

        performance_score = s_minus / (s_plus + s_minus)

        df['Topsis Score'] = performance_score
        df['Rank'] = df['Topsis Score'].rank(ascending=False).astype(int)

        df.to_csv(resultFileName, index=False)
        print(f"Success! Result saved to {resultFileName}")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 5:
        print("Error: Wrong number of inputs.")
        print("Usage: python <program.py> <InputDataFile> <Weights> <Impacts> <OutputResultFileName>")
        print('Example: python topsis.py data.csv "1,1,1,2" "+,+,-,+" result.csv')
    else:
        topsis(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])