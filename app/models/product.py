from sqlalchemy import String, ForeignKey, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

class Product(Base):
    __tablename__ = 'products'

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(String(255), nullable=True)
    file: Mapped[str] = mapped_column(String(500), nullable=True)

    category_id: Mapped[int] = mapped_column(ForeignKey('product_categories.id'))
    category: Mapped['ProductCategory'] = relationship(back_populates='products')

    photos: Mapped[list['ProductPhoto']] = relationship(back_populates='product', cascade='all, delete-orphan')


class ProductPhoto(Base):
    __tablename__ = 'product_photos'

    id: Mapped[int] = mapped_column(primary_key=True)
    file_path: Mapped[str] = mapped_column(String(500))
    is_main: Mapped[bool] = mapped_column(Boolean, default=False)


    product_id: Mapped[int] = mapped_column(ForeignKey('products.id'))
    product: Mapped['Product'] = relationship(back_populates='photos')

