from django.shortcuts import render, get_object_or_404
from django.views import View
from .data import products

# Create your views here.
class ProductListView(View) :
    def get(self,request):
        return render(request,'produtcs/product_list.html',{'products':products})

class ProductDetailView(View):
    def get(self, request, product_id):
        product = get_object_or_404(products, _id=str(product_id))
        return render(request, 'produtcs/product_detail.html', {'product': product})