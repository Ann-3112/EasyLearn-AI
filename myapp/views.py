import datetime
import os

from django.conf import settings
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse
from django.shortcuts import render, redirect

# Create your views here.
from myapp.models import *

try:
    import yake
except ImportError:
    yake = None

QA_PIPELINE = None
SUMMARIZER = None


def get_qg_pipeline():
    global QA_PIPELINE
    if QA_PIPELINE is None:
        from myapp.pipelines import pipeline as create_pipeline
        QA_PIPELINE = create_pipeline("question-generation")
    return QA_PIPELINE


def get_summarizer():
    global SUMMARIZER
    if SUMMARIZER is None:
        from transformers import pipeline as create_pipeline
        SUMMARIZER = create_pipeline("summarization")
    return SUMMARIZER


def admin_login(request):
    return render(request,"index.html")


def admin_login_post(request):
    username=request.POST['textfield']
    password=request.POST['textfield2']
    res=Login.objects.filter(username=username,password=password)
    if res.exists():
        res1 = Login.objects.get(username=username, password=password)
        if res1.type == "admin":
            request.session['lid'] = res1.id
            return HttpResponse('''<script>alert('Login Successfully');window.location="/admin_home"</script>''')
        if res1.type == "tutor":
            request.session['lid'] = res1.id
            return HttpResponse('''<script>alert('Login Successfully');window.location="/tutor_home"</script>''')
        if res1.type == "student":
            request.session['lid'] = res1.id
            return HttpResponse('''<script>alert('Login Successfully');window.location="/stud_home"</script>''')

        else:
            return HttpResponse('''<script>alert('User Not Found');window.location="/"</script>''')
    else:
        return HttpResponse('''<script>alert('Invalid');window.location="/"</script>''')


def admin_view_tutor_and_verify(request):
    res=Tutor.objects.filter(LOGIN__type="pending")
    return render(request,"admin/view  tutor approve_reject.html",{"data":res})

def admin_approve_tutor(request,id):
    Login.objects.filter(id=id).update(type="tutor")
    return redirect("/admin_view_tutor_and_verify")

def admin_reject_tutor(request, id):
    Login.objects.filter(id=id).update(type="tutor")
    return redirect("/admin_view_tutor_and_verify")

def admin_view_approved_tutor(request):
    res = Tutor.objects.filter(LOGIN__type="tutor")
    return render(request,"admin/view approved tutor.html",{"data":res})

def admin_view_rejected_tutors(request):
    res = Tutor.objects.filter(LOGIN__type="rejected")
    return render(request,"admin/view rejected tutor.html",{"data":res})



def admin_view_students(request):
    res=Student.objects.all()
    return render(request,"admin/view students.html",{"data":res})

def admin_view_complaint_and_send_reply(request):

    res=Complaint.objects.all()
    l=[]
    for i in res:
        if i.type == "tutor":
            tt=Tutor.objects.get(LOGIN__id=i.LOGIN.id)
            l.append({"id":tt.id,"name":tt.name,"cid":i.id,"complaint":i.complaint,"date":i.date,"reply":i.reply,"type":i.type})
        elif i.type == "student":
            tt = Student.objects.get(LOGIN__id=i.LOGIN.id)
            l.append({"id": tt.id, "name": tt.name,"cid":i.id, "complaint": i.complaint, "date": i.date, "reply": i.reply,
                      "type": i.type})
    return render(request,"admin/view complaint and send reply.html",{"data":l})

def admin_view_complaint_and_send_reply_post(request):
    types=request.POST['select']
    print(types)
    if types == "tutor":
        res = Complaint.objects.filter(type="tutor")
        l = []
        for i in res:
            tt = Tutor.objects.get(LOGIN__id=i.LOGIN.id)
            l.append({"id": tt.id, "name": tt.name,"cid":i.id, "complaint": i.complaint, "date": i.date, "reply": i.reply,
                      "type": i.type})
    else:
        res = Complaint.objects.filter(type="student")
        l = []
        for i in res:
            tt = Student.objects.get(LOGIN__id=i.LOGIN.id)
            l.append({"id": tt.id, "name": tt.name,"cid":i.id, "complaint": i.complaint, "date": i.date, "reply": i.reply,
                      "type": i.type})

    return render(request, "admin/view complaint and send reply.html", {"data": l})


