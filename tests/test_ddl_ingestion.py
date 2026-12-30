from pathlib import Path
import subprocess
import unittest


DDL_PATH = Path(__file__).resolve().parent.parent / "sql" / "ingestion_v1.sql"


class TestIngestionDDL(unittest.TestCase):
    def test_ingestion_ddl_creates_tables_and_pgvector_without_errors(self) -> None:
        self.assertTrue(DDL_PATH.exists(), f"Falta {DDL_PATH}")

        sql = DDL_PATH.read_text(encoding="utf-8")
        result = subprocess.run(
            [
                "docker",
                "compose",
                "exec",
                "-T",
                "db",
                "psql",
                "-v",
                "ON_ERROR_STOP=1",
                "-U",
                "postgres",
                "-d",
                "tesoreria",
            ],
            input=sql,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, f"Error al aplicar DDL:\n{result.stderr}")


if __name__ == "__main__":
    unittest.main()
