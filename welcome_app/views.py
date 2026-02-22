import requests
import base64
from django.shortcuts import render
from django.conf import settings

def generator_view(request):
    image_url = None
    error = None
    user_idea = None

    business_style = """
    Style based on Ballorina Events: 
    elegant welcome stand arrangements, 
    pastel and neutral colors like white, pink, and gold, 
    lush organic balloon garlands, 
    romantic and classy event decoration,
    professional photography style
    """

    if request.method == "POST":
        user_idea = request.POST.get("idea")

        prompt = f"A realistic welcome stand design. {user_idea}. {business_style}. High quality event decoration photography."

        API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"
        headers = {"Authorization": f"Bearer {settings.HF_API_KEY}"}

        try:
            response = requests.post(API_URL, headers=headers, json={"inputs": prompt}, timeout=60)

            if response.status_code == 200:
                image_base64 = base64.b64encode(response.content).decode("utf-8")
                image_url = f"data:image/png;base64,{image_base64}"
            else:
                error = f"Error: {response.status_code} - {response.text}"

        except Exception as e:
            error = f"Something went wrong: {str(e)}"

    return render(request, "generator.html", {"image_url": image_url, "error": error, "user_idea": user_idea})