def admin_send_reply(request, id):
    return render(request,"admin/send reply.html", {'id':id})

def admin_send_reply_post(request, id):
    reply=request.POST['textarea']
    res=Complaint.objects.get(id=id)
    res.reply=reply
    res.save()
    return HttpResponse('''<script>alert('Successfully replied');window.location="/admin_view_complaint_and_send_reply/"</script>''')

def admin_view_feedback(request):
    res = Feedback.objects.all()
    l = []
    for i in res:
        if i.type == "tutor":
            tt = Tutor.objects.get(LOGIN__id=i.LOGIN.id)
            l.append({"id": tt.id, "name": tt.name, "feedback": i.feedback, "date": i.date,
                      "type": i.type})
        elif i.type == "student":
            tt = Student.objects.get(LOGIN__id=i.LOGIN.id)
            l.append({"id": tt.id, "name": tt.name, "feedback": i.feedback, "date": i.date,
                      "type": i.type})
    return render(request,"admin/view feedback.html",{"data":l})

def admin_add_subject(request):
    return render(request,"admin/add subject.html")

def admin_add_subject_post(request):
    subject=request.POST['textfield']
    obj=Subject()
    obj.subject=subject
    obj.save()
    return HttpResponse('''<script>alert('Added Successfully');window.location="/admin_home/"</script>''')

def admin_view_subject(request):
    res=Subject.objects.all()
    return render(request,"admin/view subject.html",{"data":res})

def admin_delete_subject(request,id):
    res=Subject.objects.get(id=id)
    res.delete()
    return redirect("/admin_view_subject")

def admin_view_review_rating_tutor(request, id):
    res=Review.objects.filter(TUTOR_id=id)
    return render(request,"admin/view review rating tutor.html",{"data":res})

def admin_view_tutor_selected_subject(request, id):
    res=SelectedSubject.objects.filter(TUTOR_id=id)
    return render(request,"admin/view tutor selected subject.html", {"data":res})


def admin_view_shared_notes(request,id):
    res=Notes.objects.filter(SUB_LIST_id=id)
    return render(request,"admin/view shared notes.html",{"data":res})

def admin_home(request):
    return render(request,"admin/index.html")


def redirect_index(request, path):
    return redirect(f"/{path}/")

# ==============================================================
def tutor_home(request):
    return render(request, 'Tutor/tutor_home.html')

def view_profile(request):
    stf = Tutor.objects.get(LOGIN=request.session['lid'])
    return render(request,"Tutor/view_profile.html", {'data': stf})

def update_profile(request):
    try:
        img = request.FILES['fileField']
        dt = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
        upload_dir = os.path.join(settings.BASE_DIR, 'myapp', 'static', 'image')
        fs = FileSystemStorage(location=upload_dir, base_url='/static/image/')
        filename = fs.save(dt + '.jpg', img)
        path = fs.url(filename)
        nme = request.POST['textfield']
        eml = request.POST['textfield2']
        ph = request.POST['textfield3']
        exp = request.POST['textfield4']
        qal = request.POST['textfield5']
        Tutor.objects.filter(LOGIN=request.session['lid']).update(
            name=nme,
            email=eml,
            phone=ph,
            experience=exp,
            qualification=qal,
            image=path
        )
        return HttpResponse('''<script>alert('Updated Successfully');window.location="/view_profile"</script>''')
    except Exception as e:
        nme = request.POST['textfield']
        eml = request.POST['textfield2']
        ph = request.POST['textfield3']
        exp = request.POST['textfield4']
        qal = request.POST['textfield5']
        Tutor.objects.filter(LOGIN=request.session['lid']).update(
            name=nme,
            email=eml,
            phone=ph,
            experience=exp,
            qualification=qal,
        )
        return HttpResponse('''<script>alert('Updated Successfully');window.location="/view_profile"</script>''')


