from msgspec import json

with open(file=r".\Duckdb_config\Read_Write.txt",mode="r",encoding="utf-8", closefd=True) as config_file:
    dbconfig:dict = json.Decoder(config_file.read().strip().replace("\n","").replace('"',"").replace("'",""))


print(dbconfig)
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

        database_current: str = fr"{pathone(targetpath) / dbname}.duckdb"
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
