from django.shortcuts import render , redirect
from django.http import HttpResponse
from .models import Feature
from django.contrib import messages
from django.contrib.auth.models import User , auth


# Create your views here.

def index(request):
    return render(request, 'index1.html')


def index(request):
    context = {
        
        'name': 'Luiz',
        'age': 30,
        'nationality': 'Brazilian',  
    }
    return render(request, 'index1.html', context)

def counter(request):
    text = request.POST['text']
    amount_of_words = len(text.split())
    return render(request, 'counter.html', {'amount': amount_of_words}) 


def index(request):

# this above or this below
    # return render(request, 'index.html', {
    #     'feature1': feature1, 
    #     'feature2': feature2,
    #     'feature3': feature3,
    #     'feature4': feature4,
    #     'feature5': feature5,
    #     })   
    # return render(request, 'index.html', {'feature1': feature1})
    
    return render(request, 'index.html')


def index2(request):
    # feature1 = Feature()
    # feature1.id = 0
    # feature1.name = "Fast"
    # feature1.details = "My services are legitly fast."
    
    
    # feature2 = Feature()
    # feature2.id = 1
    # feature2.name = "Durable"
    # feature2.details = "My services last for a long time."
    
    
    # feature3 = Feature()
    # feature3.id = 2
    # feature3.name = "Reliable"
    # feature3.details = "My services are reliable and trustworthy."
    
    
    # feature4 = Feature()
    # feature4.id = 3
    # feature4.name = "Easy To Use"
    # feature4.details = "My services are user-friendly and easy to use."
    
    
    # feature5 = Feature()
    # feature5.id = 4
    # feature5.name = "Affordable"
    # feature5.details = "My services are affordable for everyone."
    
    
    # features =[feature1, feature2, feature3, feature4, feature5]
    
    features = Feature.objects.all()
    return render(request, 'index2.html', {'features': features})


def register(request):
    
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password2 =request.POST['password2']
        
        if password == password2:
            if User.objects.filter(email=email).exists():
                messages.info(request, "Email already taken")
                return redirect('register')
            elif User.objects.filter(username=username).exists():
                    messages.info(request, "Username already taken")
                    return redirect('login')
            else:
                user = User.objects.create_user(username=username, password=password2, email=email)
                user.save()
                messages.info(request, "User created successfully")
                return redirect('login')
        else:
            messages.info(request, "Passwords do not match")            
            return redirect('register')
    else:
        return render(request, 'register.html')
    
    
def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        
        user = auth.authenticate(username=username, password=password)
        
        if user is not None:
            auth.login(request, user)
            return redirect ('index2')
        else:
            messages.info(request, "Invalid credentials")
            return redirect('login')
    else:
        return render(request, 'login.html')
    
def logout(request):
    
    auth.logout(request)
    
    return redirect('index2')    

def post(request, pk):
    # post = Feature.objects.get(id=pk)
    return render(request, 'post.html', {'pk': pk})

def counter2(request):
    posts =[1,2,3,4,5,6,7,8,9,10,'tim','luiz','digi']
    return render(request, 'counter2.html', {'posts': posts})