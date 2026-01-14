from django.shortcuts import render
from .models import Beauty, Product, About, Customers, Get
from django.views.generic import CreateView
from .models import Product
from django.contrib.auth.decorators import login_required
from user.models import Izoh
# Create your views here.
def index(request):
    title='home'
    beauty=Beauty.objects.all()
    product=Product.objects.all()
    about=About.objects.all().first()
    customers=Customers.objects.all()
    get=Get.objects.all().first()
    malumotlar={
        'title':title,
        'beauty':beauty,
        'products':product,
        'about':about,
        'customers':customers,
        'get':get
    }
    return render(request,'index.html',context=malumotlar)
def about(request):
    title='about'
    about = About.objects.all().first()
    malumotlar={
        'title':title,
        'about':about
    }
    return render(request,'about.html',context=malumotlar)
def contact(request):
    title='contact'
    get = Get.objects.all().first()
    malumotlar={
        'title':title,
        'get':get
    }
    return render(request,'contact.html',context=malumotlar)
def client(request):
    title='client'
    return render(request,'client.html',context={'title':title})
def product(request):
    title='product'
    return render(request,'product.html',context={'title':title})

@login_required(login_url='/user/login/')
def detail(request,id):
    user = request.user
    title= 'detail'
    product=Product.objects.get(id=id)
    izohlar = Izoh.objects.filter(product=product)
    if request.method == 'POST':
        text = request.POST['text']
        izoh = Izoh.object.create(text=text, product=product, user=user)
    return render(request,'detail.html',context={'title':title,'p':product})
class ProductsCreate(CreateView):
    model = Product
    template_name = 'crud/create.html'
    success_url = '/'
    fields = ['name', 'text', 'img']
