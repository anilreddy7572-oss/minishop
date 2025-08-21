from django.contrib import admin
from django.urls import path, include  # ← include is needed

urlpatterns = [
    path('admin/', admin.site.urls),
    path('store/', include('store.urls')),  # ← This line includes your app's URLs
]
