from django.shortcuts import render
from .models import USERDETAILS
from google import genai
import os
from django.shortcuts import render
from dotenv import load_dotenv
import time
from google.api_core.exceptions import ServerError

# Create your views here.

def indexpageresponse(request):
    return render(request,'./index.html')

def createpageresponse(request):
    return render(request,'./create.html')

def welcomepageresponse(request):
    useremail=request.POST['Email']
    username=request.POST['UserName']
    usermobile=request.POST['Mobile']
    userpassword=request.POST['Password']
    userconfirm=request.POST['ConfirmPassword']

    obj=USERDETAILS()
    obj.EMAIL=useremail
    obj.USERNAME=username
    obj.MOBILE=usermobile
    obj.PASSWORD=userpassword
    obj.save()

    return render(request,'./welcome.html')

def verifypageresponse(request):
    return render(request,'./verify.html')

def updatepageresponse(request):
    Useremail=request.POST['UserEmail']
    try:
        obj=USERDETAILS.objects.get(EMAIL=Useremail)
    except:
        return render(request,'./verify.html',context={'error':'❌ Invalid Email Address... Please Enter Valid Email Address'})
    else:
        return render(request,'./resetpassword.html',context={'id':obj.id})


def resetpasswordresponse(request,id):
    userpassword=request.POST['password']
    userconfirmpassword=request.POST['confirmpassword']

    obj=USERDETAILS.objects.get(id=id)
    obj.PASSWORD=userpassword
    obj.save()

    return render(request,'./pwdsucess.html')

def loginpageresponse(request):
    Useremail=request.POST['UserEmail']
    Userpassword=request.POST['UserPassword']

    try:
        obj = USERDETAILS.objects.get(EMAIL=Useremail, PASSWORD=Userpassword)
    except:
        return render(request,'./index.html',context={'error':'❌ Invalid Email Address and Password... please Enter Valid Email and Password'})
    else:
        return render(request,'./mainpage.html',context={'username':obj.USERNAME,'id':obj.id})


load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Input Form Showing
def index(request):
    return render(request,'./mainpage.html')

def generate(request):
    if request.method == 'POST':
        topic = request.POST.get('topic')

        prompt = topic

        result = None
        error_message = None

        for attempt in range(3):
            try:
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )
                result =response.text
                break
            except Exception:
                if attempt <2:
                    time.sleep(2)
                else:
                    error_message ="Server is Busy Please Try After Some Time..."

        # Create history if it doesn't exist
        if 'chat_history' not in request.session:
            request.session['chat_history'] = []
        # Add the new answer to history
        if result:
            request.session['chat_history'].append({'question': topic, 'answer': result})
            request.session.modified = True 
        # Render the page with the history
        return render(request, './mainpage.html', context={
            'history': request.session.get('chat_history', []),
            'error': error_message
        })