def view_subject(request):
    stf = Subject.objects.all()
    return render(request,"Tutor/view subject.html", {'data': stf})

def add_to_list(request, id):
    obj = SelectedSubject()
    obj.SUBJECT = Subject.objects.get(id=id)
    obj.TUTOR = Tutor.objects.get(LOGIN=request.session['lid'])
    obj.save()
    return HttpResponse('''<script>alert('added Successfully');window.location="/view_subject"</script>''')


def view_selected_subjects(request):
    stf = SelectedSubject.objects.filter(TUTOR__LOGIN_id=request.session['lid'])
    return render(request,"Tutor/view selected subjects.html", {'data': stf})

def add_notes(request,id):
    return render(request,"Tutor/add_notes.html", {'id': id})


def add_notes_post(request,id):
    tit = request.POST['textfield']
    fil = request.FILES['fileField']
    dt = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    upload_dir = os.path.join(settings.BASE_DIR, 'myapp', 'static', 'image')
    fs = FileSystemStorage(location=upload_dir, base_url='/static/image/')
    filename = fs.save(dt + '.pdf', fil)
    path = fs.url(filename)
    obj = Notes()
    obj.date = datetime.datetime.now().strftime('%Y-%m-%d')
    obj.title = tit
    obj.file = path
    obj.SUB_LIST = SelectedSubject.objects.get(id=id)
    obj.save()
    return HttpResponse('''<script>alert('Notes Added Successfully');window.location="/view_selected_subjects"</script>''')


def view_notes(request,id):
    res=Notes.objects.filter(SUB_LIST_id=id)
    return render(request,"Tutor/view_notes.html",{"data":res})

def delete_notes(request,id):
    Notes.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Notes Deleted Successfully');window.location="/view_selected_subjects"</script>''')



def send_complaint(request):
    return render(request,"Tutor/send_complaint.html")


def send_complaint_post(request):
    comp=request.POST['textarea']
    obj = Complaint()
    obj.date=datetime.datetime.now().strftime('%Y-%m-%d')
    obj.complaint = comp
    obj.type = 'tutor'
    obj.LOGIN = Login.objects.get(id=request.session['lid'])
    obj.reply='pending'
    obj.save()
    return HttpResponse('''<script>alert('complaint sended Successfully');window.location="/send_complaint"</script>''')



def view_complaint_and_reply(request):
    des=Complaint.objects.filter(LOGIN=request.session['lid'])
    return render(request, "Tutor/view complaint and reply.html",{"data":des})


def send_feedback(request):
    return render(request,"Tutor/send_feedback.html")

def send_feedback_post(request):
    feed=request.POST['textarea']
    obj = Feedback()
    obj.date=datetime.datetime.now().strftime('%Y-%m-%d')
    obj.feedback = feed
    obj.type = 'tutor'
    obj.LOGIN = Login.objects.get(id=request.session['lid'])
    obj.save()
    return HttpResponse('''<script>alert('feedback sended Successfully');window.location="/send_feedback"</script>''')

def clear_doubts(request):
    ser=Doubts.objects.filter(SUB_LIST__TUTOR__LOGIN=request.session['lid'])
    return render(request,"Tutor/clear_doubts.html",{'data':ser})

def send_answer(request, id):
    return render(request,"Tutor/clear_doubt.html", {'id': id})

def send_answer_post(request, id):
    rpy = request.POST['textarea']
    Doubts.objects.filter(id=id).update(reply=rpy)
    return HttpResponse('''<script>alert('replied Successfully');window.location="/clear_doubts"</script>''')




def regestration(request):
    return render(request,"Tutor/regestration.html")

