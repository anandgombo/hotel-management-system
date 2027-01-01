from django.contrib.auth import views as auth_views
from django.urls import path

from . import crud, entities, views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("login/", auth_views.LoginView.as_view(template_name="login.html", redirect_authenticated_user=True), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
urlpatterns += views.extra_urls()
for _ent in entities.ENTITIES:
    urlpatterns += crud.make_urls(_ent)
