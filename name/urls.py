from django.urls import path

from .views import aa, ss, dd

urlpatterns = [
path('QRR/', aa),
path('UZB/', ss),
path('ENG/', dd)
]