def regestration_post(request):
    img = request.FILES['fileField']
    dt = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    upload_dir = os.path.join(settings.BASE_DIR, 'myapp', 'static', 'image')
    fs = FileSystemStorage(location=upload_dir, base_url='/static/image/')
    filename = fs.save(dt + '.jpg', img)
    path = fs.url(filename)
    nme = request.POST['textfield']
    eml = request.POST['textfield2']
    ph = request.POST['textfield3']
    exp = request.POST['textfield4']
    qal = request.POST['textfield5']
    pss = request.POST['textfield6']
    log = Login()
    log.username = eml
    log.password = pss
    log.type = 'pending'
    log.save()
    obj = Tutor()
    obj.name = nme
    obj.email = eml
    obj.phone = ph
    obj.experience = exp
    obj.qualification = qal
    obj.image = path
    obj.LOGIN = log
    obj.save()
    return HttpResponse('''<script>alert('Registered Successfully');window.location="/"</script>''')

def allocate_subject(request, id):
    s=Subject.objects.all()
    return render(request,"admin/allocate subject.html",{'data':s, 'id':id})


def subject_to_tutor(request, sid, tid):
    obj = SelectedSubject()
    obj.SUBJECT = Subject.objects.get(id=sid)
    obj.TUTOR = Tutor.objects.get(id=tid)
    obj.save()
    return  HttpResponse('''<script>alert('Allocated Successfully');window.location="/admin_view_approved_tutor"</script>''')

##############################################      STUDENT

def stud_home(request):
    return render(request,'student/index.html')

def stud_registration(request):
    return render(request, "student/registration.html")

def stud_registration_post(request):
    name=request.POST["textfield"]
    gend=request.POST["radio"]
    phn=request.POST["textfield2"]
    mail=request.POST["textfield4"]
    pswrd=request.POST["textfield3"]
    log = Login()
    log.username = mail
    log.type = 'student'
    log.password = pswrd
    log.save()

    obj = Student()
    obj.LOGIN = log
    obj.name = name
    obj.gender=gend
    obj.phone=phn
    obj.email=mail
    obj.password=pswrd
    obj.save()
    return HttpResponse('''<script>alert('Registered Successfully');window.location="/"</script>''')



def stud_send_complaint(request):
    return render(request,"student/send compliant.html")

def stud_send_complaint_post(request):
    cmplnt=request.POST["textarea"]
    obj=Complaint()
    obj.complaint=cmplnt
    obj.date=datetime.datetime.now().strftime("%Y-%m-%d")
    obj.reply="pending"
    obj.type="student"
    obj.LOGIN_id=request.session['lid']
    obj.save()
    return HttpResponse('''<script>alert('complaint sent Successfully');window.location="/stud_home"</script>''')



def stud_send_doubts(request, id):
    return render(request,"student/send doubts.html", {'id': id})

def stud_send_doubts_post(request, id):
    dbt=request.POST["textarea"]
    obj = Doubts()
    obj.date = datetime.datetime.now().date()
    obj.doubt = dbt
    obj.reply = 'pending'
    obj.STUDENT = Student.objects.get(LOGIN=request.session['lid'])
    obj.SUB_LIST = SelectedSubject.objects.get(id=id)
    obj.save()
    return HttpResponse('''<script>alert('Send Doubt Successfully');window.location="/stud_home"</script>''')

def stud_send_feedback(request):
    return render(request,"student/send feedback.html")

def stud_send_feedback_post(request):
    feedbck=request.POST["textarea"]
    obj=Feedback()
    obj.date = datetime.datetime.now().strftime('%Y-%m-%d')
    obj.feedback = feedbck
    obj.type = 'student'
    obj.LOGIN = Login.objects.get(id=request.session['lid'])
    obj.save()
    return  HttpResponse('''<script>alert('Feedback send Successfully');window.location="/stud_home"</script>''')

def stud_view_subjects(request):
    sub=Subject.objects.all()
    return render(request,"student/view subject.html",{'data': sub})

def my_subject(request):
    sub=MySubject.objects.filter(STUDENT__LOGIN=request.session['lid'])
    return render(request,"student/my subject.html",{'data': sub})

def stud_delete_mysubject(request, id):
    MySubject.objects.get(id=id).delete()
    return redirect("/my_subject")

def stud_send_rating(request):
    return render(request,"student/send rating.html")

