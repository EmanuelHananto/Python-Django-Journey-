from django.http import HttpResponseRedirect
from django.shortcuts import render
from .forms import ReviewForm
from .models import Review
from django.views import View


class ReviewView(View):
    def get(self, request):
        form = ReviewForm()

        return render(request, "reviews/review.html", {
        "form": form})

    def post(self,request):
        # form = ReviewForm(request.POST, instance=existing_data)
        # existing_data = Review.objects.get(pk=id)
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect("/thank-you")
        
        return render(request, "reviews/review.html", {
                "form": form})

def thank_you(request):
    return render(request, "reviews/thank_you.html")        

    # def review(request):
    #     if request.method == "POST":
    #         entered_username = request.POST["username"]
    #         if entered_username == "" or len(entered_username) >= 15:
    #             return render(request, "reviews/review.html", {"has_error": True})
    #         print(entered_username)
    #         return HttpResponseRedirect("/thank-you", {"has_error": False})

    #     return render(request, "reviews/review.html")

    # def review(request):
    #     if request.method == "POST":
    #         form = ReviewForm(request.POST)

    #         if form.is_valid():
    #             review = Review(user_name=form.cleaned_data["user_name"],
    #                             review_text=form.cleaned_data["review_text"],
    #                             rating=form.cleaned_data["rating"])
    #             review.save()
    #             return HttpResponseRedirect("/thank-you")
    #     else:
    #         form = ReviewForm()

    #     return render(request, "reviews/review.html", {
    #         "form": form
    #     })


