import streamlit as st
import pandas as pd
from pyspark.sql import SparkSession
from pyspark.ml.classification import RandomForestClassificationModel
from pyspark.ml.feature import VectorAssembler
st.title("Wildfire Classification App")
st.write("Enter the geographical and thermal metrics to predict the fire type.")

@st.cache_resource
def load_spark_model():
    spark = SparkSession.builder \
        .appName("WildfireStreamlitInference") \
        .master("local[*]") \
        .getOrCreate()
    
    model_path = "./rf"
    
    model = RandomForestClassificationModel.load(model_path)
    return spark, model

spark, model = load_spark_model()

col1, col2 = st.columns(2)

with col1:
    latitude = st.number_input("Latitude", value=30.0, format="%.4f")
    longitude = st.number_input("Longitude", value=31.0, format="%.4f")
    bright_ti4 = st.number_input("Brightness TI4", value=300.0, format="%.2f")

with col2:
    bright_ti5 = st.number_input("Brightness TI5", value=290.0, format="%.2f")
    frp = st.number_input("Fire Radiative Power (FRP)", value=50.0, format="%.2f")

if st.button("Run Prediction"):

    pdf = pd.DataFrame({
        'latitude': [float(latitude)],
        'longitude': [float(longitude)],
        'bright_ti4': [float(bright_ti4)],
        'bright_ti5': [float(bright_ti5)],
        'frp': [float(frp)]
    })
    
    sdf = spark.createDataFrame(pdf)
    
    assembler = VectorAssembler(
        inputCols=['latitude', 'longitude', 'bright_ti4', 'bright_ti5', 'frp'],
        outputCol='features'
    )
    
    sdf_assembled = assembler.transform(sdf)
    
    predictions = model.transform(sdf_assembled)
    
    result = int(predictions.select("prediction").collect()[0]["prediction"])
    
    class_labels = {
        0: "Vegetation Fire (Wildfire / Biomass)",
        1: "Active Volcano",
        2: "Static Land Source (Industrial / Gas Flare)",
        3: "Other / Offshore Anomaly"
    }
    
    label_text = class_labels.get(result, f"Unknown Class {result}")
    
    st.success(f"Prediction Result: **Class {result} — {label_text}**")