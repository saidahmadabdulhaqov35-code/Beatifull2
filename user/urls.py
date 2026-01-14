from django.contrib.messages.api import success
from django.urls import path
from django.contrib.auth.views import LoginView,LogoutView,PasswordChangeView
from django.urls import reverse_lazy
from .views import register, profile, profile_edit, password_change, password_reset, verify_viewe
from .views import product_detail, add_comment
urlpatterns=[
    path('login/', LoginView.as_view(template_name='user/login.html'), name='login'),
    path('logout/', LogoutView.as_view(template_name='user/logout.html'), name='logout'),
    path('register/', register, name='register'),
    path('profile/', profile, name='profile'),
    path('profile_edit/', profile_edit, name='profile_edit'),
    path('password_change/', PasswordChangeView.as_view(template_name='user/password_change.html',
                                                        success_url = reverse_lazy('profile')) ,name='password_change'),
    path('password_change2/', password_change, name='password_change2'),
    path('password_reset/', password_reset, name='password_reset'),
    path('verify/', verify_viewe, name='verify_view'),
    path('product/<int:id>/', product_detail, name='product_detail'),
    path('product/<int:id>/comment/', add_comment, name='add_comment'),
]