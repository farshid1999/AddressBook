from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, Http404,HttpRequest,HttpResponse
from .models import *
from .forms import *
from media.tasks.authentication import must_loged_in
from .serializers import *
from rest_framework import permissions,viewsets
from rest_framework.pagination import PageNumberPagination
from rest_framework.parsers import JSONParser
from rest_framework import status
from rest_framework.decorators import api_view,action
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
from rest_framework.views import APIView
from django.contrib.postgres.search import SearchVector

# Create your views here.

@must_loged_in(url='login')
def contacts_view(request):
    contacts = Contact.objects.filter(created_by=request.user).all()
    context = {
        'contacts': contacts,
    }
    return render(request, 'p_contacts/contacts.html', context)


@must_loged_in(url='login')
def modify_contact_view(request, contact_id):
    contact = Contact.objects.get(id=contact_id)
    form = ContactForm()

    if not contact.created_by == request.user:
        return redirect('contacts')

    context = {
        'contact': contact,
        'form': form
    }
    return render(request, 'p_contacts/detail_contact.html', context)


@must_loged_in(url='login')
def modify_contact_name(request, contact_id):
    contact = get_object_or_404(Contact, id=contact_id)
    if request.method == "POST":
        new_name = request.POST.get("name", None)
        if new_name:
            contact.name = new_name
            contact.save()
    return redirect('modify_contact', contact_id=contact.id)


@must_loged_in(url='login')
def modify_contact_email(request, contact_id):
    contact = get_object_or_404(Contact, id=contact_id)
    if request.method == "POST":
        new_email = request.POST.get("email", None)
        if new_email:
            contact.email = new_email
            contact.save()
    return redirect('modify_contact', contact_id=contact.id)


@must_loged_in(url='login')
def modify_contact_phone(request, contact_id, phone_id):
    phone = get_object_or_404(PhoneNumber, id=phone_id, contact__id=contact_id)
    if request.method == "POST":
        new_phone = request.POST.get("phone", None)
        if new_phone:
            phone.phone = new_phone
            phone.save()
    return redirect('modify_contact', contact_id=contact_id)


@must_loged_in(url='login')
def modify_contact_country(request, contact_id, country_id):
    country = get_object_or_404(CountryContacts, id=country_id, contact__id=contact_id)
    if request.method == "POST":
        new_country = request.POST.get("country", None)
        if new_country:
            country.country = new_country
            country.save()
    return redirect('modify_contact', contact_id=contact_id)


@must_loged_in(url='login')
def modify_contact_city(request, contact_id, city_id):
    city = get_object_or_404(CityContacts, id=city_id, contact__id=contact_id)
    if request.method == "POST":
        new_city = request.POST.get("city", None)
        if new_city:
            city.city = new_city
            city.save()
    return redirect('modify_contact', contact_id=contact_id)


@must_loged_in(url='login')
def modify_contact_address(request, contact_id, address_id):
    address = get_object_or_404(Address, id=address_id, contact__id=contact_id)
    if request.method == "POST":
        new_address = request.POST.get("address", None)
        if new_address:
            address.address = new_address
            address.save()
    return redirect('modify_contact', contact_id=contact_id)


@must_loged_in(url='login')
def modify_contact_avatar(request, contact_id):
    contact = get_object_or_404(Contact, id=contact_id)
    if request.method == "POST" and request.FILES.get("avatar"):
        contact.avatar = request.FILES["avatar"]
        contact.save()
    return redirect('modify_contact', contact_id=contact.id)


@must_loged_in(url='login')
def remove_contact(request, contact_id):
    contact = Contact.objects.get(id=contact_id)
    PhoneNumber.objects.filter(contact=contact).delete()
    CountryContacts.objects.filter(contact=contact).delete()
    CityContacts.objects.filter(contact=contact).delete()
    Address.objects.filter(contact=contact).delete()
    contact.delete()

    return redirect('contacts')


@must_loged_in(url='login')
def remove_email(request, contact_id):
    contact = get_object_or_404(Contact, id=contact_id, created_by=request.user)
    contact.email = ''
    return redirect('modify_contact', contact_id=contact_id)


@must_loged_in(url='login')
def remove_phone(request, contact_id, phone_id):
    contact = get_object_or_404(Contact, id=contact_id, created_by=request.user)
    phone_instance = get_object_or_404(PhoneNumber, id=phone_id, contact=contact)
    phone_instance.delete()
    return redirect('modify_contact', contact_id=contact_id)


@must_loged_in(url='login')
def remove_country(request, contact_id, country_id):
    contact = get_object_or_404(Contact, id=contact_id, created_by=request.user)
    country = get_object_or_404(CountryContacts, id=country_id, contact=contact)
    country.delete()
    return redirect('modify_contact', contact_id=contact_id)


@must_loged_in(url='login')
def remove_city(request, contact_id, city_id):
    contact = get_object_or_404(Contact, id=contact_id, created_by=request.user)
    city = get_object_or_404(CityContacts, id=city_id, contact=contact)
    city.delete()
    return redirect('modify_contact', contact_id=contact_id)


