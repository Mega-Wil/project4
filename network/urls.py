
from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),

    #API routes
    #path("profile/<str:username>", views.profile, name="profile"),
    #path("posts/", views.all_posts, name="all-posts"),
    #path("posts/create/", views.create_post, name="posts-create"),
    #path("posts/following/", views.following_users, name="following-posts")
]


