from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView, DeleteView

from common.mixins import ObjectOwnerMixin
from gallery.forms import PhotoAddForm, PhotoUpdateForm
from gallery.models import Photo


class PhotoAddView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    template_name = 'gallery/add_photo.html'
    extra_context = {'page_title': 'Add a Photo | SoftUni Cup'}
    model = Photo
    form_class = PhotoAddForm
    success_url = reverse_lazy('gallery:gallery')
    permission_required = 'gallery.add_photo'

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class GalleryView(ListView):
    template_name = 'gallery/gallery.html'
    extra_context = {'page_title': 'Gallery | SoftUni Cup'}
    model = Photo
    context_object_name = 'photos'
    ordering = '-updated_at'

class PhotoUpdateView(LoginRequiredMixin, PermissionRequiredMixin, ObjectOwnerMixin, UpdateView):
    template_name = 'gallery/update_photo.html'
    extra_context = {'page_title': 'Update photo details | SoftUni Cup'}
    model = Photo
    form_class = PhotoUpdateForm
    success_url = reverse_lazy('gallery:gallery')
    permission_required = 'gallery.change_photo'

class PhotoDeleteView(LoginRequiredMixin, PermissionRequiredMixin, ObjectOwnerMixin, DeleteView):
    template_name = 'gallery/delete_photo.html'
    extra_context = {'page_title': 'Delete Photo | SoftUni Cup'}
    model = Photo
    context_object_name = 'photo'
    success_url = reverse_lazy('gallery:gallery')
    permission_required = 'gallery.delete_photo'
