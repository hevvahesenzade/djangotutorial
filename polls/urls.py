from django.urls import path
from . import views 
from .views import (
    BlogListView,BlogCreateView,
    BlogDeleteView,BlogDetailView
)
app_name='polls'

urlpatterns=[
    path('',BlogListView.as_view(), name='blog_list'),
    path('<int:pk>/',BlogDetailView.as_view(), name='blog_detail'),
    path('create/',BlogCreateView.as_view(), name='blog_create'),
    path('<int:pk>/delete/',BlogDeleteView.as_view(), name='blog_delete'),

]