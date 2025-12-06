from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from .models import Category, Product
from .forms import ProductForm


class CategoryViewSet(ListView):
    queryset = Category.objects.all()
    template_name = 'category_list.html'
    context_object_name = 'categories'


class ProductViewSet(ListView):
    queryset = Product.objects.all()
    template_name = 'product_list.html '
    context_object_name = 'products'


class ProductCreateViewSet(CreateView):
    form_class = ProductForm
    template_name = 'product_create.html'
    success_url = reverse_lazy('product_list')


class ProductDetailViews(DetailView):
    queryset = Product.objects.all()
    template_name = 'product_detail.html'
    context_object_name = 'products'


class ProductUpdateViews(UpdateView):
    queryset = Product.objects.all()
    form_class = ProductForm
    template_name = 'product_update.html'
    success_url = reverse_lazy('product_list')

class ProductDeleteView(DeleteView):
    queryset = Product.objects.all()
    template_name = 'product_delete.html'
    success_url = reverse_lazy('product_list')






