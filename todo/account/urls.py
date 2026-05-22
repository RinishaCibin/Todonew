from django.urls import path
from account.views import *

urlpatterns = [
    path('signup',UserSignUpView.as_view(),name="signup"),
    path('signin',UserSignInView.as_view(),name="signin"),
    path('signout',LogoutView.as_view(),name="signout")
]