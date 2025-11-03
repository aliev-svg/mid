from django.shortcuts import render, redirect
from django.views.generic import DetailView
from django.contrib import messages
from .models import Contact
from .forms import ContactForm

# 1. FBV: Список контактов
def contact_list(request):
    contacts = Contact.objects.all()
    return render(request, 'contacts/contact_list.html', {'contacts': contacts})

# 2. CBV: Один контакт
class ContactDetailView(DetailView):
    model = Contact
    template_name = 'contacts/contact_detail.html'
    context_object_name = 'contact'

# 3. FBV: Добавление
def contact_create(request):
    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Контакт добавлен!')
            return redirect('contact_list')
    else:
        form = ContactForm()
    return render(request, 'contacts/contact_form.html', {'form': form})