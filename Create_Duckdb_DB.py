import json
from pathlib import Path as pathone
from sys import exit as sysexit
from typing import Final

def_ext:Final[str] = ".duckdb"

try: dbconfig:Final[dict[str,str]] = json.loads((pathone(__file__).resolve().parent / "Duckdb_config" / "Read_Write.json").read_bytes())
except:
    print(fr"The config file for duckdb doesn't exist azhole 🙁 please add it this Path {pathone(__file__).resolve().parent / "Duckdb_config" / "Read_Write.json"}")
    sysexit(1)

from dataclasses import dataclass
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

        try: database_current: str = fr"{pathone(targetpath) / dbname}.duckdb"
        except: 
            print("Wrong file Name/Path Name")
            sysexit(1)

        if pathone(database_current).exists():
            print("Already exist azhole if continue will to delete cuurent one😰❌")
            sysexit(1)

        else:
            try:
                with dbcon(database=database_current, config=dbconfig) as connection_manager:
                    print(f"New DB created successfully on this path {database_current}💥✅")

            except Exception as e:
                print(f"There's issue please check it:- {e}")


if __name__ == "__main__":
    DB_Create.create_thedb()
