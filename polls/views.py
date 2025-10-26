from django.http.response import HttpResponse
from django.shortcuts import render,get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView,CreateView,UpdateView,DeleteView
from .models import Blog
from .forms import BlogForm
from polls.models import Blog

data={
    "blogs": [
        {
            "id":1,
            "title":"tam veb-inkisaf",
            "image":"1.jpeg",
            "description":"cox yaxsi bir kurs"
        },
          {
            "id":2,
            "title":"python kursu",
            "image":"3.jpeg",
            "description":"cox yaxsi bir kurs"
        },
          {
            "id":3,
            "title":"django kursu",
            "image":"2.jpeg",
            "description":"cox yaxsi bir kurs"
        }
    ]
}

def index(request):
    context={
        "blogs": Blog.objects.all()

    }
    return render (request, "polls/index.html", context)


   
class BlogListView(ListView):
    model=Blog
    template_name='polls/blog_list.html'
    context_object_name="blogs"
class BlogDetailView(DeleteView):
    model=Blog
    template_name='polls/blog_form.html'

class BlogCreateView(CreateView):
    model=Blog
    form_class=BlogForm
    template_name='polls/blog_form.html'
    success_url=reverse_lazy('polls:blog_list')
class BlogDeleteView(DeleteView):
    model=Blog
    form_class=BlogForm
    template_name='polls/blog_confirm_delete.html'
    success_url=reverse_lazy('polls:blog_list')


    

  
