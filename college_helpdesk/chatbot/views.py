from django.shortcuts import render
from .models import ChatResponse

def chat(request):
    reply = ""

    if request.method == "POST":
        user_msg = request.POST.get("message").lower()
        responses = ChatResponse.objects.all()

        for r in responses:
            keywords = r.keyword.split(",")
            for k in keywords:
                if k.strip() in user_msg:
                    reply = r.response
                    break
            if reply:
                break

        if reply == "":
            reply = "Sorry, I couldn't understand. Please contact admin."

    return render(request, "chatbot.html", {"reply": reply})