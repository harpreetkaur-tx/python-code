import random
import uuid
from datetime import datetime
from decimal import Decimal
from typing import Optional

from faker import Faker


faker = Faker()


def _truncate(text: str, max_length: Optional[int]) -> str:
    if max_length is None or max_length <= 0:
        return text
    return text[: max_length]


def _heuristic_for_name(column_name: str) -> Optional[str]:
    name = column_name.lower()
    if "email" in name:
        return faker.email()
    if name.endswith("_id") and "guid" in name:
        return str(uuid.uuid4())
    if name.endswith("_id"):
        return random.randint(1, 10000)
    if "name" in name:
        return faker.name()
    if "first" in name and "name" in name:
        return faker.first_name()
    if "last" in name and "name" in name:
        return faker.last_name()
    if "phone" in name or "mobile" in name:
        return faker.phone_number()
    if "city" in name:
        return faker.city()
    if "state" in name:
        return faker.state()
    if "country" in name:
        return faker.country()
    if "zip" in name or "postal" in name:
        return faker.postcode()
    if "address" in name:
        return faker.address().replace("\n", ", ")
    if "url" in name:
        return faker.url()
    if "user" in name and "name" not in name:
        return faker.user_name()
    return None


def generate_value(column_name: str, sql_type: str, max_length: Optional[int] = None):
    # Heuristic based on column name first
    by_name = _heuristic_for_name(column_name)
    if by_name is not None:
        if isinstance(by_name, str):
            return _truncate(by_name, max_length)
        return by_name

    t = (sql_type or "").lower()
    # Common integer types
    if any(x in t for x in ["int", "smallint", "tinyint", "bigint"]):
        return random.randint(0, 1_000_000)

    # Decimal / Numeric / Money
    if any(x in t for x in ["decimal", "numeric", "money"]):
        # generate up to 2 decimal places
        return Decimal(f"{random.uniform(0, 100000):.2f}")

    # Floating point
    if "float" in t or "real" in t:
        return float(f"{random.uniform(0, 100000):.6f}")

    # Boolean
    if t == "bit":
        return random.choice([0, 1])

    # Date / Time types
    if t in ("date",):
        return faker.date()
    if t in ("datetime", "datetime2", "smalldatetime", "timestamp"):
        # pyodbc can accept Python datetime for datetime columns
        return faker.date_time_this_decade()
    if t in ("time",):
        return faker.time()

    # GUID
    if t == "uniqueidentifier":
        return str(uuid.uuid4())

    # Text types
    if any(x in t for x in ["varchar", "nvarchar", "char", "text", "ntext"]):
        text = faker.sentence(nb_words=6)
        return _truncate(text, max_length)

    # Binary types (generate small random bytes as hex string)
    if "binary" in t or "varbinary" in t:
        data = uuid.uuid4().bytes
        return data

    # Fallback: short word
    return _truncate(faker.word(), max_length)
