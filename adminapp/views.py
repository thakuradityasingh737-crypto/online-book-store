from django.shortcuts import render, redirect
from django.contrib import messages
from mainapp.models import *
from .models import *
from userapp.models import *

# Create your views here.
def admindash(request):
    if not 'adminid' in request.session:
        messages.error(request,"You are not Logged in.")
        return redirect('adminlogin')
    adminid = request.session.get('adminid')
    total_revenue = 0
    orders = Order.objects.all()
    for order in orders:
        total_revenue += order.total_amount
    context = {
        'adminid' :  adminid,
        'user_count' : UserInfo.objects.all().count(),
        'book_count' : Book.objects.all().count(),
        'cat_count' : Category.objects.all().count(),
        'order_count' : Order.objects.all().count(),
        'enqs_count' : Enquiry.objects.all().count(),
        'total_revenue' : total_revenue,
        
    }
    return render(request, "admindash.html",context)

def adminlogout(request):
    if 'adminid' in request.session:
        del request.session['adminid']
        messages.success(request,"You are Logged out.")
        return redirect('index')
    else:
        messages.error(request,'Somthing Went Wrong.')
        return redirect('index')
    
def addcat(request):
    if not 'adminid' in request.session:
        messages.error(request,"You are not Logged in.")
        return redirect('adminlogin')
    adminid = request.session.get('adminid')
    context = {
        'adminid' :  adminid
    }
    if request.method == "POST":
        name = request.POST.get('name')
        description = request.POST.get('description')
        check = Category.objects.filter(name=name)
        if check:
            messages.warning(request,"Category Already Exist.")
            return redirect('addcat')
        Category.objects.create(name = name,description = description)
        messages.success(request,"Category Added Successfully")
        return redirect('addcat')
    return render(request, "addcat.html",context)

def viewcat(request):
    if not 'adminid' in request.session:
        messages.error(request,"You are not Logged in.")
        return redirect('adminlogin')
    adminid = request.session.get('adminid')
    cats = Category.objects.all()
    context = {
        'adminid' :  adminid,
        'cats' : cats,
    }
    return render(request, "viewcat.html",context)

def addbook(request):
    if not 'adminid' in request.session:
        messages.error(request,"You are not Logged in.")
        return redirect('adminlogin')
    adminid = request.session.get('adminid')
    cateories = Category.objects.all()
    context = {
        'adminid' :  adminid,
        'categories' : cateories,
    }
    if request.method =="POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        catid = request.POST.get('catid')
        cat = Category.objects.get(id=catid)
        #category = cat,
        description = request.POST.get('description')        
        original_price = request.POST.get('original_price')        
        price = request.POST.get('price')        
        published_date = request.POST.get('published_date')        
        language = request.POST.get('language')        
        cover_image = request.FILES.get('cover_image')        
        stock = request.POST.get('stock')        

        Book.objects.create(
            title = title,
            author = author,
            category = cat,
            description = description,
            original_price = int(original_price),
            price = int(price),
            published_date = published_date,
            language = language,
            cover_image = cover_image,
            stock = stock
        )
        messages.success(request, "New Book Added Successfully")
        return redirect('viewbook')
    return render(request, "addbook.html",context)

def viewbook(request):
    if not 'adminid' in request.session:
        messages.error(request,"You are not Logged in.")
        return redirect('adminlogin')
    adminid = request.session.get('adminid')

    context = {
        'adminid' :  adminid
    }
    return render(request, "viewbook.html",context)

def viewenqs(request):
    if not 'adminid' in request.session:
        messages.error(request,"You are not Logged in.")
        return redirect('adminlogin')
    adminid = request.session.get('adminid')
    enqs = Enquiry.objects.all()
    context = {
        'adminid' :  adminid,
        'enqs' : enqs,
    }
    return render(request, "viewenqs.html",context)

def adminpassword(request):
    if not 'adminid' in request.session:
        messages.error(request,"You are not Logged in.")
        return redirect('adminlogin')
    adminid = request.session.get('adminid')
    context = {
        'adminid' :  adminid
    }
    return render(request, "adminpassword.html",context)

def editcat(request, id):
    if not 'adminid' in request.session:
        messages.error(request, "You are not Logged in.")
        return redirect('adminlogin')

    cat = Category.objects.get(id=id)

    if request.method == "POST":
        cat.name = request.POST.get('name')
        cat.description = request.POST.get('description')
        cat.save()
        messages.success(request, "Category updated successfully.")
        return redirect('viewcat')

    context = {'cat': cat}
    return render(request, "editcat.html", context)


def deletecat(request, id):
    if not 'adminid' in request.session:
        messages.error(request, "You are not Logged in.")
        return redirect('adminlogin')

    cat = Category.objects.get(id=id)
    cat.delete()
    messages.success(request, "Category deleted successfully.")
    return redirect('viewcat')


def editbook(request, id):
    if not 'adminid' in request.session:
        messages.error(request, "You are not Logged in.")
        return redirect('adminlogin')

    book = Book.get_object_or_404(Book, id=id)
    categories = Category.objects.all()

    if request.method == "POST":
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        catid = request.POST.get('catid')
        book.category = Category.objects.get(id=catid)
        book.description = request.POST.get('description')
        book.original_price = request.POST.get('original_price')
        book.price = request.POST.get('price')
        book.published_date = request.POST.get('published_date')
        book.language = request.POST.get('language')
        book.stock = request.POST.get('stock')

        # if user uploads new image replace it
        cover_image = request.FILES.get('cover_image')
        if cover_image:
            book.cover_image = cover_image
        book.save()
        messages.success(request, "Book Updated Successfully.")
        return redirect('viewbook')

    context = {
        'book': book,
        'categories': categories,
    }
    return render(request, "editbook.html", context)


def deletebook(request, id):
    book = Book.get_object_or_404(Book, id=id)

    if request.method == "POST":
        book.delete()
        messages.success(request, "Book Deleted Successfully.")
        return redirect('viewbook')

    return render(request, "confirm_delete.html", {"book": book})
