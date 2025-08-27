import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns
# ******************************************************** Check Missing
def check_missing(df):
    missing = df.isna().sum() # all columns

    missing = missing[missing > 0] # select only when there is missing value
    
    # *************** Make DataFrame
    missing_df = pd.DataFrame(missing, columns=["num_missing#"]).reset_index(names="feature")
    missing_df
    # add another Column that Calculate Percentage missing in the Whole Column
    missing_df["missing%"] = np.round(missing_df["num_missing#"] / len(df) * 100)
    return missing_df

# ******************************************************** Numerical Features Visualization

def num_cols_histogram_distribution(df, num_cols, figsize=(10,5), ncols = 3):
    """
    # num_cols ---> Numerical Coloumn
    # ncols ---> number of columns you want in the plot
    """
    plt.figure(figsize=figsize)

    nrows = int(np.ceil(len(num_cols) / ncols))  # ceil return float 
    
    for i , col in enumerate(num_cols):
        plt.subplot(nrows , ncols, i+1)
        sns.histplot(data=df , x=col, kde=True)
        col = col.replace("_" , " ").title()
        plt.title(f"Distribution of {col}")
        plt.xlabel("")
        plt.ylabel("")
        plt.xticks(rotation=45)

    plt.suptitle("Numerical Distributions")
    plt.tight_layout()
    plt.show()



def num_cols_boxplot_distribution(df , num_cols , figsize=(10,5) , ncols = 3):
    plt.figure(figsize=figsize)
    nrows = int(np.ceil(len(num_cols) / ncols))
    
    for i , col in enumerate(num_cols):
        plt.subplot(nrows , ncols , i + 1)
        sns.boxplot(data=df[col])
        col = col.replace("_" , " ").title()
        plt.title(f"Box Plot of {col}")
        plt.ylabel("")
        

    plt.tight_layout(pad=3)
    plt.show()


# ******************************************************** Categorical Features Visualization

def cat_cols_countplot_distribution(df, cat_cols, figsize=(10,5), ncols = 3):
    """
    # cat_cols ---> Categorical Coloumn
    # ncols ---> number of columns you want in the plot
    """
    plt.figure(figsize=figsize)

    nrows = int(np.ceil(len(cat_cols) / ncols))
    
    for i , col in enumerate(cat_cols):
        plt.subplot(nrows , ncols, i+1)
        sns.countplot(data=df , x=col)
        col = col.replace("_" , " ").title()
        plt.title(f"Distribution of {col}")
        plt.xlabel("")
        plt.xticks(rotation=45)

    plt.suptitle("Categorical Distributions")
    plt.tight_layout()
    plt.show()



# pie chart should be a numerical column

def cat_cols_pie_distribution(df , cat_cols , figsize=(10,5) , ncols = 3):
    plt.figure(figsize=figsize)
    nrows = int(np.ceil(len(cat_cols) / ncols))
    
    for i , col in enumerate(cat_cols):
        plt.subplot(nrows , ncols , i + 1)
        
        counts = df[col].value_counts()
        labels = counts.index # index here is the name of count
        
        plt.pie(x=counts , labels=labels, autopct="%1.1f%%")
        col = col.replace("_" , " ").title()
        plt.title(f"Pie Char {col}")
        
        

    plt.tight_layout(pad=3)
    plt.show()
    