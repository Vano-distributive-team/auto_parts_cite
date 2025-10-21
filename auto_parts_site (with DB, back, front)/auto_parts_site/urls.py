from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from auto_parts.views import (
    parts_list,
    search_results,
    advanced_search,
    index,
    product_detail,
    register_view,
    login_view,
    categories_view,
    contacts_view,
)
from django.contrib.auth.views import LogoutView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", index, name="index"),
    path("parts/", parts_list, name="parts_list"),
    path("search/", search_results, name="search_results"),
    path("advanced-search/", advanced_search, name="advanced_search"),
    path("cart/", TemplateView.as_view(template_name="cart.html"), name="cart"),
    path("categories/", categories_view, name="categories"),
    path("contacts/", contacts_view, name="contacts"),
    path("product/<int:part_id>/", product_detail, name="product_detail"),
    path("register/", register_view, name="register"),
    path("login/", login_view, name="login"),
    path("logout/", LogoutView.as_view(next_page="index"), name="logout"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
