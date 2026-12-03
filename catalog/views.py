from django.shortcuts import render, HttpResponse
from django.views.generic import ListView, DetailView, View
from .models import Product, Contact

class ProductListView(ListView):
    model = Product
    template_name = 'catalog/home.html'
    context_object_name = 'products'

class ContactsView(View):
    template_name = 'catalog/contacts.html'

    def get(self, request):
        contact = Contact.objects.first()
        context = {'contact': contact}
        return render(request, self.template_name, context)

    def post(self, request):
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        return HttpResponse(f"Спасибо, {name}! Ваше сообщение получено.")

class ProductDetailView(DetailView):
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'
