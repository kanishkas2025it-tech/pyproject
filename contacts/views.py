from django.shortcuts import render, redirect
from pymongo import MongoClient
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["contact_db"]
collection = db["contacts"]


# 🔐 LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('contact_list')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


# 🚪 LOGOUT
def logout_view(request):
    logout(request)
    return redirect('login')


# 📒 CONTACT LIST + SEARCH
@login_required
def contact_list(request):
    query = request.GET.get('q')

    if query:
        contacts = list(collection.find({
            "name": {"$regex": query, "$options": "i"}
        }))
    else:
        contacts = list(collection.find())

    return render(request, 'contacts.html', {'contacts': contacts})


# ➕ ADD CONTACT
@login_required
def add_contact(request):
    if request.method == "POST":
        name = request.POST['name']
        contact = request.POST['contact']
        location = request.POST.get('location', 'Unknown')

        if name and contact:
            collection.insert_one({
                "name": name,
                "contact": contact,
                "location": location
            })

    return redirect('contact_list')


# 👁️ VIEW CONTACT
@login_required
def view_contact(request, name):
    contact = collection.find_one({"name": name})
    return render(request, 'view.html', {'contact': contact})


# ✏️ EDIT CONTACT
@login_required
def edit_contact(request, name):
    contact = collection.find_one({"name": name})

    if request.method == "POST":
        new_contact = request.POST['contact']
        new_location = request.POST.get('location', 'Unknown')

        collection.update_one(
            {"name": name},
            {"$set": {
                "contact": new_contact,
                "location": new_location
            }}
        )
        return redirect('contact_list')

    return render(request, 'edit.html', {'contact': contact})


# ❌ DELETE CONTACT
@login_required
def delete_contact(request, name):
    collection.delete_one({"name": name})
    return redirect('contact_list')