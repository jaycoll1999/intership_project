from django.db import connection
from django.http import HttpResponse
from django.shortcuts import redirect, render
from rest_framework.decorators import api_view

from examapp.models import Result, UserData, question

# Create your views here.
def showquestion(request):
    return render(request,'examapp/templates/q_operation.html')

@api_view(['GET'])
def showdata(request):
    return HttpResponse("{'id':101,'name':'Jaypal','age':30}")

def addquestion(request):
    qno=request.GET['qno']
    qtext=request.GET['qtext']
    answer=request.GET['answer']
    op1=request.GET['op1']
    op2=request.GET['op2']
    op3=request.GET['op3']
    op4=request.GET['op4']
    subject=request.GET['subject']
    question.objects.create(qno=qno,qtext=qtext,answer=answer,op1=op1,op2=op2,op3=op3,op4=op4,subject=subject)
    return render(request,'examapp/templates/q_operation.html',{'meassage':'Question Added Successfully'})

def viewquestion(request):
    qno=request.GET['qno']

    #select  *from userdata where qno=qno
    #it will return an object from question(model class)

    queobj=question.objects.get(qno=qno)
    return render(request,'examapp/templates/q_operation.html',{'userdb':queobj})

def updatequestion(request):
    qno=request.GET['qno']
    queobj=question.objects.filter(qno=qno)
    #this will update new changes in the database
    queobj.update(qtext=request.GET['qtext'],answer=request.GET['answer'],op1=request.GET['op1'],op2=request.GET['op2'],op3=request.GET['op3'],op4=request.GET['op4'],subject=request.GET['subject'])
    return render(request,'examapp/templates/q_operation.html',{'message':'Data Updated Successfully'})

def deletequestion(request):
    qno=request.GET['qno']
    question.objects.filter(qno=qno).delete()
    return render(request,'examapp/templates/q_operation.html',{'message':'Data deleted successfully'})

def displayallquestion(request):
    userdb=question.objects.all()
    return render(request,'examapp/templates/display.html',{'queobj':userdb})

def deletequestion1(request):
   if request.method == 'POST':
       qno=request.POST.get('qno')
       if qno:
           question.objects.filter(qno=qno).delete()
           return redirect('/examapp/displayallquestion/')
       else:
           return HttpResponse("Question number missing",status=400)
       return HttpResponse("Invalid request method",status=405)

def givemelogin(request):
    return render(request,'examapp/templates/login.html')

def givemeregister(request):
    return render(request,'examapp/templates/registration.html')

def givemenavigation(request):
    return render(request, "examapp/templates/quenavigation.html")


def register(request):
    userfrombrowser=request.GET['username'] #aaa
    pswrdfrombrowser=request.GET['password'] #aaa123
    phnofrombrowser=request.GET['phno'] #12345

    #the create method helps us to create an insert query
    UserData.objects.create(username=userfrombrowser,password=pswrdfrombrowser,phno=phnofrombrowser)
    print(connection.queries)
    #insert into userdata(username,password,mobno)values(userfrombrowser,pswdfrombrowser,mobnofrombrowser)
    return render(request,"examapp/templates/login.html",{"message":"You are registered successfully"})

def login(request):
    uname=request.GET["username"] #abc
    pswrd=request.GET["password"] #abc123
    request.session['usrnmdata']=uname   #abc
   
    try:
        # it is writing a select query to select the data from the table 
        # in return it is getting an object
        userobj=UserData.objects.get(username=uname)
        # select * from userdata where username=uname
    except:
        return render(request,"examapp/templates/login.html",{"message":"Wrong username"})

    if userobj.password==pswrd:
        request.session['answer']={}
        request.session['score']=0
        request.session['qno']=-1
        # queryset=Question.objects.filter(subject='maths').values
        # listofquestions=list(queryset)
        # request.session['listofquestions']=listofquestions
        return render(request,"examapp/templates/subject.html",{"message":"You have logged in successfully. Welcome "+uname})
    else:
        #we will give him wrong input message and stay page
        return render(request,"examapp/templates/login.html",{"message":"Wrong password"})
    

def starttest(request):
    request.session['subject']=request.GET['subject']
    queryset=question.objects.filter(subject=request.GET['subject']).values()
    listofquestions=list(queryset)
    request.session['listofquestions']=listofquestions
    return render(request,'examapp/templates/quenavigation.html',{'question':listofquestions[0]})    

    
def nextquestion(request):
    allquestions=request.session['listofquestions']
    questionindex=request.session['qno']

    if 'op' in request.GET:
        allanswers=request.session['answer']
        allanswers[request.GET['qno']]=[request.GET['qno'],request.GET['qtext'],request.GET['answer'],request.GET['op']]
        #allanswer[1]=[1,2+2,4,7]   allanswers[2]=[2,4+7,11,3]
        #allanswer{1:[1,2+2,4,7],2:[2,4+7,11,3]}
    if (questionindex<len(allquestions)):
        request.session['qno']=request.session['qno']+1
        quesstion=allquestions[request.session['qno']]
    else:
        return render(request,'examapp/templates/quenavigation.html',{'message':'press previous or end exam'})

    return render(request,'examapp/templates/quenavigation.html',{'question':quesstion})

def previousquestion(request):
    allquestions=request.session['listofquestions']
    questionindex=request.session['qno']
    if 'op' in request.GET:
        allanswers=request.session['answer']
        allanswers[request.GET['qno']]=[request.GET['qno'],request.GET['qtext'],request.GET['answer'],request.GET['op']]
        #allanswer[1]=[1,2+2,4,7]   allanswers[2]=[2,4+7,11,3]
        #allanswer{1:[1,2+2,4,7],2:[2,4+7,11,3]}
    if (questionindex > 0):
        request.session['qno']=request.session['qno']-1
        quesstion=allquestions[request.session['qno']]
    else:
        return render(request,'examapp/templates/quenavigation.html',{'message':'press next'})
    return render(request,'examapp/templates/questionnavigation.html',{'question':quesstion})


def endexam(request):
    if 'op' in request.GET:
        allanswers=request.session['answer']
        allanswers[request.GET['qno']]=[request.GET['qno'],request.GET['qtext'],request.GET['answer'],request.GET['op']]
        #allanswer[1]=[1,2+2,4,7]   allanswers[2]=[2,4+7,11,3]
        #allanswer{1:[1,2+2,4,7],2:[2,4+7,11,3]}

        responses=request.session['answer']

        allresponses=responses.values()

        for ans in allresponses:
            print(f'the correct ans is {ans[2]} and the answer given by you is {ans[3]}')
            if ans[2]==ans[3]:
                request.session['score']=request.session['score']+1
            finalscore=request.session['score']

        try:
            Result.objects.create(username=request.session['usrnmdata'],subject=request.session['subject'],marks=request.session['score'])
            return render(request,'examapp/templates/score.html',{'finalscore':finalscore,'responses':allresponses})
        except:

            return render(request,'examapp/templates/login.html',{'message':'use another user'})