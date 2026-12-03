from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView, DeleteView

from gallery.forms import PhotoAddForm, PhotoUpdateForm
from gallery.models import Photo


class PhotoAddView(LoginRequiredMixin, CreateView):
    template_name = 'gallery/add_photo.html'
    extra_context = {'page_title': 'Add a Photo | SoftUni Cup'}
    model = Photo
    form_class = PhotoAddForm
    success_url = reverse_lazy('gallery:gallery')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

# def photo_add_view(request):
#     form = PhotoAddForm(request.POST or None, request.FILES or None)
#     if request.method == 'POST' and form.is_valid():
#         photo = form.save(commit=False)
#         photo.owner = request.user
#         photo.save()
#         form.save_m2m()
#         return redirect('gallery:gallery')
#     context = {'form': form}
#     return render(request, 'gallery/add_photo.html', context)

class GalleryView(ListView):
    template_name = 'gallery/gallery.html'
    extra_context = {'page_title': 'Gallery | SoftUni Cup'}
    model = Photo
    context_object_name = 'photos'
    ordering = '-updated_at'

class PhotoUpdateView(LoginRequiredMixin, UpdateView):
    template_name = 'gallery/update_photo.html'
    extra_context = {'page_title': 'Update photo details | SoftUni Cup'}
    model = Photo
    form_class = PhotoUpdateForm
    success_url = reverse_lazy('gallery:gallery')

class PhotoDeleteView(LoginRequiredMixin, DeleteView):
    template_name = 'gallery/delete_photo.html'
    extra_context = {'page_title': 'Delete Photo | SoftUni Cup'}
    model = Photo
    context_object_name = 'photo'
    success_url = reverse_lazy('gallery:gallery')
