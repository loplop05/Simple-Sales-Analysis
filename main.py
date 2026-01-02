import pandas as pd
import matplotlib.pyplot as plt

# Class for loading and analyzing sales data
class SalesData:
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    def load_and_clean_data(self):
        """
        Loads the CSV file and fills missing values in the 'Sales' column with 0.
        """
        self.df = pd.read_csv(self.file_path)
        self.df['Sales'] = self.df['Sales'].fillna(0)

    def total_sales(self):
        """
        Returns the total sales amount.
        """
        if self.df is not None:
            return self.df['Sales'].sum()
        return 0

    def average_sales(self):
        """
        Returns the average sales amount.
        """
        if self.df is not None:
            return self.df['Sales'].mean()
        return 0

    def get_sales_trend(self):
        """
        Returns the dataset sorted by date to view sales trends over time.
        """
        if self.df is not None:
            return self.df.sort_values(by='Date')
        return pd.DataFrame()

class SalesPlot:
    def __init__(self, sales_data):
        self.sales_data = sales_data

    def plot_trend(self):
        """
        Plots the sales trend over time using a line chart.
        """
        trend_df = self.sales_data.get_sales_trend()
        if not trend_df.empty:
            plt.figure(figsize=(10, 5))
            plt.plot(trend_df['Date'], trend_df['Sales'], marker='o')
            plt.title('Sales Trend Over Time')
            plt.xlabel('Date')
            plt.ylabel('Sales Amount')
            plt.xticks(rotation=45)
            plt.grid(True)
            plt.tight_layout()
            plt.show()


if __name__ == "__main__":
    file_path = "sales_data.csv"

    sales = SalesData(file_path)
    sales.load_and_clean_data()

    print("Total Sales:", sales.total_sales())
    print("Average Sales:", sales.average_sales())

    chart = SalesPlot(sales)
    chart.plot_trend()
