import matplotlib.pyplot as plt

def plot_histograma(df, coluna):
    df[coluna].hist()
    plt.show()
