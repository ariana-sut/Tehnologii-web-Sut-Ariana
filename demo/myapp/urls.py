from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("loading/", views.loading, name="loading"),
    path("login/", views.login, name="login"),
    path("register/", views.register, name="register"),
    path("universities/", views.universities, name="universities"),
    path("chatbot/", views.chatbot, name="chatbot"),
    path("galerie/", views.galerie, name="galerie"),
    path("meals/", views.meals_page, name="meals_page"),
    path("submit-review/", views.submit_review, name="submit_review"),
    path("update-review/<int:review_id>/", views.update_review, name="update_review"),
    path("delete-review/<int:review_id>/", views.delete_review, name="delete_review"),
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)