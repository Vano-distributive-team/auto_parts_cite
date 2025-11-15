from auto_parts.views import (
    advanced_search,
    categories_view,
    contacts_view,
    index,
    login_view,
    parts_list,
    product_detail,
    register_view,
    search_results,
)
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth.views import LogoutView
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.urls import path
from django.views.generic import TemplateView

urlpatterns = (
    [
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
    ]
    + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    + staticfiles_urlpatterns()
)
