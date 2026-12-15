from app.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Boolean

class Students(Base):
    __tablename__ = "students"
    id:Mapped[int] = mapped_column(primary_key=True, index=True)
    student_name: Mapped[str] = mapped_column(String(80), nullable=False)
    student_class:Mapped[str] = mapped_column(String(10), nullable=False)
    student_age:Mapped[int] = mapped_column(nullable=False)
    student_guardian:Mapped[str] = mapped_column(String(100), nullable=False)