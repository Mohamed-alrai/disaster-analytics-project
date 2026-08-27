FROM python:3.9-slim

# Install Java (required for PySpark)
RUN apt-get update && apt-get install -y default-jre-headless && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Streamlit and PySpark
RUN pip install --no-cache-dir streamlit pandas pyspark

COPY . /app

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0"]