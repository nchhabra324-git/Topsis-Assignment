# TOPSIS-Python

**Topsis-NamanChhabra-102317250** is a Python library for dealing with Multiple Criteria Decision Making (MCDM) problems by using the Technique for Order of Preference by Similarity to Ideal Solution (TOPSIS).

This package also provides a simple **Web Interface** using Streamlit to calculate TOPSIS scores and email the results.

## Installation

## Installation

Use the package manager [pip](https://pip.pypa.io/en/stable/) to install this package.

```bash
pip install Topsis-NamanChhabra-102317250
```

## Usage

1. Command Line Interface (CLI)
You can use this package directly from the terminal.

**Syntax:**

```bash
topsis <InputDataFile> <Weights> <Impacts> <ResultFileName>
```

**Example:**
```bash
topsis data.csv "1,1,1,1,1" "+,+,-,+,+" result.csv
```

2. Inside Python Code
You can import the function into your own Python scripts.

Note: In Python imports, use underscores _ instead of hyphens -.

```python
from Topsis_NamanChhabra_102317250.topsis import topsis

input_file = "data.csv"
weights = "1,1,1,1,1"
impacts = "+,+,-,+,+"
result_file = "output.csv"

topsis(input_file, weights, impacts, result_file)
```

3. Web Interface (Streamlit)
To use the graphical web interface provided with this project:

1. Install Streamlit:

```bash
pip install streamlit
```

2. Run the App:
Navigate to the folder containing app.py and run:

```bash
streamlit run app.py
```

3. Features:

1. Upload your CSV file directly.
2. Enter weights and impacts in input boxes.
3. View the Result Table on the web page.
4. Enter your Email ID to receive the result file automatically.
