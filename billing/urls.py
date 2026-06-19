from django.urls import path
from . import views
app_name = 'billing'
urlpatterns = [
    path('signup/', views.SignUpView.as_view(), name='signup'),
    # Brand (FBV)
    path('brands/', views.brand_list, name='brand_list'),
    path('brands/create/', views.brand_create, name='brand_create'),
    path('brands/<int:pk>/edit/', views.brand_update, name='brand_update'),
    path('brands/<int:pk>/delete/', views.brand_delete, name='brand_delete'),
    
]