from django.shortcuts import render
from django.views.generic import ListView,FormView
from mondai2.models import Mondai2Post
from mondai2.forms import Contact2Form
from django.urls import reverse_lazy
from django.contrib import messages
from django.core.mail import EmailMessage
# Create your views here.
class Mondai2View(ListView):
    model = Mondai2Post
    template_name = "start.html"
    context_object_name = "mondai2_records"
    queryset = Mondai2Post.objects.order_by("-posted_at")
    
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs) #{'orderby_records}を取得
        ctx['form'] = Contact2Form() #テンプレートに渡すformを追加
        return ctx #ctxは「orderby_records」と「form」を含んだ辞書を返す

class Contant2View(FormView):
    template_name = "start.html"
    form_class = Contact2Form 
    
    # After scessful form submission, Django will redirect to this URL.
    success_url = reverse_lazy("mondai2:contact")
    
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
    
