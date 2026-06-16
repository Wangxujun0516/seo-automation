import httplib2
import json
import os
from oauth2client.service_account import ServiceAccountCredentials

# os.environ['NO_PROXY'] = 'www.googleapis.com'
# os.environ['http_proxy'] = ''
# os.environ['https_proxy'] = ''

def get_token_or_verify(action="GET_TOKEN"):
    SCOPES = ['https://www.googleapis.com/auth/siteverification']
    KEY_FILE = 'credentials.json'
    target_site = "https://web.blogx.de5.net/"
    
    credentials = ServiceAccountCredentials.from_json_keyfile_name(KEY_FILE, scopes=SCOPES)
    http = credentials.authorize(httplib2.Http())
    
    if action == "GET_TOKEN":
        # 💡 第一步：向谷歌索要验证 meta 标签或文件内容
        api_endpoint = f"https://www.googleapis.com/siteVerification/v1/token"
        payload = {
            "verificationMethod": "META", # 我们用 META 标签验证，最省事，不用建新文件
            "site": { "identifier": target_site, "type": "SITE" }
        }
        print("📡 正在向谷歌索要服务账号的专属验证 Meta 标签...")
        response, content = http.request(api_endpoint, method="POST", body=json.dumps(payload), headers={'Content-Type': 'application/json'})
        print(json.dumps(json.loads(content.decode('utf-8')), indent=2))
        
    elif action == "VERIFY":
        # 💡 第三步：塞好标签后，让谷歌去检查
        api_endpoint = "https://www.googleapis.com/siteVerification/v1/webResource?verificationMethod=META"
        payload = { "site": { "identifier": target_site, "type": "SITE" } }
        print("📡 正在通知谷歌检查网站上的 Meta 标签，激活所有权...")
        response, content = http.request(api_endpoint, method="POST", body=json.dumps(payload), headers={'Content-Type': 'application/json'})
        print(json.dumps(json.loads(content.decode('utf-8')), indent=2))

if __name__ == "__main__":
    # 先运行第一步：获取令牌
    # get_token_or_verify("GET_TOKEN")
    
    # 💡 提示：拿到令牌并在博客前端加好后，把上面那行注释掉，解开下面这行的注释运行第三步：
    get_token_or_verify("VERIFY")