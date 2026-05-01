from __future__ import annotations

import sys
from pathlib import Path

from sqlalchemy import inspect, insert, text

sys.path.append(str(Path(__file__).resolve().parents[1]))

from app.db import SessionLocal
from app.models import Product


def main() -> None:
    with SessionLocal() as session:
        if session.execute(text("SELECT COUNT(*) FROM product")).scalar_one() > 0:
            print("Products already exist; skipping seed.")
            return

        inspector = inspect(session.bind)
        product_columns = {column["name"] for column in inspector.get_columns("product")}

        rows = [
            {"title": "Keyboard", "price": 99.90, "count": 5},
            {"title": "Mouse", "price": 49.50, "count": 10},
        ]

        if "description" in product_columns:
            for row in rows:
                row["description"] = ""

        session.execute(insert(Product.__table__), rows)
        session.commit()
        print("Seeded 2 products.")


if __name__ == "__main__":
    main()