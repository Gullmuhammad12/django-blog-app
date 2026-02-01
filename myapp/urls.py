from django.urls import path
from . import views as v
urlpatterns = [
    path('',v.index, name='home'),
    path('sign-up/',v.SignUp, name='sign-up'),
    path('sign-in/',v.SignIn, name='sign-in'),
    path('user-logout/',v.user_logout, name='user-logout'),
    path('user-profile/',v.UserProfile, name='user-profile'),
    path('add-post/',v.UserAddPost, name='add-post'),
    path('update-post/<int:id>/',v.userUpdatePost, name='update-post'),
    path('delete-post/<int:id>/',v.delete_post, name='delete-post'),
]
