
from django.shortcuts import render, HttpResponse, redirect
from datetime import datetime
from home.models import Contact
from home.models import Login
from home.models import Teams
from home.models import Signup
from home.models import Upcomingmatch
from home.models import Merchandise
from home.models import Ticket
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib import messages
import warnings

from home.content import PRODUCTS, RESULTS, SQUAD




def to_int(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def upcoming_matches():
    """Matches from the database, numbered in the order they were added."""
    return [
        {
            "id": number,
            "team1": match.team1,
            "team2": match.team2,
            "ma_venue": match.ma_venue,
            "date": match.ma_date,
            "time": match.ma_time,
            "ma_desc": match.ma_desc,
        }
        for number, match in enumerate(Upcomingmatch.objects.order_by('pk'), start=1)
    ]


def booktick(request):
    matches = upcoming_matches()
    selected = to_int(request.POST.get('match') or request.GET.get('match'))
    if request.method == "POST":
        quantity = to_int(request.POST.get('quantity'))
        if selected not in [match["id"] for match in matches]:
            messages.error(request, "Choose a match from the list.")
        elif quantity is None or not 1 <= quantity <= 100:
            messages.error(request, "Enter between 1 and 100 tickets.")
        else:
            Ticket.objects.create(
                username=request.POST.get('username', ''),
                email=request.POST.get('email', ''),
                address=request.POST.get('address', ''),
                match=selected, quantity=quantity, date=datetime.today())
            messages.success(request, "Ticket request sent. We'll contact you by email.")
            return redirect('booktick')
    return render(request, 'booktick.html', {"matches": matches, "selected": selected})


def buy(request):
    selected = to_int(request.POST.get('item') or request.GET.get('item'))
    if selected not in [product["code"] for product in PRODUCTS]:
        selected = None
    if request.method == "POST":
        quantity = to_int(request.POST.get('quantity'))
        if selected is None:
            messages.error(request, "Choose an item from the list.")
        elif quantity is None or not 1 <= quantity <= 100:
            messages.error(request, "Enter a quantity between 1 and 100.")
        else:
            Merchandise.objects.create(
                username=request.POST.get('username', ''),
                email=request.POST.get('email', ''),
                address=request.POST.get('address', ''),
                match=selected, quantity=quantity, date=datetime.today())
            messages.success(request, "Order sent. We'll contact you by email.")
            return redirect('buy')
    return render(request, 'buy.html', {"products": PRODUCTS, "selected": selected})


def index(request):
    return render(request, 'index.html', {
        "results": RESULTS[:-4:-1],
        "squad": SQUAD,
        "products": PRODUCTS[:3],
    })



def gyt(request):
    if  request.method == "POST":
        team1 =  request.POST.get('team1')
        team2 = request.POST.get('team2')
        ma_venue= request.POST.get('venue')
        ma_time= request.POST.get('time')
        ma_desc= request.POST.get('desc')
        up = Upcomingmatch(team1=team1, team2=team2, ma_venue=ma_venue, ma_time=ma_time, ma_desc=ma_desc, date = datetime.today())
        up.save()
        
    return render(request, 'gyt.html', {"matches": upcoming_matches()})

def team(request):
    return render(request, 'team.html', {"squad": SQUAD})

def mapl(request):
    return render(request, 'mp.html', {"results": RESULTS[::-1]})

def login(request):
    if request.method == "POST":
         username =  request.POST.get('username')
         password =  request.POST.get('password')
         login = Login(username=username, password=password, date = datetime.today())
         login.save()
         messages.success(request, "Thanks. Accounts aren't active yet, so you haven't been logged in.")
         return redirect('login')
    return render(request, 'login.html')
    
def mas(request):
    return render(request, 'mas.html', {"products": PRODUCTS})

def tac(request):
    return render(request, 'tac.html')

def dis(request):
    return render(request, 'disclaimer.html')

def contact(request):
    if request.method == "POST":
         name =  request.POST.get('name')
         email =  request.POST.get('email')
         subject =  request.POST.get('subject')
         message =  request.POST.get('message')
         contact = Contact(name=name, email= email, subject=subject, message=message, date = datetime.today())
         contact.save()
         messages.success(request, "Message sent. Thanks for getting in touch.")
         return redirect('contact')
    return render(request, 'contact.html')

def pripo(request):
    return render(request, 'pripo.html')


def sign(request):
        if request.method == 'POST':
             username=request.POST.get('username')
             email=request.POST.get('email')
             password=request.POST.get('password')
             if password != request.POST.get('confirm-password'):
                 messages.error(request, "The passwords don't match.")
                 return render(request, "sign.html")
             signup  = Signup(username =username, email = email, password= password, confirmpassword=password, date = datetime.today())
             signup.save()
             messages.success(request, "Thanks for signing up. Accounts aren't active yet.")
             return redirect('sign')
        return render(request, "sign.html")
