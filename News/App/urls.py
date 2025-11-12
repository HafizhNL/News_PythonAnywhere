from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'api/berita', views.Berita_ViewSet, basename='berita')
router.register(r'api/komentar', views.Komentar_ViewSet, basename='komentar')

urlpatterns = [
    path('berita/', views.Berita_ListView, name='berita_list'),
    path('berita/<int:berita_id>/', views.Berita_DetailView, name='berita_detail'),
]

urlpatterns += router.urls