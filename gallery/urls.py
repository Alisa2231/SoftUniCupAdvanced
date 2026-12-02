from django.urls import path, include

from gallery.views import GalleryView, PhotoUpdateView, PhotoDeleteView, photo_add_view

app_name = 'gallery'

urlpatterns= [
    path('', GalleryView.as_view(), name='gallery'),
    path('add-photo/', photo_add_view, name='add-photo'),
    path('<int:pk>/', include([
        path('update-photo/', PhotoUpdateView.as_view(), name='update-photo'),
        path('delete-photo/', PhotoDeleteView.as_view(), name='delete-photo'),
    ])),
]