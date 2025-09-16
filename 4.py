import duckdb
result = duckdb.sql("select 42 as answer").fetchall()
print(result)