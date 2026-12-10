from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, DetailView, TemplateView, CreateView, UpdateView, DeleteView
from .forms import ProductForm
from .models import Product



class HomeView(ListView):
    model = Product
    template_name = 'catalog/home.html'
    context_object_name = 'products'



class ContactsView(TemplateView):
    template_name = 'catalog/contacts.html'



class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'


class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('catalog:home')

    def form_valid(self, form):
        print('FILES:', self.request.FILES)
        print('IMAGE:', form.cleaned_data.get('image'))
        return super().form_valid(form)


class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'

    def form_valid(self, form):
        print('FILES:', self.request.FILES)
        print('IMAGE:', form.cleaned_data.get('image'))
        return super().form_valid(form)


    def get_success_url(self):
        return reverse('catalog:product_detail', kwargs={'pk': self.object.pk})

class ProductDeleteView(LoginRequiredMixin, DeleteView):
    model = Product
    template_name = 'catalog/product_confirm_delete.html'
    success_url = reverse_lazy('catalog:home')

