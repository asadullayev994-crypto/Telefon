from django.urls import reverse_lazy
from django.views.generic import *
from django.db.models import Q
from .models import Phone
from .forms import PhoneForm

class PhoneListView(ListView):
    model = Phone
    template_name = 'phones/list.html'
    context_object_name = 'phones'
    paginate_by = 5

    def get_queryset(self):
        query = self.request.GET.get('q')
        qs = Phone.objects.all().order_by('-id')

        if query:
            qs = qs.filter(
                Q(name__icontains=query) |
                Q(brand__icontains=query)
            )
        return qs


class PhoneCreateView(CreateView):
    model = Phone
    form_class = PhoneForm
    template_name = 'phones/form.html'
    success_url = reverse_lazy('phone_list')


class PhoneUpdateView(UpdateView):
    model = Phone
    form_class = PhoneForm
    template_name = 'phones/form.html'
    success_url = reverse_lazy('phone_list')


class PhoneDeleteView(DeleteView):
    model = Phone
    template_name = 'phones/delete.html'
    success_url = reverse_lazy('phone_list')    