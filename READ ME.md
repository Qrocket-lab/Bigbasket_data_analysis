# BigBasket E-Commerce Data Analysis

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-orange)
![PowerBI](https://img.shields.io/badge/PowerBI-Visualization-yellow)

Comprehensive analysis of BigBasket e-commerce data including data preprocessing, exploratory data analysis, and business insights.

## Project Overview

This project analyzes BigBasket's product catalog to uncover insights about pricing, discounts, ratings, and category performance. The analysis includes:

- **Data Preprocessing**: Cleaning and feature engineering
- **Exploratory Data Analysis**: Univariate and bivariate analysis
- **Business Insights**: Product strategy recommendations
- **Visualizations**: Interactive plots and Power BI dashboard

## Dataset

- **Source**: [Kaggle - BigBasket Products Dataset](https://www.kaggle.com/datasets/surajshende1710/bigbasket-products-dataset)
- **Original Size**: 27,555 products
- **Features**: Product details, categories, prices, ratings, discounts

## GitHub Repository Structure

```
bigbasket-data-analysis/
├── data/
|   ├── bigbasket.py
│   └── bigbasket_cleaned.csv 
├── scripts/
│   ├── data_preprocessing.py
│   └── eda_analysis.py
├── docs/
│   ├── EDA_1.png
│   ├── EDA_2.png
│   ├── EDA_3.png
│   ├── EDA_4.png
│   ├── EDA_5.png
│   └── Main_Dashboard.png
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/bigbasket-data-analysis.git
cd bigbasket-data-analysis
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Data Preprocessing
```bash
python scripts/data_preprocessing.py
```

### Exploratory Data Analysis
```bash
python scripts/eda_analysis.py
```

### Jupyter Notebooks
```bash
jupyter notebook notebooks/
```

## Key Findings

### Price Distribution
- Most products are priced under ₹1000
- Sale prices show a right-skewed distribution
- Market prices have higher variance

### Rating Analysis
- Average rating: 3.99/5.0
- Ratings are generally high (4.0+)
- Few products have very low ratings

### Category Insights
- **Beauty & Hygiene**: Largest category (7,867 products)
- **Kitchen, Garden & Pets**: Highest average discounts (22.2%)
- **Top Categories**: Beauty, Gourmet Food, Kitchen & Pets

### Discount Strategy
- Average discount: 11.82%
- Negative correlation between discount percentage and rating
- High discounts don't necessarily lead to better ratings

## 📊 Visualizations

### Power BI Dashboard
![Main Dashboard](docs/images/Main_Dashboard.png)

### EDA Plots
- Distribution of Sale Price and Market Price
- Product Rating Distribution
- Top Categories and Brands
- Rating vs Discount Analysis

## Project Structure

```
bigbasket-data-analysis/
├── data/           # Processed data files
├── notebooks/      # Jupyter notebooks for analysis
├── scripts/        # Python scripts for automation
├── docs/           # Documentation and images
└── requirements.txt
```

## Business Applications

1. **Pricing Strategy**: Optimize sale and market prices
2. **Discount Planning**: Balance discounts with product ratings
3. **Category Management**: Focus on high-performing categories
4. **Inventory Planning**: Stock optimization based on category performance

## Contributing

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- BigBasket for the dataset
- Kaggle community
- Power BI for visualization capabilities
```
