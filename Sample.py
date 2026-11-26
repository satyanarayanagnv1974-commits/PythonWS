import logging
from contextlib import asynccontextmanager
from datetime import date, datetime, time
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any
import oracledb
import pandas as pd
from fastapi import FastAPI, HTTPException, status
from model import Employee

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "sample-employees.csv"
PROPERTIES_FILE = BASE_DIR / "db.properties"

SELECT_EMPLOYEES_SQL = """
    SELECT employee_id, name, department, title, hire_date,
           salary, location, manager_id
    FROM employees
"""
def load_properties(filepath: Path = PROPERTIES_FILE) -> dict[str, str]:
    if not filepath.exists():
        raise RuntimeError(
            f"Missing configuration file: {filepath}. "
            "Create db.properties using db.properties.example."
        )

    properties: dict[str, str] = {}
    with filepath.open("r", encoding="utf-8") as file:
        for raw_line in file:
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            properties[key.strip()] = value.strip()

    required = ("db.user", "db.password", "db.dsn")
    missing = [key for key in required if not properties.get(key)]
    if missing:
        raise RuntimeError(
            "Missing configuration values: " + ", ".join(missing)
        )

    return properties

CONFIG = load_properties()

def get_connection() -> oracledb.Connection:
    return oracledb.connect(
        user=CONFIG["db.user"],
        password=CONFIG["db.password"],
        dsn=CONFIG["db.dsn"],
    )

def create_table() -> None:
    sql = """
        CREATE TABLE employees (
            employee_id NUMBER PRIMARY KEY,
            name VARCHAR2(100) NOT NULL,
            department VARCHAR2(100) NOT NULL,
            title VARCHAR2(100),
            hire_date DATE,
            salary NUMBER(10, 2),
            location VARCHAR2(100),
            manager_id NUMBER
        )
    """

    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(sql)
        logger.info("Employees table created.")
    except oracledb.DatabaseError as exc:
        error = exc.args[0]
        # ORA-00955: name is already used by an existing object.
        if getattr(error, "code", None) == 955:
            logger.info("Employees table already exists.")
        else:
            raise

def _is_missing(value: Any) -> bool:
    
    if value is None:
        return True
    try:
        return bool(pd.isna(value))
    except (TypeError, ValueError):
        return False

def _clean_text(value: Any) -> str | None:
    if _is_missing(value):
        return None
    result = str(value).strip()
    return result or None

def _clean_integer(value: Any) -> int | None:
    if _is_missing(value):
        return None
    number = Decimal(str(value))
    if number != number.to_integral_value():
        raise ValueError(f"Expected an integer value, got {value!r}")
    return int(number)

def _clean_decimal(value: Any) -> Decimal | None:
    if _is_missing(value):
        return None
    try:
        return Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f"Invalid numeric value: {value!r}") from exc

def _clean_date(value: Any) -> datetime | None:
    if _is_missing(value):
        return None
    parsed = pd.to_datetime(value, errors="raise")
    if isinstance(parsed, pd.Timestamp):
        return parsed.to_pydatetime()
    if isinstance(parsed, datetime):
        return parsed
    if isinstance(parsed, date):
        return datetime.combine(parsed, time.min)
    raise ValueError(f"Invalid hire_date value: {value!r}")


