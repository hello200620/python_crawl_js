import requests,execjs,os
import asyncio,aiohttp,aiofiles


class Spider(object):
    #获取当前本地地址
    os_path = os.getcwd()
    def __init__(self):
        #请求头
        self.headers = headers = {
            'accept': '*/*',
            'accept-language': 'zh-CN,zh;q=0.9',
            'content-type': 'application/x-www-form-urlencoded',
            'nm-gcore-status': '1',
            'origin': 'https://music.163.com',
            'priority': 'u=1, i',
            'referer': 'https://music.163.com/search/',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
            'cookie': '_ntes_nnid=22a94af7742d74617657efacb90dd643,1779007454436; _ntes_nuid=22a94af7742d74617657efacb90dd643; Hm_lvt_1483fb4774c02a30ffa6f0e2945e9b70=1779007454; HMACCOUNT=A36F121ED9F10777; NMTID=00OG_w2XPtBkeCwG033poJgwz7JxSkAAAGeNRuO-g; WEVNSM=1.0.0; WNMCID=pnailt.1779007459044.01.0; WM_NI=VYJx2URcJRC%2FN%2Fn2yVN6KbURMA842QBCBn%2B%2BQ9cE1iFi8orP%2F3uUKq8%2BIayB8JbOogFxV7kq9HRkLcbgPHzjs7rlsFhKawbTF5h7HsQ%2B5P76mplR7v4TChFMZ%2FY4mYeKeDU%3D; WM_NIKE=9ca17ae2e6ffcda170e2e6ee91f47282b4fd8de97287928fa6c54b868f8f82cb7a87e7a3b7b7258eed96acc82af0fea7c3b92a96878699b15f92bd86b3c2258ef1a2d3fc5e8eea8583d85a8f9ff8d5b15b829d8e8faa2193e7ada6b46386b7f890f15cededbbb6ca7bfcf58782fc4afc96aeb0ee6d86a89ad8ea7bfb989e8ccf69a2b9a0a9f962b1e9be8df24eac95af98e16086eba8d8cb7993f5fbb1b63eafb0a4b3b67ef88c8d89c5479af197d5f053a795aba5d837e2a3; ntes_utid=tid._.VqzM3%252BmHvmlBAhBURVKTqUs3Vtvdy3oI._.0; sDeviceId=YD-IHTqjJnsbUlEElEBUQfCuA4nFs%2BI2ysd; WM_TID=Py%2F0tGFgEqBEUABEVAOGrV8yE4%2Bd3JKB; __snaker__id=lZwn0Oih5yHOi7do; __remember_me=true; NTES_YD_SESS=CaRS8grHS.CCR.3s83gzWkxRFR50iSg7v01jxL_Ux5S2JYRBJ0rMWQAxBFgwe0cikFYStN.rBLavQHhBuocIEgXhrG2c4GBgPCaGynzcNsplXmSJYhQGZa8UIjw7huCMKskLsKoWb2tf2evdgyBfU5KGhVZ4z2pE1xG72h4eTE.snVnIQPkhn3oWYbRTTXQUDxSPMeLdsNXyTfPDaMkJzTuf9y3GGN9hpHPpw1BG41Mgf; S_INFO=1779007576|0|0&60##|18656387690; P_INFO=18656387690|1779007576|1|music|00&99|null&null&null#anh&341800#10#0|&0|null|18656387690; __csrf=14bd8c3f7e750575955ead9917ff731f; MUSIC_U=00CA2327ADC0913CD17B56191E92B689B838284FB7AD53F731D39C53E83B31F68DC81C22E37B5445060185D3814DDD8B495DA1911CEEAB96A90CD96349BB4C08EDAC247614D4D0C54738472E3652910EDAD67113BA00E4C4CC82C9A65D8676FD0820BC32FE60514E5A129B37B840FE2390EC14CD125B726435BE24F462ABD3FB3E4AD1121BEE2D93A640F89D46E0FDE4CC16AAB662B6BCC5AC4DD4CE2B757978E90E68D0EFCBDE4360E2FAB135175F8372C6F15F79D340DA74AB1062755B864510F7212763BB18801A1E647FC5988DBC610F8A85C2B0019733F3F8C87A5523F31261C9C0287DB96BDC2578A9420A18715DBF3DF88B1022CA91E8660908A4B20A9F6E44042A1C3595795FC8A814B6069D7538F06F62C1872141236527078E67D85FE14B0CF568CD2AD08866C152A0E2797E0406DA9906973A4C296E94807A39497C332425D81A6210E09AF2AAA5247B96FF947973667E69A4B718E8F16B3F8A49114FCCF9B0B395EB9608B8593D1D14763905BBEF78F1FCD6B1A4C526254AEC8126E899389B526B0B37147E0349902A46DB; ntes_kaola_ad=1; playerid=50571315; JSESSIONID-WYYY=aNNv66TRWbqa9QfHxinIqGHJi2PcrwxIOH5nCcVFvAXwxU8sK%2FM3gx3VHW8b49YNt0YD2IMRW2tap2iyq3qSGyWRJ5ogN7nsXZZHIzucuDfPWibmO1wkIZ5s6%5CkbBOKjtJwbDv5oQ9nTEeBXMZxoYuJB%5CxhZ51IV3CRKoAhlGrf9dku3%3A1779009433734; _iuqxldmzr_=33; Hm_lpvt_1483fb4774c02a30ffa6f0e2945e9b70=1779007675; gdxidpyhxdE=wJNxeR7r5Ukr8eTPIQM%2FS4xTd0VO%2FGp0PESlmv%2Fx2Wzss4lTy%5CUE5xi34vS5Llm6iwgTbHaxDZAnnXgvNC%2BZu6b10mem%2BQjluyZ0r5Wb9Yih1wPkw%2BJsVrISIHJiJ%5CPMse3NRwgbk4JP7bATobhV9d97pEotq8OAUPW61D6j4l1rYkz%2F%3A1779009330382',
        }
        self.user_input=input('请输入查询参数')
        #下载目录
        self.download_path=os.getcwd()+f'/{self.user_input}/'
        if not os.path.exists(self.download_path):
            os.makedirs(self.download_path)

    async def parse_query_input(self):
        # 创建异步客户端会话
        async with aiohttp.ClientSession() as session:
            #地址
            url='https://music.163.com/weapi/cloudsearch/get/web'
            #请求行
            params = {
                'csrf_token': '14bd8c3f7e750575955ead9917ff731f',
            }
            #加密参数
            v_data={
                "hlpretag": "<span class=\"s-fc7\">",
                "hlposttag": "</span>",
                "refer": "tsweb",
                "s": self.user_input,
                "type": "1",
                "offset": '0',
                "total": "true",
                "limit": "30",
                "csrf_token": params['csrf_token']
            }
            #编译js获取加密参数
            with open("params加密.js",'r',encoding='utf-8') as f:
                ctx=execjs.compile(f.read())
                data=ctx.call("aef",v_data)
            resp = requests.post(
                url=url,
                params=params,
                headers=self.headers,
                data=data,
            ).json()
            #获取歌曲列表
            songs=resp['result']['songs']
            tasks=[]
            for song in songs:
                name=song['name']
                id=song['id']
                #异步下载
                download_url=self.parse_song_url(id,params)
                if not download_url:
                    print(f"{name}需要VIP,下载失败")
                    continue
                else:
                    tasks.append(self.parse_save_song(download_url,name,session))
            #收集异步下载任务
            await asyncio.gather(*tasks)

    def parse_song_url(self,id,params):
        #请求这个地址获取歌曲下载列表
        song_url='https://music.163.com/weapi/song/enhance/player/url/v1'
        #加密参数
        v1_data={
            "ids": f"[{id}]",
            "level": "exhigh",
            "encodeType": "aac",
            "csrf_token": params['csrf_token']
        }
        with open("params加密.js",'r',encoding='utf-8') as f:
            ctx=execjs.compile(f.read())
            data=ctx.call("aef",v1_data)
        response = requests.post(
            url=song_url,
            params=params,
            headers=self.headers,
            data=data
        ).json()
        #提取歌曲下载url
        song_download_url=response['data'][0]['url']
        return song_download_url

    async def parse_save_song(self,url,name,session):
        # 异步发送GET请求
        async with session.get(url) as resp:
            # 异步读取响应内容
            data = await resp.read()
        # 异步写入文件（aiofiles）
        file_path = f"{self.download_path}{name}.m4a"
        async with aiofiles.open(file_path, 'wb') as f:
            await f.write(data)
        print(f"{name}----保存成功")




if __name__ == '__main__':
    s=Spider()
    #启动异步下载
    asyncio.run(s.parse_query_input())