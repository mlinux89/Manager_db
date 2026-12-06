dbconfig: dict = {
    "access_mode": "READ_WRITE",  # access mode to db (READ_WRITE" / READ_ONLY)
    "allocator_background_threads": "true",  # run background tasks to free memory as much as db can
    "arrow_output_version": "1.5",  # latest version of UTF8 and fast (1.0 for old utf8 and 1.5 for utf8view)
    "error_on_division_by_zero": "false",  # replace erorr with null when divide into zero
    "TimeZone": "Asia/Riyadh",  # change timezone
    "parquet_metadata_cache": "true",  # use cache into RAM to load it faster to db
    "preserve_insertion_order": "false",  # insert data to database without order for fast performance
}

from dataclasses import dataclass
from os import path as ospath
from pathlib import Path as pathone
from sys import exit as sysexit

from duckdb import connect as dbcon


@dataclass(slots=True, frozen=True)
class DB_Create:
    targetpath: str
    dbname: str
    database_current: str | None = None

    @staticmethod
    def create_thedb() -> None:
        dbname: str = input("Write Database Name, only english charachters:-\t").replace('"', "").strip()
        targetpath: str = input("Write full target that will placed on it:-\n").replace('"', "").strip()


        database_current: str = f"{pathone(targetpath) / dbname}.duckdb"
        if ospath.exists(database_current):
            print("Already exist asshole if continue will to delete cuurent one😰❌")
            sysexit()

        else:
            try:
                with dbcon(database=database_current, config=dbconfig) as connection_manager:
                    print(f"New DB created successfully on this path {database_current}💥✅")

            except Exception as e:
                print(f"There's issue please check it:- {e}")


if __name__ == "__main__":
    DB_Create.create_thedb()
