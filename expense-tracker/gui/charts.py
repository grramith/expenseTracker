from PyQt6.QtWidgets import QWidget, QVBoxLayout
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from db.database import get_expenses
import datetime
import collections

class ChartsWindow(QWidget):
    def __init__(self, budget=1000):  # default £1000 monthly budget
        super().__init__()
        self.setWindowTitle("Expense Analytics")
        self.resize(900, 600)

        layout = QVBoxLayout()
        self.setLayout(layout)

        self.figure = Figure(figsize=(10, 6))
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)

        self.budget = budget
        self.plot_charts()

    def plot_charts(self):
        expenses = get_expenses()
        if not expenses:
            return

        # Extract relevant fields
        dates = [datetime.datetime.strptime(exp[2], "%Y-%m-%d") for exp in expenses]
        categories = [exp[4] for exp in expenses]
        amounts = [exp[5] for exp in expenses]

        # Category totals
# Category totals (make sure values are positive for pie chart)
        category_totals = collections.defaultdict(float)
        for cat, amt in zip(categories, amounts):
            category_totals[cat] += abs(amt)


        # Monthly totals calculation
        monthly_totals = collections.defaultdict(float)
        for date, amt in zip(dates, amounts):
            ym = date.strftime("%Y-%m")
            monthly_totals[ym] += amt

        # Budget tracking (this month only)
        today = datetime.date.today()
        month_key = today.strftime("%Y-%m")
        daily_spend = collections.defaultdict(float)
        for date, amt in zip(dates, amounts):
            if date.strftime("%Y-%m") == month_key:
                daily_spend[date.day] += amt

        days = sorted(daily_spend.keys())
        cumulative_spend = []
        total = 0
        for d in days:
            total += daily_spend[d]
            cumulative_spend.append(total)

        # Plot
        self.figure.clear()
        ax1 = self.figure.add_subplot(131)
        ax2 = self.figure.add_subplot(132)
        ax3 = self.figure.add_subplot(133)

        # Pie chart (category breakdown)
        ax1.pie(category_totals.values(), labels=category_totals.keys(), autopct='%1.1f%%')
        ax1.set_title("By Category")

        # Bar chart (monthly totals)
        ax2.bar(monthly_totals.keys(), monthly_totals.values())
        ax2.set_title("Monthly Totals")
        ax2.tick_params(axis='x', rotation=45)

        # Line chart (budget tracking)
        if days:
            ax3.plot(days, cumulative_spend, label="Cumulative Spend")
            ax3.axhline(y=self.budget, color="red", linestyle="--", label=f"Budget £{self.budget}")
            ax3.set_title(f"Budget Tracking ({month_key})")
            ax3.set_xlabel("Day of Month")
            ax3.set_ylabel("£ Spent")
            ax3.legend()

        self.canvas.draw()
