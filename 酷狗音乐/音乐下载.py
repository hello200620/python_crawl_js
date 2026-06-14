import aiofiles
import aiohttp
import asyncio
import requests,time,hashlib,json,os

class Spider(object):
    #获取当前的本地地址
    os_path=os.getcwd()
    #初始化
    def __init__(self):
        #请求体
        self.headers = {
            'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
            'cookie':'kg_mid=d307c92f8e09c016ecf4eb580a27a84f; Hm_lvt_aedee6983d4cfc62f509129360d6bb3d=1778917562; HMACCOUNT=D8634C54539551EA; kg_dfid=4XVdhV2Zt3ti00qP5z270hF6; kg_dfid_collect=d41d8cd98f00b204e9800998ecf8427e; kg_mid_temp=d307c92f8e09c016ecf4eb580a27a84f; KuGoo=KugooID=1058779561&KugooPwd=F3219AF0B3CCB17D0FE1B96208D9F190&NickName=%u98ce%u96e8%u65e0%u963b&Pic=http://imge.kugou.com/kugouicon/165/20170422/20170422112743994345.jpg&RegState=1&RegFrom=&t=db1d42c79ebe4222bc8b3c282d73cd3c7c3205fb54e7b0d0a518bd310734c76a&a_id=1014&ct=1778922380&UserName=%u006b%u0067%u006f%u0070%u0065%u006e%u0031%u0030%u0035%u0038%u0037%u0037%u0039%u0035%u0036%u0031&t1=; KugooID=1058779561; t=db1d42c79ebe4222bc8b3c282d73cd3c7c3205fb54e7b0d0a518bd310734c76a; a_id=1014; UserName=kgopen1058779561; mid=d307c92f8e09c016ecf4eb580a27a84f; dfid=4XVdhV2Zt3ti00qP5z270hF6; Hm_lpvt_aedee6983d4cfc62f509129360d6bb3d=1778922531'
        }
        #需要下载的歌曲或歌手
        self.user_input=input("请输入你要听的歌曲")
        #下载的地址目录
        self.down_path=self.os_path+f"/{self.user_input}/"
        #如果不存在则创建目录
        if not os.path.exists(self.down_path):
            os.makedirs(self.down_path)

    #获取signature加密参数
    def parse_get_sign(self,t):
        #从网页js文件查询到的加密前的参数
        s=[
            "NVPh5oo715z5DIWAeQlhMDsWXXQV4hwt",
            "appid=1014",
            "bitrate=0",
            "callback=callback123",
            f"clienttime={t}",
            "clientver=1000",
            "dfid=4FLJHd1A2D4s1sek9n3YffKV",
            "filter=10",
            "inputtype=0",
            "iscorrection=1",
            "isfuzzy=0",
            f"keyword={self.user_input}",
            "mid=496a33044df5e513330c6d1d7e634910",
            "page=1",
            "pagesize=30",
            "platform=WebFilter",
            "privilege_filter=0",
            "srcappid=2919",
            "token=db1d42c79ebe4222bc8b3c282d73cd3cfc0dacdb461bd418e095a8bf198afcd2",
            "userid=1058779561",
            "uuid=496a33044df5e513330c6d1d7e634910",
            "NVPh5oo715z5DIWAeQlhMDsWXXQV4hwt"
        ]
        #MD5加密
        sign=hashlib.md5(bytes("".join(s), "utf-8")).hexdigest()
        return sign

    #数据获取与解析
    async def parse_start_url(self):
        #获取当前时间戳
        t=int(time.time()*1000)
        #酷狗网搜索地址
        url='https://complexsearch.kugou.com/v2/search/song'
        #请求行
        params = {
            'callback': 'callback123',
            'srcappid': '2919',
            'clientver': '1000',
            'clienttime': f"{t}",
            'mid': '496a33044df5e513330c6d1d7e634910',
            'uuid': '496a33044df5e513330c6d1d7e634910',
            'dfid': '4FLJHd1A2D4s1sek9n3YffKV',
            'keyword': self.user_input,
            'page': '1',
            'pagesize': '30',
            'bitrate': '0',
            'isfuzzy': '0',
            'inputtype': '0',
            'platform': 'WebFilter',
            'userid': '1058779561',
            'iscorrection': '1',
            'privilege_filter': '0',
            'filter': '10',
            'token': 'db1d42c79ebe4222bc8b3c282d73cd3cfc0dacdb461bd418e095a8bf198afcd2',
            'appid': '1014',
            'signature': self.parse_get_sign(t),
        }
        #发送请求，获取歌曲信息
        resp=requests.get(url=url,params=params,headers=self.headers).content.decode('utf-8')[12:-2]
        #转json格式方便提取信息
        data=json.loads(resp)
        song_list=data['data']['lists']
        #https://webfs.kugou.com/202605161903/41dd3c35e3b0e5fda15077230cb00804/v3/16a4e4895905b703ac0f31007a495d4c/yp/p_0_960137/ap1014_us1058779561_mii0w1iw8z2ai2iphcu80ooo2ki81120_pi406_mx32068125_s3955601724.mp3
        tasks=[]
        for song in song_list:
            #请求这个url可以获取单曲歌的下载地址
            url='https://wwwapi.kugou.com/play/songinfo'
            song_id=song['EMixSongID']
            song_name=song['FileName']
            #获取下载时的时间戳
            t = int(time.time() * 1000)
            #加密前的参数
            s=[
                "NVPh5oo715z5DIWAeQlhMDsWXXQV4hwt",
                "appid=1014",
                f"clienttime={t}",
                "clientver=20000",
                "dfid=4FLJHd1A2D4s1sek9n3YffKV",
                f"encode_album_audio_id={song_id}",
                "mid=496a33044df5e513330c6d1d7e634910",
                "platid=4",
                "srcappid=2919",
                "token=db1d42c79ebe4222bc8b3c282d73cd3cfc0dacdb461bd418e095a8bf198afcd2",
                "userid=1058779561",
                "uuid=496a33044df5e513330c6d1d7e634910",
                "NVPh5oo715z5DIWAeQlhMDsWXXQV4hwt"
            ]
            #得到签名
            signature=hashlib.md5(bytes("".join(s), "utf-8")).hexdigest()
            #请求行
            params = {
                'srcappid': '2919',
                'clientver': '20000',
                'clienttime': f'{t}',
                'mid': '496a33044df5e513330c6d1d7e634910',
                'uuid': '496a33044df5e513330c6d1d7e634910',
                'dfid': '4FLJHd1A2D4s1sek9n3YffKV',
                'appid': '1014',
                'platid': '4',
                'encode_album_audio_id': f'{song_id}',
                'token': 'db1d42c79ebe4222bc8b3c282d73cd3cfc0dacdb461bd418e095a8bf198afcd2',
                'userid': '1058779561',
                'signature': f'{signature}',
            }
            #获取歌曲下载地址
            resp=requests.get(url=url,params=params,headers=self.headers).json()
            song_url=resp['data']['play_url']
            if not song_url:
                print(f"⏭️ {song_name} 无版权，跳过")
                continue
            #下载
            tasks.append(self.parse_song_download(song_url,song_name))
        await asyncio.gather(*tasks)

    # 异步下载方法
    async def parse_song_download(self, url, name):
        # 创建异步客户端会话
        async with aiohttp.ClientSession() as session:
            # 异步发送GET请求
            async with session.get(url) as resp:
                # 异步读取响应内容
                data = await resp.read()
        # 异步写入文件（aiofiles）
        file_path = f"{self.down_path}{name}.m4a"
        async with aiofiles.open(file_path, 'wb') as f:
            await f.write(data)

        print(f"{name}----保存成功")



if __name__ == '__main__':
    s=Spider()
    asyncio.run(s.parse_start_url())