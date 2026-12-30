from django.shortcuts import render, redirect
import requests
from django.contrib import messages
from myapp.models import User

# Create your views here.
def index(request):
    recipesdata = requests.get("https://dummyjson.com/recipes").json()
    context = {
        "recipes" : recipesdata["recipes"]
    }
    return render(request, "index.html", context)

def contact(request):
    return render(request, "contact.html")


def recipe(request, id):
    recipesdata = requests.get(f"https://dummyjson.com/recipes/{id}").json()
    print(recipesdata)
    tag = recipesdata["tags"][0]

    recipesbytag = requests.get(f"https://dummyjson.com/recipes/tag/{tag}").json()

    context = {
        "recipe":recipesdata,
        "ingredients" : recipesdata["ingredients"],
        "instructions" : recipesdata["instructions"],
        "relatedrecipes" : recipesbytag["recipes"]
    }
    return render(request, "recipe.html", context)


def recipes(request):
    recipesdata = requests.get("https://dummyjson.com/recipes").json()
    tags = requests.get("https://dummyjson.com/recipes/tags").json()
    context = {
        "recipes": recipesdata["recipes"],
        "tags" : tags
     }
    return render(request, "recipes.html", context)

def recipesbytag(request, tag):
    recipesbytag = requests.get(f"https://dummyjson.com/recipes/tag/{tag}").json()
    tags = requests.get("https://dummyjson.com/recipes/tags").json()
    context = {
        "recipes" : recipesbytag["recipes"],
        "tags": tags
    }
    return render(request, "recipesbytag.html", context)

def search(request):
    recipesdata = requests.get("https://dummyjson.com/recipes").json()
    context = {
        "recipes": recipesdata["recipes"]
    }
    return render(request, "search.html", context)


def searchresults(request):
    if request.method == "POST":
        query = request.POST.get("query")
        recipesdata = requests.get(f"https://dummyjson.com/recipes/search?q={query}").json()
        context = {
            "recipes": recipesdata["recipes"]
        }
        return render(request, "searchresults.html", context)
    return render(request, "search.html")


def signup(request):
    return render(request, "sign-up.html")

def signin(request):
    return render(request, "sign-in.html")


def registerUser(request):
    if request.method == "POST":
        username = request.POST.get("username")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(email=email).exists():
            print("Account allready exists")
            return redirect(signup)

        insertUser = User(username=username, email=email,phone=phone, password=password)
        insertUser.save()

        print("Register Successful")
        return redirect(signin)

    return render(request, "register.html")


def verifyUser(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = User.objects.get(email=email, password=password)
            if user is not None:
                request.session["login_id"] = user.id
                request.session["login_email"] = user.email
                request.session.save()
                messages.success(request,"Login Successful")
                return redirect(index)
        except:
            print("Invalid Details")
    return render(request, "index.html")


def logout(request):
    try:
       del request.session["login_id"]
       del request.session["login_email"]
       messages.success(request, "Logout Successful")
       return redirect(signin)
    except:
        print("Some error occured")
        return redirect(index)

    return render(request, "index.html")

