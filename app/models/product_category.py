from sqlalchemy import String
from sqlalchemy.orm import mapped_column, Mapped, relationship

from app.core.database import Base


class ProductCategory(Base):
    __tablename__ = "product_categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(String(255), nullable=True)

    products: Mapped[list['Product']] = relationship(back_populates='category')

    