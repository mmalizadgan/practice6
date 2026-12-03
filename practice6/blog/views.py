from django.shortcuts import render
from django.shortcuts import get_object_or_404
from .models import Posts
from django.utils import timezone

def blog(request):

    filtered_posts = Posts.objects.filter(published_time__lte = timezone.now() ,status =1 )
    context = { 'posts': filtered_posts}
    return render(request, 'index.html', context)


def post(request, pk):
    one_post = get_object_or_404(Posts, pk=pk ,status =1)

    one_post.counted_view = one_post.counted_view +1
    one_post.save()
    context = { 'post': one_post}
    return render(request, 'blog/blog.html', context)


