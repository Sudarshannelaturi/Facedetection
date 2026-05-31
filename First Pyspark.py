import os
import sys
import faulthandler
import pyspark
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

faulthandler.enable()

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

print("PySpark version:", pyspark.__version__)
print("Python executable:", sys.executable)
print("hello world")

spark = (
    SparkSession.builder
    .appName("Basic")
    .master("local[*]")
    .config("spark.pyspark.python", sys.executable)
    .config("spark.pyspark.driver.python", sys.executable)
    .config("spark.python.worker.faulthandler.enabled", "true")
    .config("spark.sql.execution.pyspark.udf.faulthandler.enabled", "true")
    .getOrCreate()
)

print("Spark created successfully")
print(spark.range(5).collect())

data = [
    ("Sudarshan", "Data Engineer", 120000),
    ("Adrian", "Developer", 110000),
    ("Nirav", "Manager", 150000),
    ("Justine", "Manager", 160000),
]

df = spark.createDataFrame(data, ["Name", "Role", "Salary"])

print("Original Data")
#df.show()
# df.printSchema()

df.filter(df.Salary > 110000).show()
df.select("Name", "Salary").show()

df.withColumn("Salary_AUD_Annual", col("Salary")).show()
# df.show(truncate=False)

# spark.stop()