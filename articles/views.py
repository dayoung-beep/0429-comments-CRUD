from django.shortcuts import render, redirect
from .forms import ArticleForm, CommentForm
# from .forms import *랑 같지만 위에껄 선호
from .models import Article, Comment

# Create your views here.
def index(request):
    articles = Article.objects.all()
    context = {
        'articles': articles,
    }
    return render(request, 'articles/index.html', context)


def create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('articles:index')
    else:
        form = ArticleForm()
    context = {
        'form': form,
    }
    return render(request, 'articles/create.html', context)


def detail(request, article_id):
    article = Article.objects.get(pk=article_id)
    comment_form = CommentForm()
    # 역참조를 걸어주는 곳!
    comments = article.comment_set.all()

    context = {
        'article': article,
        'comment_form': comment_form,
        'comments': comments,
    }
    return render(request, 'articles/detail.html', context)


def comment_create(request, article_id):
    article = Article.objects.get(pk=article_id)
    comment_form = CommentForm(request.POST)

    if comment_form.is_valid():
        comment = comment_form.save(commit=False)
        comment.article = article
        comment.save()

        return redirect('articles:detail',article.pk)
    
    context = {
        'article': article,
        'comment_form': comment_form,

    }
    return render(request, 'articles/detail.html',  context)


def comment_update(request, article_id, comment_id):
    comment = Comment.objects.get(pk=comment_id)
    article = Article.objects.get(pk=article_id)

    if request.method == 'POST':
        comment_form = CommentForm(request.POST, instance=comment)
        if comment_form.is_valid():
            comment_form.save()
            return redirect('articles:detail', article.pk)
    else:
        comment_form = CommentForm(instance=comment)
    form = CommentForm()
    comments = article.comment_set.all()

    context = {
        'article': article,
        'form': form,
        'comment_form': comment_form,
        'comments': comments,
        'comment_pk': comment_id,
    }
    return render(request, 'articles/comment_update.html', context)


def comment_delete(request, article_id, comment_id):
    comment = Comment.objects.get(pk=comment_id)
    comment.delete()
    return redirect('articles:detail', article_id)