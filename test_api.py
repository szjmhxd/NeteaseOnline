import requests

# 测试网易云音乐搜索API
def test_netease_api():
    # 搜索关键词
    keyword = "陈奕迅"
    
    # API URL
    url = f"https://music.163.com/api/search/get?s={keyword}&type=1&offset=0&limit=15"
    
    # 请求头，模拟浏览器和网易云音乐网站
    headers = {
        'Referer': 'https://music.163.com/',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Content-Type': 'application/json',
        'Accept': '*/*',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Host': 'music.163.com'
    }
    
    try:
        print(f"发送请求到: {url}")
        print(f"请求头: {headers}")
        
        # 发送GET请求
        response = requests.get(url, headers=headers)
        
        # 打印响应状态码
        print(f"\n响应状态码: {response.status_code}")
        
        # 打印响应头
        print("\n响应头:")
        for key, value in response.headers.items():
            print(f"{key}: {value}")
        
        # 打印响应内容
        print("\n响应内容:")
        response.encoding = 'utf-8'
        print(response.text)
        
        # 尝试解析JSON
        try:
            json_data = response.json()
            print("\nJSON解析成功")
            print(f"结果数量: {json_data.get('result', {}).get('songCount', 0)}")
            if json_data.get('result', {}).get('songs'):
                print(f"歌曲列表: {[song['name'] for song in json_data['result']['songs'][:5]]}")
        except Exception as e:
            print(f"\nJSON解析失败: {e}")
            
    except Exception as e:
        print(f"请求失败: {e}")

# 测试歌曲详情API
def test_song_detail():
    song_id = "3322383748"
    url = f"https://music.163.com/api/song/detail?ids=[{song_id}]"
    
    headers = {
        'Referer': 'https://music.163.com/',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        print(f"\n\n=== 测试歌曲详情API ===")
        print(f"发送请求到: {url}")
        response = requests.get(url, headers=headers)
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
    except Exception as e:
        print(f"请求失败: {e}")

# 测试歌词API
def test_lyrics():
    song_id = "3322383748"
    url = f"https://music.163.com/api/song/lyric?os=pc&id={song_id}&lv=-1&tv=-1"
    
    headers = {
        'Referer': 'https://music.163.com/',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        print(f"\n\n=== 测试歌词API ===")
        print(f"发送请求到: {url}")
        response = requests.get(url, headers=headers)
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
    except Exception as e:
        print(f"请求失败: {e}")

if __name__ == "__main__":
    test_netease_api()
    test_song_detail()
    test_lyrics()