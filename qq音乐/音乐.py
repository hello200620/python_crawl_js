import requests,subprocess

cookies = {
    'RK': 'jbKOL1xFyA',
    'ptcz': 'ebc62623496b719920d33764169726a3cdc3aa7304fa6943a789954c8e731361',
    'pgv_pvid': '6391864681',
    'fqm_pvqid': '48d9e6fc-d215-48e2-91b2-b20d3a8cdbb3',
    'fqm_sessionid': 'e6154687-d88d-461c-8208-9c97d4e2f2a4',
    'pgv_info': 'ssid=s9058918269',
    'ts_refer': 'www.google.com/',
    'ts_uid': '7293983282',
    '_qpsvr_localtk': '0.13510804666673915',
    'login_type': '1',
    'music_ignore_pskey': '202306271436Hn@vBj',
    'tmeLoginType': '2',
    'uin': '3132328329',
    'psrf_qqunionid': '811910A1559D4FB7D61DF6D6D7BB8526',
    'qm_keyst': 'Q_H_L_63k3Nfe14NNIn--hKSaSVteJlsoyxKNsxFn2ITwyPG2tgwdEtlQm9CJdzwTo5zqXBYhAHmUAF-YjfRhJvT9p4ADU_EPK2pA',
    'psrf_qqopenid': '5DAF4F0365C88DEDAD3962D892E84937',
    'psrf_musickey_createtime': '1779180761',
    'euin': 'oi6iowoANeoANv**',
    'wxunionid': '',
    'psrf_qqaccess_token': 'AE8C664B39FC2E4D19C94FF20B4E9C15',
    'wxrefresh_token': '',
    'qqmusic_key': 'Q_H_L_63k3Nfe14NNIn--hKSaSVteJlsoyxKNsxFn2ITwyPG2tgwdEtlQm9CJdzwTo5zqXBYhAHmUAF-YjfRhJvT9p4ADU_EPK2pA',
    'wxopenid': '',
    'psrf_access_token_expiresAt': '1784364761',
    'psrf_qqrefresh_token': '1FCA15F5E97E4C959178043F9DD0F54C',
    'ts_last': 'y.qq.com/n/ryqq_v2/songDetail/003zyQxH1txn8k',
}

headers = {
    'accept': 'application/octet-stream',
    'accept-language': 'zh-CN,zh;q=0.9',
    'content-type': 'text/plain',
    'origin': 'https://y.qq.com',
    'priority': 'u=1, i',
    'referer': 'https://y.qq.com/',
    'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-site',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
    'cookie': 'RK=jbKOL1xFyA; ptcz=ebc62623496b719920d33764169726a3cdc3aa7304fa6943a789954c8e731361; pgv_pvid=6391864681; fqm_pvqid=48d9e6fc-d215-48e2-91b2-b20d3a8cdbb3; fqm_sessionid=e6154687-d88d-461c-8208-9c97d4e2f2a4; pgv_info=ssid=s9058918269; ts_refer=www.google.com/; ts_uid=7293983282; _qpsvr_localtk=0.13510804666673915; login_type=1; music_ignore_pskey=202306271436Hn@vBj; tmeLoginType=2; uin=3132328329; psrf_qqunionid=811910A1559D4FB7D61DF6D6D7BB8526; qm_keyst=Q_H_L_63k3Nfe14NNIn--hKSaSVteJlsoyxKNsxFn2ITwyPG2tgwdEtlQm9CJdzwTo5zqXBYhAHmUAF-YjfRhJvT9p4ADU_EPK2pA; psrf_qqopenid=5DAF4F0365C88DEDAD3962D892E84937; psrf_musickey_createtime=1779180761; euin=oi6iowoANeoANv**; wxunionid=; psrf_qqaccess_token=AE8C664B39FC2E4D19C94FF20B4E9C15; wxrefresh_token=; qqmusic_key=Q_H_L_63k3Nfe14NNIn--hKSaSVteJlsoyxKNsxFn2ITwyPG2tgwdEtlQm9CJdzwTo5zqXBYhAHmUAF-YjfRhJvT9p4ADU_EPK2pA; wxopenid=; psrf_access_token_expiresAt=1784364761; psrf_qqrefresh_token=1FCA15F5E97E4C959178043F9DD0F54C; ts_last=y.qq.com/n/ryqq_v2/songDetail/003zyQxH1txn8k',
}
result=subprocess.run(['node','sign加密.js'],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True).stdout.split(' ')
sign=result[1]
data=result[0]
print(sign,data)
params = {
    '_': '1779195030763',
    'encoding': 'ag-1',
    'sign': sign.replace('\n',''),
}
response = requests.post('https://u6.y.qq.com/cgi-bin/musics.fcg', params=params, cookies=cookies, headers=headers, data=data)
print(response.text)