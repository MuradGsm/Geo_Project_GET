from sqladmin import Admin, ModelView

from app.models.user import User
from app.models.product_category import ProductCategory
from app.models.product import Product, ProductPhoto
from app.models.package import Package, PackageItem
from app.models.project import Project, ProjectPhoto
from app.models.contact import ContcatRequest
from app.models.about import AboutUs


class UserAdmin(ModelView, model=User):
    column_list = [User.id, User.email, User.is_active]


class ProductCategoryAdmin(ModelView, model=ProductCategory):
    column_list = [ProductCategory.id, ProductCategory.title]


class ProductAdmin(ModelView, model=Product):
    column_list = [Product.id, Product.title, Product.category]


class ProductPhotoAdmin(ModelView, model=ProductPhoto):
    column_list = [ProductPhoto.id, ProductPhoto.product, ProductPhoto.is_main]


class PackageAdmin(ModelView, model=Package):
    column_list = [Package.id, Package.title, Package.price, Package.duration_days]


class PackageItemAdmin(ModelView, model=PackageItem):
    column_list = [PackageItem.id, PackageItem.title, PackageItem.package]


class ProjectAdmin(ModelView, model=Project):
    column_list = [Project.id, Project.title, Project.location, Project.package]


class ProjectPhotoAdmin(ModelView, model=ProjectPhoto):
    column_list = [ProjectPhoto.id, ProjectPhoto.project, ProjectPhoto.is_main]


class ContactRequestAdmin(ModelView, model=ContcatRequest):
    column_list = [ContcatRequest.id, ContcatRequest.email, ContcatRequest.created_at]


class AboutUsAdmin(ModelView, model=AboutUs):
    column_list = [AboutUs.id, AboutUs.title]


def register_admin(app, engine):
    admin = Admin(app, engine)
    admin.add_view(UserAdmin)
    admin.add_view(ProductCategoryAdmin)
    admin.add_view(ProductAdmin)
    admin.add_view(ProductPhotoAdmin)
    admin.add_view(PackageAdmin)
    admin.add_view(PackageItemAdmin)
    admin.add_view(ProjectAdmin)
    admin.add_view(ProjectPhotoAdmin)
    admin.add_view(ContactRequestAdmin)
    admin.add_view(AboutUsAdmin)
    return admin