@must_loged_in(url='login')
def remove_address(request, contact_id, address_id):
    contact = get_object_or_404(Contact, id=contact_id, created_by=request.user)
    address = get_object_or_404(Address, id=address_id, contact=contact)
    address.delete()
    return redirect('modify_contact', contact_id=contact_id)


@must_loged_in(url='login')
def add_contact_view(request):
    if request.method == "POST":
        form_contact = ContactModelForm(request.POST, request.FILES)
        form_phone = PhonenumberModelForm(request.POST)
        form_country = CountrycontactModelForm(request.POST)
        form_city = CitycontactModelForm(request.POST)
        form_address = AddressModelForm(request.POST)

        if all([form_contact.is_valid(), form_phone.is_valid(), form_country.is_valid(), form_city.is_valid(),
                form_address.is_valid()]):
            contact = form_contact.save(commit=False)
            contact.created_by = request.user
            contact.save()

            country = form_country.save(commit=False)
            country.contact = contact
            country.save()

            city = form_city.save(commit=False)
            city.country = country
            city.contact = contact
            city.save()

            address = form_address.save(commit=False)
            address.city = city
            address.contact = contact
            address.save()

            phone = form_phone.save(commit=False)
            phone.contact = contact
            phone.save()

            return redirect('contacts')

        return redirect('add_contact')
    phone = PhonenumberModelForm()
    country = CountrycontactModelForm()
    city = CitycontactModelForm()
    address = AddressModelForm()
    contact = ContactModelForm()

    context = {
        'form_phone': phone,
        'form_country': country,
        'form_city': city,
        'form_address': address,
        'form_contact': contact,
    }
    return render(request, 'p_contacts/add_contact.html', context)


@must_loged_in(url='login')
def add_phone(request, contact_id):
    if request.method == "POST":
        phone = request.POST.get('phone')
        if phone:
            try:
                contact = Contact.objects.get(id=contact_id, created_by=request.user)
                phone_instance, created = PhoneNumber.objects.get_or_create(phone=phone)
                if Contact.objects.filter(id=contact.id, phone__phone=phone_instance.phone).exists():
                    return redirect('modify_contact', contact_id=contact_id)
                contact.phone.add(phone_instance)
                contact.save()
                return redirect('modify_contact', contact_id=contact_id)
            except Contact.DoesNotExist:
                return redirect('modify_contact', contact_id=contact_id)
        else:
            return redirect('modify_contact', contact_id=contact_id)
    else:
        return redirect('modify_contact', contact_id=contact_id)


@must_loged_in(url='login')
def add_country(request, contact_id):
    if request.method == "POST":
        country = request.POST.get('country')
        code = request.POST.get('code')
        if country:
            try:
                contact = Contact.objects.get(id=contact_id, created_by=request.user)
                country_instance, created = CountryContacts.objects.get_or_create(country=country, code=code)
                if Contact.objects.filter(id=contact.id, country__country=country_instance.country).exists():
                    return redirect('modify_contact', contact_id=contact_id)
                contact.country.add(country_instance)
                contact.save()
                return redirect('modify_contact', contact_id=contact_id)
            except Contact.DoesNotExist:
                return redirect('modify_contact', contact_id=contact_id)
        else:
            return redirect('modify_contact', contact_id=contact_id)
    else:
        return redirect('modify_contact', contact_id=contact_id)


@must_loged_in(url='login')
def add_city(request, contact_id):
    if request.method == "POST":
        city = request.POST.get('city')
        if city:
            try:
                contact = Contact.objects.get(id=contact_id, created_by=request.user)
                city_instance, created = CityContacts.objects.get_or_create(city=city)
                if Contact.objects.filter(id=contact.id, city__city=city_instance.country).exists():
                    return redirect('modify_contact', contact_id=contact_id)

                contact.city.add(city_instance)
                contact.save()
                return redirect('modify_contact', contact_id=contact_id)
            except Contact.DoesNotExist:
                return redirect('modify_contact', contact_id=contact_id)
        else:
            return redirect('modify_contact', contact_id=contact_id)
    else:
        return redirect('modify_contact', contact_id=contact_id)


@must_loged_in(url='login')
def add_address(request, contact_id):
    if request.method == "POST":
        address = request.POST.get('address')
        if address:
            try:
                contact = Contact.objects.get(id=contact_id, created_by=request.user)
                address_instance, created = Address.objects.get_or_create(address=address)
                if Contact.objects.filter(id=contact.id, address__address=address_instance.address).exists():
                    return redirect('modify_contact', contact_id=contact_id)
                contact.address.add(address_instance)
                contact.save()
                return redirect('modify_contact', contact_id=contact_id)
            except Contact.DoesNotExist:
                return redirect('modify_contact', contact_id=contact_id)
        else:
            return redirect('modify_contact', contact_id=contact_id)
    else:
        return redirect('modify_contact', contact_id=contact_id)


