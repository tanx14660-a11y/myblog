from django.shortcuts import render, get_object_or_404, redirect
from django.http import Http404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import Article
from .forms import ArticleForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.db.models import Q
from django.core.paginator import Paginator

def article_list(request):
    q = request.GET.get("q", "").strip()
    articles = Article.objects.filter(status="published")

    if q:
        articles = articles.filter(Q(title__icontains=q) | Q(body__icontains=q))

    paginator = Paginator(articles, 5)  # 每页 5 篇
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "blog/article_list.html", {"page_obj": page_obj, "q": q})

def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if article.status == "draft" and article.author != request.user and not request.user.is_superuser:
        raise Http404("文章不存在")

    return render(request, "blog/article_detail.html", {"article": article})

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("blog:article_list")
    else:
        form = UserCreationForm()

    return render(request, "registration/register.html", {"form": form})

@login_required
def article_create(request):
    if request.method == "POST":
        form = ArticleForm(request.POST)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            return redirect("blog:my_articles")
    else:
        form = ArticleForm()

    return render(request, "blog/article_form.html", {"form": form, "is_edit": False})


@login_required
def article_edit(request, pk):
    article = get_object_or_404(Article, pk=pk, author=request.user)

    if request.method == "POST":
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect("blog:my_articles")
    else:
        form = ArticleForm(instance=article)

    return render(request, "blog/article_form.html", {"form": form, "is_edit": True})


@login_required
@require_POST
def article_delete(request, pk):
    article = get_object_or_404(Article, pk=pk, author=request.user)
    article.delete()
    return redirect("blog:my_articles")


@login_required
def my_articles(request):
    articles = Article.objects.filter(author=request.user)
    return render(request, "blog/my_articles.html", {"articles": articles})