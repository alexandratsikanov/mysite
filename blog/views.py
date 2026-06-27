from django.shortcuts import get_object_or_404, render
from .models import Post
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.views.generic import ListView

def post_list (request):
    post_list = Post.published.all()
    paginator = Paginator(post_list, 3)
    page_number = request.GET.get('page')
    try:
        posts = paginator.page(page_number)
    except PageNotAnInteger:
        # jeśli page_number nie jest liczbą całkowitą, zwróc pierwszą stronę
        posts = paginator.page(1)
    except EmptyPage:
        # Jeśli zmienna page_number jest poza zekresem , wyślij ostatnią strtonę wynikow
        posts = paginator.page(paginator.num_pages)
    return render(
        request,
        'blog/post/list.html',
        {'posts' : posts}

    )

def post_detail (request, year, month, day, post):
    post = get_object_or_404(
        Post,
        status=Post.Status.PUBLISHED,
        slug=post,
        publish__year=year,
        publish__month=month,
        publish__day=day
    )
    return render(
      request,
      'blog/post/detail.html',
        {'post': post}
)

class PostListView(ListView):
    """
    Alternatywny widok listy postów
    """
    queryset = Post.published.all()
    context_object_name = 'posts'
    paginate_by= 3
    template_name = 'blog/post/list.html'
