from flask import Flask, request, jsonify
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # 允许跨域请求

# 网易云音乐API基础URL
BASE_URL = "https://music.163.com"

# 请求头配置
HEADERS = {
    'Referer': 'https://music.163.com/',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Content-Type': 'application/json'
}

@app.route('/api/search', methods=['GET'])
def search_song():
    """搜索代理接口，支持多种搜索类型"""
    keyword = request.args.get('keyword', '')
    search_type = request.args.get('type', '1')  # 默认搜索单曲
    offset = request.args.get('offset', '0')
    limit = request.args.get('limit', '15')
    
    if not keyword:
        return jsonify({'error': '请提供搜索关键词'}), 400
    
    try:
        # 构建网易云搜索API URL，支持不同类型
        url = f"{BASE_URL}/api/search/get?s={keyword}&type={search_type}&offset={offset}&limit={limit}"
        
        # 发送请求
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        
        # 返回结果
        return jsonify(response.json())
    except Exception as e:
        return jsonify({'error': f'搜索失败: {str(e)}'}), 500

@app.route('/api/song/detail', methods=['GET'])
def get_song_detail():
    """获取歌曲详情代理接口"""
    song_id = request.args.get('id', '')
    
    if not song_id:
        return jsonify({'error': '请提供歌曲ID'}), 400
    
    try:
        # 构建网易云歌曲详情API URL
        url = f"{BASE_URL}/api/song/detail?ids=[{song_id}]"
        
        # 发送请求
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        
        # 返回结果
        return jsonify(response.json())
    except Exception as e:
        return jsonify({'error': f'获取歌曲详情失败: {str(e)}'}), 500

@app.route('/api/song/lyric', methods=['GET'])
def get_song_lyric():
    """获取歌曲歌词代理接口"""
    song_id = request.args.get('id', '')
    
    if not song_id:
        return jsonify({'error': '请提供歌曲ID'}), 400
    
    try:
        # 构建网易云歌词API URL
        url = f"{BASE_URL}/api/song/lyric?os=pc&id={song_id}&lv=-1&tv=-1"
        
        # 发送请求
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        
        # 返回结果
        return jsonify(response.json())
    except Exception as e:
        return jsonify({'error': f'获取歌词失败: {str(e)}'}), 500

@app.route('/api/song/url', methods=['GET'])
def get_song_url():
    """获取歌曲直链代理接口"""
    song_id = request.args.get('id', '')
    
    if not song_id:
        return jsonify({'error': '请提供歌曲ID'}), 400
    
    try:
        # 构建网易云歌曲直链API URL
        url = f"{BASE_URL}/song/media/outer/url?id={song_id}.mp3"
        
        # 返回重定向URL
        return jsonify({'url': url})
    except Exception as e:
        return jsonify({'error': f'获取歌曲直链失败: {str(e)}'}), 500

@app.route('/api/artist/songs', methods=['GET'])
def get_artist_songs():
    """获取歌手热门歌曲代理接口"""
    artist_id = request.args.get('id', '')
    
    if not artist_id:
        return jsonify({'error': '请提供歌手ID'}), 400
    
    try:
        # 构建网易云歌手热门歌曲API URL
        url = f"{BASE_URL}/api/artist/top/song?id={artist_id}"
        
        print(f"请求URL: {url}")
        print(f"请求头: {HEADERS}")
        
        # 发送请求
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        
        print(f"响应状态码: {response.status_code}")
        print(f"响应头: {response.headers}")
        print(f"响应内容类型: {response.headers.get('Content-Type')}")
        
        # 检查响应内容类型
        if 'application/json' not in response.headers.get('Content-Type', ''):
            print(f"警告: 响应不是JSON格式，内容类型: {response.headers.get('Content-Type')}")
            print(f"响应内容前1000字符: {response.text[:1000]}")
            # 尝试解析JSON，可能服务器返回了JSON但Content-Type不正确
            try:
                return jsonify(response.json())
            except Exception as e:
                print(f"JSON解析失败: {e}")
                return jsonify({'error': f'获取歌手歌曲失败: 响应不是JSON格式'}), 500
        
        # 返回结果
        return jsonify(response.json())
    except Exception as e:
        print(f"获取歌手歌曲失败: {e}")
        return jsonify({'error': f'获取歌手歌曲失败: {str(e)}'}), 500

@app.route('/api/album/songs', methods=['GET'])
def get_album_songs():
    """获取专辑歌曲代理接口"""
    album_id = request.args.get('id', '')
    
    if not album_id:
        return jsonify({'error': '请提供专辑ID'}), 400
    
    try:
        # 构建网易云专辑歌曲API URL
        url = f"{BASE_URL}/api/album?id={album_id}"
        
        print(f"请求URL: {url}")
        print(f"请求头: {HEADERS}")
        
        # 发送请求
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        
        print(f"响应状态码: {response.status_code}")
        print(f"响应头: {response.headers}")
        print(f"响应内容类型: {response.headers.get('Content-Type')}")
        
        # 检查响应内容类型
        if 'application/json' not in response.headers.get('Content-Type', ''):
            print(f"警告: 响应不是JSON格式，内容类型: {response.headers.get('Content-Type')}")
            print(f"响应内容前1000字符: {response.text[:1000]}")
            # 尝试解析JSON，可能服务器返回了JSON但Content-Type不正确
            try:
                return jsonify(response.json())
            except Exception as e:
                print(f"JSON解析失败: {e}")
                return jsonify({'error': f'获取专辑歌曲失败: 响应不是JSON格式'}), 500
        
        # 返回结果
        return jsonify(response.json())
    except Exception as e:
        print(f"获取专辑歌曲失败: {e}")
        return jsonify({'error': f'获取专辑歌曲失败: {str(e)}'}), 500

@app.route('/api/playlist/songs', methods=['GET'])
def get_playlist_songs():
    """获取歌单歌曲代理接口"""
    playlist_id = request.args.get('id', '')
    
    if not playlist_id:
        return jsonify({'error': '请提供歌单ID'}), 400
    
    try:
        # 构建网易云歌单歌曲API URL
        url = f"{BASE_URL}/api/playlist/detail?id={playlist_id}"
        
        print(f"请求URL: {url}")
        print(f"请求头: {HEADERS}")
        
        # 发送请求
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        
        print(f"响应状态码: {response.status_code}")
        print(f"响应头: {response.headers}")
        print(f"响应内容类型: {response.headers.get('Content-Type')}")
        
        # 检查响应内容类型
        if 'application/json' not in response.headers.get('Content-Type', ''):
            print(f"警告: 响应不是JSON格式，内容类型: {response.headers.get('Content-Type')}")
            print(f"响应内容前1000字符: {response.text[:1000]}")
            # 尝试解析JSON，可能服务器返回了JSON但Content-Type不正确
            try:
                return jsonify(response.json())
            except Exception as e:
                print(f"JSON解析失败: {e}")
                return jsonify({'error': f'获取歌单歌曲失败: 响应不是JSON格式'}), 500
        
        # 返回结果
        return jsonify(response.json())
    except Exception as e:
        print(f"获取歌单歌曲失败: {e}")
        return jsonify({'error': f'获取歌单歌曲失败: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
