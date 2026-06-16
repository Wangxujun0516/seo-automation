import httplib2
import json
from oauth2client.service_account import ServiceAccountCredentials

def submit_url_to_google(target_url):
    # 1. 设定 Google Indexing API 的权限范围
    SCOPES = ['https://www.googleapis.com/auth/indexing']
    KEY_FILE = 'credentials.json' # 确保此文件在当前目录下

    try:
        # 2. 载入服务账号凭证并进行认证
        credentials = ServiceAccountCredentials.from_json_keyfile_name(KEY_FILE, scopes=SCOPES)
        http = credentials.authorize(httplib2.Http())

        # 3. 构建请求体 (Endpoint & Body)
        api_endpoint = "https://indexing.googleapis.com/v3/urlNotifications:publish"
        
        # 我们通知 Google 这个 URL 被更新了（如果是新页面也是用 URL_UPDATED）
        payload = {
            "url": target_url,
            "type": "URL_UPDATED"
        }
        
        # 4. 发送 POST 请求
        response, content = http.request(
            api_endpoint, 
            method="POST", 
            body=json.dumps(payload),
            headers={'Content-Type': 'application/json'}
        )
        
        # 5. 解析返回结果
        if response.status == 200:
            print(f"✅ 成功成功推送! Google 已接收该 URL: {target_url}")
            print(json.dumps(json.loads(content.decode('utf-8')), indent=2))
        else:
            print(f"❌ 推送失败，状态码: {response.status}")
            print(content.decode('utf-8'))

    except Exception as e:
        print(f"💥 运行出错: {str(e)}")

if __name__ == "__main__":
    # 填入你 Vercel 网站上的某个具体页面网址（比如你写的第一篇测试文章）
    test_url = "https://web.blogx.de5.net/" 
    submit_url_to_google(test_url)