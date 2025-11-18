from typing import Any
from sqlalchemy.orm import declarative_base
from app.models import user # noqa

Base: Any = declarative_base()