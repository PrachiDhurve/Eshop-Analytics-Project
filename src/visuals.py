# src/visuals.py
import matplotlib.pyplot as plt

def bar_plot(df, x_col, y_col, title="", xlabel="", ylabel="", rotate_x=45):
    plt.figure(figsize=(8,5))
    plt.bar(df[x_col], df[y_col])
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=rotate_x)
    plt.tight_layout()
    plt.show()
