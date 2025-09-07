from django.shortcuts import render
from django.http import JsonResponse
import json


def home(request):
    import requests
    import json
    news_api_request=requests.get("https://newsapi.org/v2/top-headlines?country=us&apiKey=005fef2938824efb95270b5ef1af74cc")
    api=json.loads(news_api_request.content)
    return render(request,'index.html',{'api':api})
