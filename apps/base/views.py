from django.shortcuts import render
from django.http import JsonResponse
from apps.base.models import (
    Stat, FeatureSection, Feature, HeroSection,
    AboutSection, AboutValue, TeamMember,
    HowToOrderSection, HowToOrderStep, ContactInfo, ContactMessage,
    Destination, TicketSearch, Subscriber
)


def index(request):
    hero = HeroSection.objects.first()
    stats = Stat.objects.all()
    destinations = Destination.objects.all()
    order_section = HowToOrderSection.objects.first()
    order_steps = HowToOrderStep.objects.all()
    feature_section = FeatureSection.objects.first()
    features = Feature.objects.all()
    return render(request, 'index.html', locals())


def about(request):
    about_section = AboutSection.objects.first()
    about_values = AboutValue.objects.all()
    team_members = TeamMember.objects.all()
    return render(request, 'about.html', locals())


def contacts(request):
    contact_info = ContactInfo.objects.first()
    
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        
        if name and email and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                phone=phone,
                message=message
            )
            return JsonResponse({
                'status': 'success',
                'message': 'Спасибо! Мы свяжемся с вами в ближайшее время ✈'
            })
        return JsonResponse({
            'status': 'error',
            'message': 'Пожалуйста, заполните все обязательные поля.'
        }, status=400)
        
    return render(request, 'contacts.html', locals())

def search_tickets(request):
    if request.method == 'POST':
        origin = request.POST.get('origin')
        destination = request.POST.get('destination')
        date = request.POST.get('date')
        passengers = request.POST.get('passengers')
        if origin and destination and date and passengers:
            TicketSearch.objects.create(
                origin=origin,
                destination=destination,
                date=date,
                passengers=passengers
            )
            return JsonResponse({'status': 'success', 'message': 'Рейсы найдены! Мы свяжемся с вами.'})
        return JsonResponse({'status': 'error', 'message': 'Пожалуйста, заполните все поля.'}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Неверный метод.'}, status=405)

def subscribe(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        if email:
            Subscriber.objects.get_or_create(email=email)
            return JsonResponse({'status': 'success', 'message': 'Вы успешно подписались!'})
        return JsonResponse({'status': 'error', 'message': 'Пожалуйста, введите корректный email.'}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Неверный метод.'}, status=405)
