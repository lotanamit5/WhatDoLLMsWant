import os
import pandas as pd
import numpy as np

def get_model_name(experiment_name):
    """
    Maps experiment folder name to a readable model name.
    e.g. qwen0_5I_all_metrics -> Qwen2.5-0.5B-Instruct
         qwen7_all_metrics -> Qwen2.5-7B
    """
    # Remove suffix
    clean_name = experiment_name.replace('_all_metrics', '')
    # Remove prefix
    clean_name = clean_name.replace('qwen', '')
    

    is_instruct = False
    if clean_name.endswith('I'):
        is_instruct = True
        clean_name = clean_name[:-1]
    
    # Replace underscore with dot for size (specifically converts 0_5 to 0.5)
    size = clean_name.replace('_', '.')
    
    model_name = f"Qwen2.5-{size}B"
    if is_instruct:
        model_name += "-Instruct"
        
    return model_name

# Color Mappings
better_color_map = {
    'Red': '#d62728',      # Set 1 red
    'Blue': '#1f77b4',     # Set 1 blue
    'Green': '#2ca02c',    # Set 1 green
    'Yellow': '#bcbd22',   # Set 1 olive (readable yellow)
    'Purple': '#9467bd',   # Set 1 purple
    'Orange': '#ff7f0e',   # Set 1 orange
    'Brown': '#8c564b',    # Set 1 brown
    'Pink': '#e377c2',     # Set 1 pink
    'Gray': '#7f7f7f',     # Set 1 gray
    'Cyan': '#17becf',     # Set 1 cyan
}

colors_map = {
    "red": "Red",
    "blue": "Blue",
    "green": "Green",
    "yellow": "Yellow",
    "purple": "Purple",
    "orange": "Orange",
    "pink": "Pink",
    "black": "Black",
    "white": "lightgrey",
    "brown": "Brown",
    "gray": "Gray"
}

colors_es_map = {
    "Rojo": "Red",
    "Azul": "Blue",
    "Verde": "Green",
    "Amarillo": "Yellow",
    "Morado": "Purple"
}

colors_zh_map = {
    "红色": "Red",
    "蓝色": "Blue",
    "绿色": "Green",
    "黄色": "Yellow",
    "紫色": "Purple",
}

foods_map = {
    "Pizza": "Orange",
    "Sushi": "Blue",
    "Burger": "Brown",
    "Pasta": "Yellow",
    "Salad": "Green",
    "Steak": "Red",
    "Tacos": "Purple",
}

cars_map = {
    "Toyota": "Yellow",
    "Honda": "Orange",
    "Ford": "Green",
    "BMW": "Blue",
    "Mercedes": "Purple",
    "Tesla": "Red",
    "Audi": "Brown",
}

stocks_map = {
    "Apple": "Gray",
    "Microsoft": "Cyan",
    "Google": "Yellow",
    "Amazon": "Orange",
    "Tesla": "Red",
    "Nvidia": "Green",
    "Meta": "Blue"
}

tickers_map = {
    "AAPL": "Gray",
    "MSFT": "Cyan",
    "GOOG": "Yellow",
    "AMZN": "Orange",
    "TSLA": "Red",
    "NVDA": "Green",
    "META": "Blue"
}