import httplib2
import json
import os
from oauth2client.service_account import ServiceAccountCredentials

# 💡 强行屏蔽可能导致连接失败的 Windows 系统残留代理
# os.environ['NO_PROXY'] = 'www.googleapis.com'
# os.environ['http_proxy'] = ''
# os.environ['https_proxy'] = ''

def verify_now():
    # 1. 声明我们需要修改站点验证的 API Scope
    SCOPES = ['https://www.googleapis.com/auth/siteverification']
    KEY_FILE = 'credentials.json'
    
    if not os.path.exists(KEY_FILE):
        print(f"❌ 找不到 {KEY_FILE}，请确保它在当前目录下！")
        return

    try:
        # 2. 载入服务账号凭证
        credentials = ServiceAccountCredentials.from_json_keyfile_name(KEY_FILE, scopes=SCOPES)
        http = credentials.authorize(httplib2.Http())
        
        # 3. 构造请求体：我们要为独立域名博客注册验证
        # ⚠️ 注意：我们要注册的是整个网域所有权
        target_site = "https://web.blogx.de5.net/"
        api_endpoint = "https://www.googleapis.com/siteVerification/v1/webResource?verificationMethod=FILE"
        
        payload = {
            "site": {
                "identifier": target_site,
                "type": "SITE"
            }
        }
        
        print(f"📡 正在命令服务账号向谷歌底层数据库注册站点所有权...")
        response, content = http.request(
            api_endpoint, 
            method="POST", 
            body=json.dumps(payload),
            headers={'Content-Type': 'application/json'}
        )
        
        result = json.loads(content.decode('utf-8'))
        
        if response.status == 200:
            print("🎉【神迹发生】服务账号已成功反向将自己注册为该站点的 verifiedOwner！")
            print(json.dumps(result, indent=2))
        else:
            print(f"❌ 注册失败，状态码: {response.status}")
            print(json.dumps(result, indent=2))
            
            # 💡 重点提示：如果返回的是 400 且提示需要验证文件，说明我们需要把验证文件放到 Vercel 博客上
            if "required" in content.decode('utf-8').lower():
                print("\n💡 别慌！这说明谷歌要求进行标准的 HTML 文件验证。")
                print("请看下方返回的详情，它会给你一个文件名和一串验证字符串。")
                
    except Exception as e:
        print(f"💥 发生异常: {str(e)}")

if __name__ == "__main__":
    verify_now()