from django.shortcuts import render
from django.template.context_processors import request
from django.db import models
from blogapp.models import BlogPost
from django.urls import reverse_lazy
from.forms import ContactForm
from django.contrib import messages
from django.core.mail import EmailMessage
# Create your views here.
# from django.views.generic.base import TemplateView 
# class IndexView(TemplateView):
#     template_name = "index.html"
from django.views.generic import DetailView, ListView,FormView
class IndexView(ListView):
    model = BlogPost
    template_name = "index.html"
    context_object_name = "orderby_records"
    queryset = BlogPost.objects.order_by("-posted_at")
    paginate_by = 4
    
class BlogDetail(DetailView):
    model = BlogPost
    template_name = "post.html"

class ScienceView(ListView):
    model = BlogPost
    template_name = "science_list.html"
    context_object_name = "science_records"
    queryset = BlogPost.objects.filter(category = "science").order_by("-posted_at")
    paginate_by = 2
    
class MusicView(ListView):
    model = BlogPost
    template_name = "music_list.html"
    context_object_name = "music_records"
    queryset = BlogPost.objects.filter(category="music").order_by("-posted_at")
    paginate_by = 2
    
class DailyLifeView(ListView):
    model = BlogPost
    template_name = "dailylife_list.html"
    context_object_name = "dailylife_records"
    queryset = BlogPost.objects.filter(category = "dailylife").order_by("-posted_at")
    paginate_by = 2
    
class ContantView(FormView):
    template_name = "contact.html"
    form_class = ContactForm 
    
    # After scessful form submission, Django will redirect to this URL.
    success_url = reverse_lazy("blogapp:contact")
    
    def form_valid(self, form):
        name = form.cleaned_data["name"]
        email = form.cleaned_data["email"]
        title = form.cleaned_data["title"]
        message = form.cleaned_data["message"]
        subject = 'お問い合わせ　：{}'.format("title")
        message = \
            '送信者　：{0} \nメールアドレス　：{1} \n タイトル　：{2}\n メッセージ　：\n {3} '\
                .format(name,email,title,message)
        from_email = "admin@example.com"
        to_list = ["admin@example.com"]
        message = EmailMessage(subject=subject,body=message,from_email=from_email,to=to_list,)
        message.send()
        messages.success(
            self.request,"お問い合わせを送信しました。"
        )
        return super().form_valid(form)
    


# Create Function Design 
# def IndexView(request):
#     queryset = BlogPost.objects.order_by("-posted_at")
#     return render(request,"index.html",{"orderby_records":queryset})
    

# def BlogDetail(request,pk):
#     queryset = BlogPost.objects.get(id=pk)
#     return render(request,"post.html",{"object":queryset})