def stud_send_rating_post(request):
    ratng=request.POST["textarea"]
    return render(request,"student/send rating.html")

def stud_send_review(request, id):
    return render(request,"student/send review.html", {'id':id})

def stud_send_review_post(request, id):
    review=request.POST["textarea"]
    rate=request.POST["select"]
    obj = Review()
    obj.date = datetime.datetime.now().strftime('%Y-%m-%d')
    obj.review = review
    obj.rating = rate
    obj.type = 'student'
    obj.TUTOR_id = id
    obj.STUDENT=Student.objects.get(LOGIN_id=request.session['lid'])
    obj.save()
    return  HttpResponse('''<script>alert('Review send Successfully');window.location="/stud_home"</script>''')


def stud_view_feedback(request):
    res=Feedback.objects.all()
    data=[]
    for i in res:
        if i.type == "tutor":
            obj=Tutor.objects.get(LOGIN=i.LOGIN)
            data.append({'date':i.date, 'feedback':i.feedback, 'type':i.type, 'name':obj.name})
        else:
            obj=Student.objects.get(LOGIN=i.LOGIN)
            data.append({'date':i.date, 'feedback':i.feedback, 'type':i.type, 'name':obj.name})
    return render(request,"student/view feedback.html", {'data':data})


def stud_view_notes_and_download(request, id):
    res = Notes.objects.filter(SUB_LIST=id)
    return render(request,"student/view notes and download.html",{'data': res})

def stud_view_profile_and_edit(request):
    res=Student.objects.get(LOGIN_id=request.session['lid'])
    return render(request,"student/view profile and edit.html",{'data': res})

def stud_view_profile_and_edit_post(request):
    nam=request.POST['textfield']
    gend=request.POST['radio']
    phn=request.POST['textfield2']
    em=request.POST['textfield3']
    res = Student.objects.get(LOGIN_id=request.session['lid'])
    res.name=nam
    res.phone=phn
    res.email=em
    res.gender=gend
    res.save()
    return HttpResponse('''<script>alert('profile updated Successfully');window.location="/stud_home"</script>''')


def stud_view_reply(request):
    return render(request,"student/view reply.html")

def stud_view_tutor(request, id):
    var = SelectedSubject.objects.filter(SUBJECT=id)
    return render(request,"student/view tutor.html", {'data': var})

def stud_view_rating(request, id):
    ret  = Review.objects.filter(TUTOR=id)
    data=[]
    for i in ret:
        data.append({'date':i.date, 'name':i.STUDENT.name, 'rating':int(i.rating)*"*", 'nr':"*"*(5-int(i.rating)), 'review':i.review})
    return render(request,"student/view review rating tutor.html",{'data':data})

def stud_select_subject(request ,id):
    obj = MySubject()
    obj.SELECTED_SUBJECT = SelectedSubject.objects.get(id=id)
    obj.STUDENT = Student.objects.get(LOGIN=request.session['lid'])
    obj.save()
    return  HttpResponse('''<script>alert('Selected Successfully');window.location="/stud_home"</script>''')


def stud_view_reply_doubt(request, id):
    d = Doubts.objects.filter(STUDENT__LOGIN=request.session['lid'],SUB_LIST_id=id).order_by("-id")
    return render(request,"student/view reply doubt.html", {'data': d})


####################            MAIN ALGORITHM


# @app.route('/tutor_alg')
def user_alg(request):
    return render(request,'student/alg.html')

def summ(txt):
    summarizer = get_summarizer()
    summarized = summarizer(txt, min_length=75, max_length=300)
    return summarized


