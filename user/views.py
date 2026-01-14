from django.contrib.auth import login
from django.contrib.auth.forms import PasswordChangeForm
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.template.defaultfilters import title
from .forms import PasswordForm
from .forms import UserRegisterForm
from .models import Profile
from .forms import ProfileForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect





# Create your views here.
def register(request):
    if request.method == 'POST':
        forms = UserRegisterForm(request.POST)
        if forms.is_valid():
            user = forms.save()
            Profile.objects.create(user=user)
            login(request, user)
            return redirect('profile')

            return redirect('login')
        else:
            return HttpResponse("malumot tog'ri emas")
    form = UserRegisterForm()
    return render(request,'user/register.html', {"form": form,'title':title})

def profile(request):
    title = 'User Profile'
    user = request.user
    try:
        profile, created = Profile.objects.get_or_create(user=user)
    except Profile.DoesNotExist:
        profile = Profile.objects.create(user=user)
    malumot = {
        'user': user,
        'profile': profile,
        'title': title,
    }
    return render(request,'user/profile.html',malumot)

def profile_edit(request):
    title = 'Profile Edit'
    javob = ""
    profile = Profile.objects.get(user=request.user)
    data = request.POST
    form = ProfileForm()
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            profile.ism = data['ism']
            profile.familya = data['familya']
            profile.tug_sana = data['tug_sana']
            profile.bio = data['bio']
            profile.nomer = data['nomer']
            profile.foto = request.FILES['foto']
            profile.save()
            return redirect('profile')
        else:
            javob = "oxshamadi"
    return render(request,'user/profile_edit.html',{"form":form,"javob":javob, 'titlte':title})

def password_change(request):
    title = 'Password Change'
    form = PasswordForm()
    if request.method == 'POST':
        form = PasswordForm(request.POST)
        if form.is_valid():
            password = request.POST['password1']
            request.user.set_password(password)
            return redirect('profile')

        return render(request,'user/pass_change.html',{'title':title, 'form':form })



def password_reset(request):
    title = 'Password Reset'
    javob=''
    if request.method == 'POST':
        data = request.POST
        username = data['username']
        try:
            user = User.objects.get(username=username)
            email = user.email
            code = random.randint(100000, 1000000)
            print(code)
            request.session['code'] = str(code)
            user = User.objects.get(username=username)
            return redirect('verify_viewe')
        except:
            javob = "Username does not exist"
    return render(request, 'user/password_reset.html', {
        'title': title,
        'javob': javob
    })


def verify_viewe(request):
    title = 'Verify Viewed'
    javob=''
    if request.method == 'POST':
        data = request.POST
        code = data['code']
        our_code = request.session.get('code')
        if code != our_code:
            javob = "Our code doesn't match"
        else:
            return redirect('password_change2')
        return render(request, 'user/verify_viewe.html', {'title': title, 'javob': javob})

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('profile')

    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    return redirect('login')

def profile(request):
    return render(request, 'profile.html')

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    comments = product.comments.all().order_by('-created_at')

    return render(request, 'product_detail.html', {
        'product': product,
        'comments': comments
    })

@login_required
def add_comment(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        text = request.POST.get('text')
        if text:
            Comment.objects.create(
                product=product,
                user=request.user,
                text=text
            )
        return redirect('product_detail', id=product.id)