def load_csv_to_oracle(file_path: Path = CSV_FILE) -> int:
    """Insert new employees and update existing IDs from the CSV file."""
    if not file_path.exists():
        logger.warning("CSV file not found; skipping import: %s", file_path)
        return 0

    df = pd.read_csv(file_path)
    required_columns = {
        "employee_id",
        "name",
        "department",
        "title",
        "hire_date",
        "salary",
        "location",
        "manager_id",
    }
    missing_columns = required_columns.difference(df.columns)
    if missing_columns:
        raise ValueError(
            "CSV is missing required columns: "
            + ", ".join(sorted(missing_columns))
        )

    records: list[dict[str, Any]] = []
    for row_number, row in df.iterrows():
        name = _clean_text(row["name"])
        department = _clean_text(row["department"])
        employee_id = _clean_integer(row["employee_id"])

        if employee_id is None:
            raise ValueError(f"Missing employee_id in CSV row {row_number + 2}")
        if not name:
            raise ValueError(f"Missing name in CSV row {row_number + 2}")
        if not department:
            raise ValueError(
                f"Missing department in CSV row {row_number + 2}"
            )

        records.append(
            {
                "employee_id": employee_id,
                "name": name,
                "department": department,
                "title": _clean_text(row["title"]),
                "hire_date": _clean_date(row["hire_date"]),
                "salary": _clean_decimal(row["salary"]),
                "location": _clean_text(row["location"]),
                "manager_id": _clean_integer(row["manager_id"]),
            }
        )

    if not records:
        logger.info("CSV contains no employee records.")
        return 0

    merge_sql = """
        MERGE INTO employees e
        USING (
            SELECT
                :employee_id AS employee_id,
                :name AS name,
                :department AS department,
                :title AS title,
                :hire_date AS hire_date,
                :salary AS salary,
                :location AS location,
                :manager_id AS manager_id
            FROM dual
        ) src
        ON (e.employee_id = src.employee_id)
        WHEN MATCHED THEN UPDATE SET
            e.name = src.name,
            e.department = src.department,
            e.title = src.title,
            e.hire_date = src.hire_date,
            e.salary = src.salary,
            e.location = src.location,
            e.manager_id = src.manager_id
        WHEN NOT MATCHED THEN INSERT (
            employee_id, name, department, title, hire_date,
            salary, location, manager_id
        ) VALUES (
            src.employee_id, src.name, src.department, src.title,
            src.hire_date, src.salary, src.location, src.manager_id
        )
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.executemany(merge_sql, records)
        connection.commit()

    logger.info("%d employee records imported or updated.", len(records))
    return len(records)


def row_to_dict(
    cursor: oracledb.Cursor, row: tuple[Any, ...]
) -> dict[str, Any]:
    columns = [column[0].lower() for column in cursor.description]
    return dict(zip(columns, row))


def employee_params(employee: Employee) -> dict[str, Any]:
    hire_date = employee.hire_date
    if isinstance(hire_date, date) and not isinstance(hire_date, datetime):
        hire_date = datetime.combine(hire_date, time.min)

    return {
        "employee_id": employee.employee_id,
        "name": employee.name,
        "department": employee.department,
        "title": employee.title,
        "hire_date": hire_date,
        "salary": employee.salary,
        "location": employee.location,
        "manager_id": employee.manager_id,
    }


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_table()
    try:
        load_csv_to_oracle()
    except Exception:
        logger.exception("Initial CSV import failed.")

    yield

app = FastAPI()

@app.get("/employees", response_model=list[dict[str, Any]])
def get_all_employees() -> list[dict[str, Any]]:
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(SELECT_EMPLOYEES_SQL + " ORDER BY employee_id")
                rows = cursor.fetchall()
                return [row_to_dict(cursor, row) for row in rows]
    except oracledb.DatabaseError:
        logger.exception("Unable to fetch employees.")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to fetch employees.",
        )


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int) -> dict[str, Any]:
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    SELECT_EMPLOYEES_SQL + " WHERE employee_id = :id",
                    {"id": employee_id},
                )
                row = cursor.fetchone()
                if row is None:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail="Employee not found.",
                    )
                return row_to_dict(cursor, row)
    except HTTPException:
        raise
    except oracledb.DatabaseError:
        logger.exception("Unable to fetch employee %s.", employee_id)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to fetch employee.",
        )

@app.post("/employees", status_code=status.HTTP_201_CREATED)
def add_employee(employee: Employee) -> dict[str, str]:
    sql = """
        INSERT INTO employees (
            employee_id, name, department, title, hire_date,
            salary, location, manager_id
        ) VALUES (
            :employee_id, :name, :department, :title, :hire_date,
            :salary, :location, :manager_id
        )
    """

    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(sql, employee_params(employee))
            connection.commit()
        return {"message": "Employee created successfully."}
    except oracledb.IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Employee ID already exists.",
        )
    except oracledb.DatabaseError:
        logger.exception("Unable to create employee.")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to create employee.",
        )

@app.put("/employees/{employee_id}")
def update_employee(
    employee_id: int, employee: Employee
) -> dict[str, str]:
    params = employee_params(employee)
    params["employee_id"] = employee_id

    sql = """
        UPDATE employees SET
            name = :name,
            department = :department,
            title = :title,
            hire_date = :hire_date,
            salary = :salary,
            location = :location,
            manager_id = :manager_id
        WHERE employee_id = :employee_id
    """

    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(sql, params)
                if cursor.rowcount == 0:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail="Employee not found.",
                    )
            connection.commit()
        return {"message": "Employee updated successfully."}
    except HTTPException:
        raise
    except oracledb.DatabaseError:
        logger.exception("Unable to update employee %s.", employee_id)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to update employee.",
        )

@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int) -> dict[str, str]:
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM employees WHERE employee_id = :id",
                    {"id": employee_id},
                )
                if cursor.rowcount == 0:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail="Employee not found.",
                    )
            connection.commit()
        return {"message": "Employee deleted successfully."}
    except HTTPException:
        raise
    except oracledb.DatabaseError:
        logger.exception("Unable to delete employee %s.", employee_id)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to delete employee.",
        )