from django.contrib.auth import views as auth
from django.urls import path
from django.views.generic import TemplateView
from hub import views
urlpatterns = [
    path("", views.home, name="home"),
    path("signup/", views.signup, name="signup"),
    path("login/", auth.LoginView.as_view(), name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
    path("shop/", views.my_shop, name="my_shop"),
    path("request/<int:shop_id>/", views.new_order, name="new_order"),
    path("orders/", views.orders, name="orders"),
    path("orders/<int:pk>/", views.update_order, name="update_order"),
    path("orders/<int:pk>/offer/", views.offer, name="offer"),
    path("today/", views.today, name="today"),
    path("orders/<int:pk>/change/", views.change, name="change"),
    path("account/delete/", views.delete_account, name="delete_account"),
    path("sw.js", TemplateView.as_view(template_name="sw.js", content_type="application/javascript")),
]
