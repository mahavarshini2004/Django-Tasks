from django.urls import path
from.import views

urlpatterns = [
    path("", view=views.home,name="home"),
    path("about",view=views.about,name="aboutpage"),
    path("alternatepage",view=views.alternatepage ,name="alternatepage"),
    path('blog/', views.blog, name='blog')
]