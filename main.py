import adbc_driver_manager.dbapi
import pyarrow
import adbc_driver_postgresql.dbapi

uri = "postgresql://postgres:mysecretpassword@some-postgres:5432/postgres"
conn = adbc_driver_postgresql.dbapi.connect(uri, autocommit=True)

# conn = adbc_driver_manager.dbapi.connect(driver="/workspaces/adbc-demo/lib/libduckdb.so", entrypoint="duckdb_adbc_init", db_kwargs={"path": "test.db"})

table = pyarrow.table(
    [
        ["Tenacious D", "Backstreet Boys", "Wu Tang Clan"],
        [4, 10, 7]

    ],
    names=["Name", "Albums"],
)

with conn.cursor() as cursor:
    cursor.adbc_ingest("bands", table)

with conn.cursor() as cursor:
    cursor.execute("SELECT * FROM bands")
    print(cursor.fetch_arrow_table())
