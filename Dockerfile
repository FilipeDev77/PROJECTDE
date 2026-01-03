FROM eclipse-temurin:17-jdk-jammy

# Installer Python et pip
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    git \
    && rm -rf /var/lib/apt/lists/*

# Installer PySpark, dbt-duckdb et les dépendances
RUN pip install \
    pyspark==3.5.0 \
    dbt-duckdb==1.7.0 \
    duckdb==0.9.0 \
    pyarrow==14.0.0

# Définir le répertoire de travail
WORKDIR /app

# Copier toute la structure du projet
COPY . .

# Créer les répertoires de sortie
RUN mkdir -p data/data_silver logs target

# Script d'exécution : Spark puis dbt puis export
CMD ["/bin/bash", "-c", "python3 spark_app/main.py && cd dbt_project && dbt debug && dbt run && dbt docs generate && cd .. && python3 export_gold.py"]