@must_loged_in(url='login')
def search_by_info(request):
    if request.method == "POST":
        finde = request.POST.get("finde", '').strip()
        if finde:
            # contacts = Contact.objects.annotate(search=SearchVector
            # ('name', 'email')).filter(
            #     search=finde)

            contacts = Contact.objects.filter(
                Q(name__icontains=finde) | Q(email__icontains=finde) | Q(phone__phone__icontains=finde) | Q(
                    city__city__icontains=finde) | Q(country__country__icontains=finde))
            html = render(request, "p_contacts/partials/contacts_p.html", {"contacts": contacts}).content.decode(
                "utf-8")
            return JsonResponse({
                "success": True,
                'html': html
            })
        contacts = Contact.objects.filter(created_by=request.user)
        html = render(request, "p_contacts/partials/contacts_p.html", {"contacts": contacts}).content.decode("utf-8")
        return JsonResponse({
            "success": True,
            "html": html
        })
    return JsonResponse({
        "success": False,
        "message": "Invalid request"
    })


@must_loged_in(url='login')
def search_date(request):
    if request.method == "POST":
        start_date = request.POST.get("start_date", '')
        end_date = request.POST.get("end_date", '')
        if start_date and end_date:
            contacts = Contact.objects.filter(
                Q(creat_date__gte=start_date) & Q(creat_date__lte=end_date)
            )
            html = render(request, "p_contacts/partials/contacts_p.html", {"contacts": contacts}).content.decode(
                "utf-8")
            return JsonResponse({
                "success": True,
                "html": html
            })
        return JsonResponse({
            "success": False,
            "message": "Invalid request"
        })
    return JsonResponse({
        "success": False,
        "message": "Invalid request"
    })


#=======================================================================================

class PaginationContact(PageNumberPagination):
    page_size = 2
    page_query_param = 'page_size'
    max_page_size = 20


class ContactViewSet(viewsets.ModelViewSet):
    queryset=Contact.objects.all().order_by('name')
    serializer_class = ContactSerializer
    permission_classes = [permissions.IsAuthenticated]
    pagination_class = PaginationContact


class UserViewset(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['get', 'post'], serializer_class=PasswordSerializer)
    def set_password(self, request, pk=None):
        user = self.get_object()
        if request.method == 'GET':
            serializer = self.get_serializer()
            return Response(serializer.data)
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            user.set_password(serializer.validated_data['password'])
            user.save()
            return Response({'status': 'password set'})
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



#-------------------------------------------------------

# # @csrf_exempt
# @api_view(['GET','POST'])
# def contact_api_list(request):
#     if request.method == 'GET':
#         contacts=Contact.objects.all()
#         serializer=ContactSerializer(contacts,many=True)
#         # return JsonResponse(serializer.data,safe=False)
#         return Response(serializer.data)
#     elif request.method == "POST":
#         data=JSONParser().parse(request)
#         serializers = ContactSerializer(data=data)
#         if serializers.is_valid():
#             serializers.save()
#             # return JsonResponse(serializers.data,status=201)
#             return Response(serializers.data,status=status.HTTP_201_CREATED)
#         # return JsonResponse(serializers.errors,status=400)
#         return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)
#
# # @csrf_exempt
# @api_view(['GET','PUT','DELETE'])
# def contact_api_detail(request,id):
#     try:
#         contact=Contact.objects.get(id=id)
#     except Contact.DoesNotExist:
#         return HttpResponse(status=404)
#
#     if request.method == 'GET':
#         serializer = ContactSerializer(contact)
#         # return JsonResponse(serializer.data)
#         return Response(serializer.data)
#
#     if request.method == "PUT":
#         data=JSONParser().parse(request)
#         serializer=ContactSerializer(contact,data=data)
#         if serializer.is_valid():
#             serializer.save()
#             # return JsonResponse(serializer.data)
#             return Response(serializer.data)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
#
#     if request.method == "DELETE":
#         contact.delete()
#         # return HttpResponse(status=204)
#         return Response(status=status.HTTP_204_NO_CONTENT)

#--------------------------------------------------------------

# class ContactApiList(APIView):
#     def get(self,request):
#         contacts=Contact.objects.all()
#         serializer=ContactSerializer(contacts,many=True)
#         return Response(serializer.data)
#     def post(self,request):
#         serializer=ContactSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_201_CREATED)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
#
# class ContactApiDetail(APIView):
#     def get_object(self,id):
#         try:
#             return Contact.objects.get(id=id)
#         except Contact.DoesNotExist:
#             raise Http404
#     def get(self,request,id):
#         contact=self.get_object(id=id)
#         serializer=ContactSerializer(contact)
#         return Response(serializer.data)
#     def put(self,request,id):
#         contact=self.get_object(id=id)
#         serializer=ContactSerializer(contact,data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
#     def delete(self,request,id):
#         contact=self.get_object(id=id)
#         contact.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

