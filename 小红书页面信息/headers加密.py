import requests,execjs
with open('headers.js', 'r') as f:
    ctx=execjs.compile(f.read())
    xs=ctx.call('aef')
cookies = {
    'abRequestId': 'fbf78526-b029-5f71-a104-e49a5d5469ff',
    'ets': '1779952602823',
    'webBuild': '6.12.3',
    'xsecappid': 'xhs-pc-web',
    'a1': '19e6d714f26tzlq5chm41g7ferppvi5gqaqpj8ur750000172454',
    'webId': '6ab88cf3a73a9883036c759e0ddb5246',
    'acw_tc': '0ad58ac617799526025485936e181f43d4501e40c1adddf575aef35e1ed77d',
    'gid': 'yjdKfWy2dSAfyjdKfWy4i0Y7JK9u1A2Sx64yAFWkWidFUU28Uh32kV888yWJ4248yJ4JfWWD',
    'web_session': '040069b63c63a224b3719ba322384b42f88fc1',
    'id_token': 'VjEAAEtJO/BT4DvOiyhDRRjJroYzAVDgiZbPq55xK7nr2Kmzzt3mRnyzeG6aI4Z7IkTNUFT5GvXtNIs/0xAc5UQBE2okSXYxLNoiERXuKPVRKX07oNKFMOmPF9snT4LfRTe3mK5E',
    'x-rednote-datactry': 'CN',
    'x-rednote-holderctry': 'CN',
    'loadts': '1779952682470',
    'unread': '{%22ub%22:%2269f8d345000000001a02d6b3%22%2C%22ue%22:%226a05c2b40000000038023b7e%22%2C%22uc%22:29}',
    'websectiga': '8886be45f388a1ee7bf611a69f3e174cae48f1ea02c0f8ec3256031b8be9c7ee',
    'sec_poison_id': 'b551d6bf-2983-4ecc-8c45-11aff3c8933e',
}

headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'zh-CN,zh;q=0.9',
    'content-type': 'application/json;charset=UTF-8',
    'origin': 'https://www.xiaohongshu.com',
    'priority': 'u=1, i',
    'referer': 'https://www.xiaohongshu.com/',
    'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-site',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
    'x-b3-traceid': '48473b64bc621a52',
    'x-rap-param': 'ByQBBgAAAAEAAAAUAAABdH34ClkAACg8AAAAGgAAAAAAAAAAeXVncno2zdzMzPyFpywdQ2ZkVNe4HQAAABCsEbNZluQbEb3VQZ7yRwi9PbXZHFiazxhUnDyJ3vCkIPNTlPdhNliEodzomeNo2Q05tSlIZ/tr1VkcXEw9RKTL1lZg3nUm2xYhf3zbi5NWbKNb8Kx5k/E+iK47mtwaDcHwecv6qgCF7kSy8DCfhdF8U6Y6Q8I2D/JyErgSoc3uTsi8hqglOcRnl1Jt+sfjNkCdk0mvSGjVMgF7r7Hlg0r+cPoM1fj+HA3frf1hWMbS2IMfZ/wwXRYWYlx1cxjklE8wX0h7SM/3mUHMVFMEWPXSTACTYe18ObL6HLjrSBCha/o0EHgOZE6yeSmBJ3r76QFAcrw01eu64U2D7l7slEZX5xPmCCZadbd109Od/aUGpr9wrbtfYz6jvUlOSntrC2E/IvKFp+Ej5bpiulrIJzNyxHXFqpcEJAINfvTbSPpB5omt8oe76M1fAWXpG30qaf8Bz7QqStzkwtSOPaJiw6E6TjBP2aknCLyUcZnqKgZ4dgAAAWY=',
    'x-s':xs,
    'x-s-common': '2UQAPsHC+aIjqArjwjHjNsQhPsHCH0rjNsQhPaHCH0c1PUhMHjIj2eHjwjQgynEDJ74AHjIj2ePjwjQhyoPTqBPT49pjHjIj2ecjwjH9N0rUN0PjNsQh+aHCH0rE8/8D+ArF80H94okVq/p0yBFFPnq78fpUqom9y/pdqnblqBih4gH7+/ZIPeZl+AHF+/cjNsQh+jHCHjHVHdW7H0ijHjIj2eWjwjQQPAYUaBzdq9k6qB4Q4fpA8b878FSet9RQzLlTcSiM8/+n4MYP8F8LagY/P9Ql4FpUzfpS2BcI8nT1GFbC/L88JdbFyrSiafp/cDMra7pFLDDAa7+8J7QgabmFz7Qjp0mcwp4fanD68p40+fp8qgzELLbILrDA+9p3JpH9LLI3+LSk+d+DJfpSL98lnLYl49IUqgcMc0mrcDShtMmozBD6qM8FyFSh8o+h4g4U+obFyLSi4nbQz/+SPFlnPrDApSzQcA4SPopFJeQmzBMA/o8Szb+NqM+c4ApQzg8Ayp8FaDRl4AYs4g4fLomD8pzBpFRQ2ezLanSM+Skc47Qc4gcMag8VGLlj87PAqgzhagYSqAbn4FYQy7pTanTQ2npx87+8NM4L89L78p+l4BL6ze4AzB+IygmS8Bp8qDzFaLP98Lzn4AQQzLEAL7bFJBEVL7pwyS8Fag868nTl4e+0n04ApfuF8FSbL7SQyrpttASrpLS92dDFa/YOanS0+Mkc4MpQ4fSe+Bu6qFzP8oP9Lo4naLP78p+D+7P9wLSTanW9qA+Cqfzz4gcMaLp6qA+x+nph/rkApSm7G7HE87+/LozhaL++LrldJ9pf4gqM2fhMqM4n47QQPM+Ca/+LzBRn4Mr64gqhqSprGgSr/7+rPrRS2opFJLS3afp8GaRA2sRzcDS9/9L98/pSp9laqDS9/d+rqg4HanTHyg4c4Flwpdc9a/+O8nSM4BzQzLbS8bmFqFDA89LALo4U2S8FzLkM4BRQyM+PaL+Hq0H7JBVUanpSPgpFcFSbL74Qz/8AydbFJdkQ2dQ0JDEAnnk84LSkyrlo4gzCqdpFJrS9+np3qgzp/7mNqAbU/fphndpAanY98pSCcgPlqg4PcdpF4FShJ9pgpdc7anTd8gYxLd4Q4fpSL9c68n8n4b+QznRS2bmFGAQgGFTQ2BYSanSD8gYSa9p389pS8bk6qFzM4o+QyLGEagY3+fRc4BRQ2rp+aLpdqA8+4/+7NA+A8db7arSbLd4j4gcEPf+68n8m/d+L4gcMqbmFzrDA4p4QcUT+LgpFqgzn4FRQyURAzrbd8LzM4F+CqgzMaLL3zaTl4MSQcMmaJ/SQtFS38gPI8BRAyfuI8nzl49L3pdzDanTiqLSh8o+LLozCaLp68p+I+b+Q4dk0nDbIzrSengzQc9zSySm72B4c4rR6pdc9a/+0nDS9J7+3aLESyS87prlU4nEQcMqFPdpFPdQl4eQQyF8YagYz2rDAL/pQyrkSp04mqAbj208F4g43ag8n/n+c4URwLo4xaLL68/86zsRQPF8fz7Qd8/ml4bYy4gznJ9ly/rQUynlQynlMN7b7+rS3P7+kngmoa/+zzFQn498QyLpgqMmFPLYn4opQyBYxaL+8/DSeLdzjpd4panScJDSe4d+k4g4xqSDFLDSi4LTQc94APbP7qM+M4AbQyokEaLpH8r4TyrzQ4flmJfpBpFSeP7+fzBzSPbm7JFSe8g+LLoz7anYPLrSe/d+k4gqAaL+jLdzl49YQ40+A8bkr/jRc4ebcLozoanYN8nkM4B4QznzAzrIFyDSe+7+8LFTAPpmFJdzQ/dPAqg46Ln4wqAbM4bkQyFEAPMD78/+M4sRQyrYCanSI/Skn4MSFnpSSa/+O8nzn4FM7PemSzBbTyfMn4BYQPAzdanSOq98CLgQQPApSypmFJDS9/rEQcApSnLG3wLSiynQQPFY+a9z3LDSe+npfpgbkanYTPLDAqnkQ4DTApjR/tMmM4Bu6Loc7cfMm8Lzr8gPI4gzYanW78LzsPBpxqgq3ndbFwrS3+bmd4gzQGgb7+rQc4BSE4gqUPdp7yoSY4fpL2fRSpDQDqMz+J7+3pdz0anS8aDSkz0SQPMzVa/+m8gYD8npLNMSna7b7qDSkzB41Lo4APfcI8/8c49MQPA8AzbP68pq6p94Q2rbSLM8FwrRInS4QPURA8dbFzDSh+np3pd4b4b8FJFSe/7+D8FlCLgp7aDlf/7+/p7peaLLM8nzl49Ry4g4acfRDqAbn4ASALo4dq7p7aFDAyAzQyUTinfMwqFzC+d+k4g4iagYO8p8M49RIpdzF2/4Oq9T8zg8IGL4radQoy94n4bb0pdzYaL+PPFDAqsRQ2rII/dQNq9D7tAYQP9TEag8kPdQn4BpQ2b8m/Sm7JLSb+7+3qrzkJ7bFyrSizsR0qgzFa/P9qMzVJnMQyBPla/P68/mM4objqg4c8LI7qAmxN7+rqgz6tMmFzFDA/pYcqgcFanDAq9zf8npf8LbSPgb7qLSeaBEQyo8AyLQoqFShJ9p84g4Nag80cLSea7PIqgzdzMSIaB4c4F+6Locha/+H8fpM4oSQ4jRAPoZ9q9zc4MbQyLEA2sR0JDDAa9px/n4Sngb7qFS3y7mQ4DF6GAmNq98TPo+84g4TanSNqAmxN9phqgcENM87wB+n4eYQysT1ag8NqMSM4ApQyr4Ta/+g+D4n4bPUGpQ62gQtq9TAG94Q40YTaMmFnoSc49YQyB4Ap9I3JrDA+9pnLozdag8g8d41/d+3qg4jGnzgPaHVHdWEH0ilP/c7+eWMPeGhNsQhP/Zjw0ZVHdWlPaHCHfE6qfMYJsHVHdWlPjHCH0r7+ADE+/HhPePlP/LvP/q7+ecU+0GhP0rM+sQR',
    'x-t': '1779953372799',
    'x-xray-traceid': 'cf36be8739c0e5f5d68088ecec6bdd9c',
    'xy-direction': '84',
    # 'cookie': 'abRequestId=fbf78526-b029-5f71-a104-e49a5d5469ff; ets=1779952602823; webBuild=6.12.3; xsecappid=xhs-pc-web; a1=19e6d714f26tzlq5chm41g7ferppvi5gqaqpj8ur750000172454; webId=6ab88cf3a73a9883036c759e0ddb5246; acw_tc=0ad58ac617799526025485936e181f43d4501e40c1adddf575aef35e1ed77d; gid=yjdKfWy2dSAfyjdKfWy4i0Y7JK9u1A2Sx64yAFWkWidFUU28Uh32kV888yWJ4248yJ4JfWWD; web_session=040069b63c63a224b3719ba322384b42f88fc1; id_token=VjEAAEtJO/BT4DvOiyhDRRjJroYzAVDgiZbPq55xK7nr2Kmzzt3mRnyzeG6aI4Z7IkTNUFT5GvXtNIs/0xAc5UQBE2okSXYxLNoiERXuKPVRKX07oNKFMOmPF9snT4LfRTe3mK5E; x-rednote-datactry=CN; x-rednote-holderctry=CN; loadts=1779952682470; unread={%22ub%22:%2269f8d345000000001a02d6b3%22%2C%22ue%22:%226a05c2b40000000038023b7e%22%2C%22uc%22:29}; websectiga=8886be45f388a1ee7bf611a69f3e174cae48f1ea02c0f8ec3256031b8be9c7ee; sec_poison_id=b551d6bf-2983-4ecc-8c45-11aff3c8933e',
}

json_data = {
    'cursor_score': '',
    'num': 18,
    'refresh_type': 1,
    'note_index': 16,
    'unread_begin_note_id': '',
    'unread_end_note_id': '',
    'unread_note_count': 0,
    'category': 'homefeed.career_v3',
    'search_key': '',
    'need_num': 8,
    'image_formats': [
        'jpg',
        'webp',
        'avif',
    ],
    'need_filter_image': False,
}

response = requests.post('https://edith.xiaohongshu.com/api/sns/web/v1/homefeed', cookies=cookies, headers=headers, json=json_data)

# Note: json_data will not be serialized by requests
# exactly as it was in the original request.
#data = '{"cursor_score":"","num":18,"refresh_type":1,"note_index":16,"unread_begin_note_id":"","unread_end_note_id":"","unread_note_count":0,"category":"homefeed.career_v3","search_key":"","need_num":8,"image_formats":["jpg","webp","avif"],"need_filter_image":false}'
#response = requests.post('https://edith.xiaohongshu.com/api/sns/web/v1/homefeed', cookies=cookies, headers=headers, data=data)