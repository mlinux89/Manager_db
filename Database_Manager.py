from dataclasses import dataclass
from typing import Final

DBType: Final[tuple[str, ...]] = ("DUCKDB", "MSSQL", "SQLITE", "MYSQL", "POSTGRESQL")


@dataclass(slots=True, frozen=True)
class DatabaseManager:
    servername: str | None = None
    tablename: str | None = None
    sqlcomand: str | None = None

    @staticmethod
    def choose_db() -> int:
        listdb: str = "\n".join(f"{idx + 1}. {db}" for idx, db in enumerate(DBType))
        while True:
            try:
                whichdb: int = int(input(f"Choose which db you need\n\n{listdb}\n\n"))
                if -1 < (whichdb - 1) < len(DBType):
                    print(f"You've chosen {DBType[whichdb - 1]} Bro 🤙\n")
                    return whichdb - 1

                else:
                    print(
                        f"Only Numbers in Above list supported ({whichdb}) not allowed MF 💢😠❌ Focus again"
                    )

            except ValueError as e:
                print(
                    f"Only Numbers in Above list supported ({e.__str__()[e.__str__().find(':') + 3 : -1]}) not allowed MF 💢😠❌ Focus again"
                )

    @staticmethod
    def choose_action() -> None:
        if DatabaseManager.choose_db() != 0: print("only DUCKDB Supported right now, rest are coming soon don't worry")
        else:
            while True:
                try:
                    
                        action: str = input(
                            "Choose the Action:-\n1. Create New Database\n2. Create New Table\n3. Delete Current Table\n4. Delete whole contents in table without remove table\n5. execute SQL Command\n\n"
                        )

                        if action.isdigit() and int(action) == 1:
                            from Create_Duckdb_DB import DB_Create
                            DB_Create.create_thedb()
                            break

                        else:
                            print(
                                f"Only Numbers in Above list supported ({action}) not allowed MF 💢😠❌ Focus again"
                            )

                except ValueError as e:
                    print(
                        f"Only Numbers in Above list supported ({e.__str__()[e.__str__().find(':') + 3 : -1]}) not allowed MF 💢😠❌ Focus again"
                    )

    @staticmethod
    def run_script() -> None:
        pass

if __name__ == "__main__":
    DatabaseManager.choose_action()
