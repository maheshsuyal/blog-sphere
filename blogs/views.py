from django.shortcuts import render
from .models import Blog, Category
from django.http import HttpResponse
from django.shortcuts import redirect,get_object_or_404
# Create your views here.

def post_by_category(request,category_id):
    # fetch the post that belongs to category with the category_id
    posts = Blog.objects.filter(status='Published',category = category_id)
    
    # try:
    #     category = Category.objects.get(pk = category_id)
    
    # except:
    #     # redirect to the home page if category does not exist
    #     return redirect('home')
    
    # another method to handel error if category does not exist it will show error
    category = get_object_or_404(Category,pk=category_id)
    context = {
        'posts': posts,
        'category':category,
    }
    return render(request,'post_by_category.html',context)