def user_alg_post(request):
    message=request.POST['textarea']
    language = "en"
    max_ngram_size = 1
    deduplication_threshold = 0.9
    numOfKeywords = 5
    if yake is None:
        import re

        words = re.findall(r"\w+", message.lower())
        freq = {}
        for word in words:
            if len(word) > 2:
                freq[word] = freq.get(word, 0) + 1
        keywords = sorted(freq.items(), key=lambda item: (-item[1], item[0]))[:numOfKeywords]
    else:
        custom_kw_extractor = yake.KeywordExtractor(lan=language, n=max_ngram_size,
                                                     dedupLim=deduplication_threshold, top=numOfKeywords,
                                                     features=None)
        keywords = custom_kw_extractor.extract_keywords(message)
    # wikipedia.set_lang("hi")

    wikicontent=[]



    g=message

    for i in keywords:
        print(i[0])
        try:
            from wikipedia import wikipedia
            s = wikipedia.summary(str(i[0]))
            print(s)

            s=str(s).replace("'","")
            s=str(s).replace('"',"")
            s=str(s).replace(';',"")

            # g= g +s
            wikicontent.append(s)
        except:
            wikicontent.append("")
            print("error")

    g = str(g).replace("'", "")
    g = str(g).replace('"', "")
    g = str(g).replace(';', "")
    print(g)
    qa = get_qg_pipeline()
    s = qa(g)
    print('aaa', s)

    import os
    import docx
    d = ""
    m = 1
    for i in s:
        d = d + str(m) + "." + i['question'] + "\n" + "Answer: " + i['answer'] + "\n\n\n\n";
        m = m + 1
    save_path = r"C:\Users\USER\PycharmProjects\easylearn\media\QnA\\"
    save_path2 = r"C:\Users\USER\PycharmProjects\easylearn\media\recording\\"



    # for each in result:
    import time
    time = str(time.time())
    finalpath = (save_path+time)
    # finalpath = (os.path.join(save_path, time))
    finalpath2 = finalpath + ".docx"
    mydoc = docx.Document()
    mydoc.add_paragraph(d)
    # mydoc.add_paragraph((s.replace('\x00','')))
    mydoc.save(finalpath2)

    sm=summ(g)

    docfile= "/media/QnA/"+time+".docx"

    import gtts
    # from playsound import playsound

    # make a request to google to get synthesis
    t1 = gtts.gTTS(sm[0]['summary_text'])
    from datetime import  datetime
    fname= datetime.now().strftime("%Y%m%d%H%M%S")+".mp3"
     # save the audio file

    date=datetime.now().strftime("%Y%m%d-%H%M%S")+fname
    t1.save(os.path.join(recording_dir, fname))

    reco="/media/recording/"+fname


    qry = uploads()
    qry.voicefilename =reco
    qry.qafilename =docfile
    from datetime import datetime
    qry.date = datetime.now().strftime("%Y-%m-%d")
    qry.LOGIN_id = request.session['lid']
    qry.save()

    return render(request,"student/alg_result.html",{'data':keywords, 'wikicontent':wikicontent, 'qa':s, 'sm':sm, 'audio':reco})



# @app.route('/tutor_file_upload_post', methods=['POST'])
def user_file_upload_post(request):
    from datetime import datetime
    file=request.FILES['file']
    date=datetime.now().strftime("%Y%m%d-%H%M%S")+file.name
    upload_dir = os.path.join(settings.MEDIA_ROOT, 'uploaded_file')
    os.makedirs(upload_dir, exist_ok=True)
    fs = FileSystemStorage(location=upload_dir, base_url='/media/uploaded_file/')
    filename = fs.save(date, file)
    path = fs.url(filename)

    full_path = os.path.join(upload_dir, filename)

    if '.pdf' in file.name:
        import PyPDF2
        pdfFileObj = open(full_path, 'rb')
        pdfReader = PyPDF2.PdfReader(pdfFileObj)
        pageObj = pdfReader.pages[0]
        print(pageObj.extract_text())
        text=pageObj.extract_text()
        pdfFileObj.close()
        return render(request,'student/alg.html',{'data':text})

    elif '.docx' in file.name:
        import docx

        doc = docx.Document(full_path)
        allText = ""
        for docpara in doc.paragraphs:
            allText= allText+ docpara.text
        print(allText)
        return render(request,'student/alg.html',{'data':allText})
    return HttpResponse('''<script>alert("File format not supported");window.location="/myapp/user_alg/"</script>''')
