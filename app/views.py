from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
from app.models import*
from django.db.models.functions import Length

def insert_topic(request):
    tn=input('enter topic name')
    Tto=Topic.objects.get_or_create(topic_name=tn)
    if Tto[1]:
        QLTO=Topic.objects.all()
        d={'QLTO': QLTO}
        return render(request,'display_topics.html',d)
    else:
        return HttpResponse('Topic name is already present')
    
def insert_webpage(request):
    tn=input('enter topic name')
    LTo=Topic.objects.filter(topic_name=tn)
    
    if LTo:
        To=LTo[0]
        name=input('enter a name for webpage')
        url=input('enter a url')
        wo=Webpage.objects.get_or_create(topic_name=To,name=name,url=url)

        if wo[1]:
            QLWO=Webpage.objects.all()
            d={'QLWO': QLWO}
            return render(request,'display_webpages.html',d)
        else:
            return HttpResponse('Given input is already present')
    else:
        return HttpResponse('Given Topic name is not present in Topic Table')
    

def insert_AccessRecord(request):
    id_no= int(input('enter id no'))
    LWo=Webpage.objects.filter(id=id_no)
    
    if LWo:
        Wo=LWo[0]
        ath=input('enter a Author name for AccessRecord')
        date=input('enter a Date')
        ARo=AccessRecord.objects.get_or_create(name=Wo,author=ath,date=date)

        if ARo[1]:
            return HttpResponse('One Row is created in AccessRecord')
        else:
            return HttpResponse('Given input is already present')
    else:
        return HttpResponse('Given Topic name is not present in Webpage Table')
    




def display_topics(request):
    QLTO=Topic.objects.all()
    QLTO=Topic.objects.exclude(topic_name='Cricket') 
    d={'QLTO': QLTO}
    return render(request,'display_topics.html',d)

def display_webpages(request):
    '''QLWO=Webpage.objects.all()
    QLWO=Webpage.objects.filter(topic_name='Cricket')
    QLWO=Webpage.objects.all()[:2:]
    QLWO=Webpage.objects.all()[2:4:]
    QLWO=Webpage.objects.all()[2:5:2]
    QLWO=Webpage.objects.all()[::-1]
    QLWO=Webpage.objects.filter(id__in=(2,5))
    QLWO=Webpage.objects.filter(id__range=(2,5))
    QLWO=Webpage.objects.filter(id__gt=2)
    QLWO=Webpage.objects.filter(id__gte=3)
    QLWO=Webpage.objects.filter(name__startswith='d')
    QLWO=Webpage.objects.filter(name__endswith='d')
    QLWO=Webpage.objects.filter(name__contains='s')
    QLWO=Webpage.objects.filter(name__regex='^B\w*')'''
    QLWO=Webpage.objects.filter(url__isnull=False)

    d={'QLWO': QLWO}
    return render(request,'display_webpages.html',d)

def display_AccessRecord(request):
    #QLARO=AccessRecord.objects.all()
    #QLARO=AccessRecord.objects.all().order_by('-name')
    QLARO=AccessRecord.objects.all().order_by(Length('name').desc())
    d={'QLARO': QLARO}
    return render(request,'display_AccessRecord.html',d)
    
    

'''1. exclude(condition) is used to retrieve the  data which are not satisfy the given condition
   2. filter(condition) is used to retrieve the datas which are satisfy the given conditions
   3. get(condition) is used to retrieve the data which is satisfy the given conditions but if more than one condition get satisfy then get method through an error.
   4.order_by(ColName) is used to arrange the table data in ascending or Descending order :
        => if we use only order_by('colname') it arrange in ascending oredr 
        => if we use order_by('-colname') it arrange in decending order 
   5. Length() is a method of order_by() class ,it is used to arrange data of tables as per their length  '''


# def joinTopicWebpage(request):
#     QLTWO=Webpage.objects.select_related('topic_name').all()



# ............Update................

def update_webpage(request):
    # Webpage.objects.filter(name='Subhasree').update(url='https://subhasree.in')
    # Webpage.objects.filter(name='MSD').update(url='https://MSD.in')
    Webpage.objects.filter(name='Biswajit').update(topic_name='kho-kho')
    
    QLWO=Webpage.objects.all()

    d={'QLWO': QLWO}
    return render(request,'display_webpages.html',d)


def update_Accessrecord(request):
    LWO=Webpage.objects.filter(id=5)
    AccessRecord.objects.update_or_create(name=LWO[0],defaults={'author':'Sulekha','date':'1999-05-11'})
    QLARO=AccessRecord.objects.all()
    d={'QLARO': QLARO}
    return render(request,'display_AccessRecord.html',d)
   


# ............Delete ............

def delete_webpage(request):

    # Webpage.objects.filter(name='MSD').delete()
    Webpage.objects.filter(name='Subhasree').delete()

    QLWO=Webpage.objects.all()

    d={'QLWO': QLWO}
    return render(request,'display_webpages.html',d)


def delete_Accessrecord(request):
    AccessRecord.objects.all().delete()
    QLARO=AccessRecord.objects.all()
    d={'QLARO': QLARO}
    return render(request,'display_AccessRecord.html',d)
   


def Wish(request,n):
    return HttpResponse(f'Hey {n}... Good Afternoon')
