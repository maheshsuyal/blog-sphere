from .models import Category
from features.models import SocialLinks

def get_categories(request):
    categories = Category.objects.all()
    return dict(categories = categories)

def get_socialLinks(request):
    links = SocialLinks.objects.all()
    return dict(SocialLinks = links)