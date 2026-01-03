from pyspark.sql import SparkSession
import os
import sys

# Chemins relatifs
raw_path = "data/data_raw/weather.csv"
silver_path = "data/data_silver/weather.parquet"

# Configuration PySpark pour Windows
spark = SparkSession.builder \
    .appName("WeatherETL") \
    .master("local") \
    .config("spark.driver.host", "127.0.0.1") \
    .config("spark.driver.bindAddress", "127.0.0.1") \
    .config("spark.sql.shuffle.partitions", "1") \
    .config("spark.driver.memory", "1g") \
    .config("spark.sql.session.timeZone", "UTC") \
    .getOrCreate()

try:
    # Lire CSV avec PySpark
    print(f"Lecture de {raw_path}...")
    spark_df = spark.read.option("header", "true").option("inferSchema", "true").csv(raw_path)
    
    print(f"Nombre de lignes : {spark_df.count()}")
    print(f"Colonnes : {spark_df.columns}")
    spark_df.show(5)
    
    # Transformation : supprimer les lignes avec valeurs manquantes
    df_transformed = spark_df.dropna()
    print(f"Nombre de lignes apres nettoyage : {df_transformed.count()}")
    
    # Creer dossier de sortie
    os.makedirs("data/data_silver", exist_ok=True)
    
    # Ecrire en Parquet avec PySpark
    print(f"Ecriture dans {silver_path}")
    df_transformed.write.mode("overwrite").parquet(silver_path)
    
    print("[OK] Job termine avec succes !")
    
    # Verifier que le fichier existe
    print(f"Fichier cree : {os.path.exists(silver_path)}")
    
except Exception as e:
    print(f"[ERROR] Erreur : {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
finally:
    spark.stop()


