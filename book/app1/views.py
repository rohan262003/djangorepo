from django.shortcuts import render
from django.views.generic import ListView,TemplateView,DetailView,CreateView,UpdateView,DeleteView
from .models import book
from django.urls import reverse_lazy


class bookview(ListView):
    model=book
    template_name="app1/first.html"
    context_object_name='book'

class bookview1(ListView):
    model=book
    template_name="app1/first1.html"
    context_object_name='book'

class detailview(DetailView):
    model=book
    template_name="app1/detail.html"
    context_object_name='book'

class bookinsert(CreateView):
    model=book
    fields=['author','title','page','price']

class bookupdate(UpdateView):
    model=book
    
    fields= ['author','title','page','price']

class bookdelete(DeleteView):
    model=book
    success_url=reverse_lazy("bookname")
# default template file book_list.html
# default context file book_list