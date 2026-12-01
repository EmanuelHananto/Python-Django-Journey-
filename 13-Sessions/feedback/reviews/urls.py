from django.urls import path, include
from . import views

urlpatterns = [
    path ("", views.ReviewView.as_view()),
    path ("thank-you", views.ThankYouView.as_view()),
    path ("review/", views.ReviewsListView.as_view()),
    path ("review/favorite", views.AddFavoriteView.as_view()),
    path("review/<int:pk>",views.ReviewsSingleView.as_view(), name="single-review")
]
