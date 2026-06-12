import requests

# رابط تشغيل نموذج OmniFlow-v0.9 المتعدد المهام
API_URL = "https://api-inference.huggingface.co/models/jacklishufan/OmniFlow-v0.9"
HEADERS = {"Authorization": "Bearer YOUR_HF_TOKEN_HERE"}

def query_omniflow(payload):
    response = requests.post(API_URL, headers=HEADERS, json=payload)
    return response.content

print("برنامج تشغيل OmniFlow-v0.9 جاهز!")
