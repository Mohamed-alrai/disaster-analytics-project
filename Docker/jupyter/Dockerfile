FROM jupyter/base-notebook:python-3.10

ARG PYSPARK_VERSION=3.3.0

USER root

# تثبيت جافا وباقي الأدوات المطلوبة للنظام
RUN apt-get update && \
    apt-get install -y --no-install-recommends openjdk-11-jre-headless procps && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# ضبط متغيرات البيئة للجافا
ENV JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64
ENV PATH="$JAVA_HOME/bin:$PATH"

# الرجوع لمستخدم الـ jovyan وتثبيت حزم بايثون مع تحديد مجلد مؤقت للكاش
USER ${NB_UID}
ENV PIP_CACHE_DIR=/tmp/pip-cache

RUN pip install --no-cache-dir --default-timeout=1000 --retries 5 \
    pyspark==${PYSPARK_VERSION} \
    kafka-python==2.0.2 \
    hdfs==2.7.3 \
    pandas \
    matplotlib