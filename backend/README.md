# 网易云音乐API代理服务

这是一个基于Flask的网易云音乐API代理服务，用于解决浏览器跨域问题，允许前端直接调用网易云音乐API。

## 功能特性

- 支持歌曲搜索
- 支持获取歌曲详情
- 支持获取歌曲歌词
- 支持获取歌曲直链
- 自动处理跨域请求
- 详细的错误处理

## 技术栈

- Python 3.7+
- Flask
- Requests
- Flask-CORS

## 安装依赖

```bash
pip install -r requirements.txt
```

## 启动服务

```bash
python app.py
```

服务将在 `http://localhost:5000` 启动。

## API接口

### 1. 搜索歌曲

```
GET /api/search?keyword=关键词&offset=0&limit=15
```

**参数说明：**
- `keyword`：搜索关键词（必填）
- `offset`：偏移量，默认为0
- `limit`：返回结果数量，默认为15

### 2. 获取歌曲详情

```
GET /api/song/detail?id=歌曲ID
```

**参数说明：**
- `id`：歌曲ID（必填）

### 3. 获取歌曲歌词

```
GET /api/song/lyric?id=歌曲ID
```

**参数说明：**
- `id`：歌曲ID（必填）

### 4. 获取歌曲直链

```
GET /api/song/url?id=歌曲ID
```

**参数说明：**
- `id`：歌曲ID（必填）

## 前端使用示例

```javascript
// 搜索歌曲
fetch('http://localhost:5000/api/search?keyword=陈奕迅')
  .then(response => response.json())
  .then(data => console.log(data));

// 获取歌曲详情
fetch('http://localhost:5000/api/song/detail?id=1952451873')
  .then(response => response.json())
  .then(data => console.log(data));

// 获取歌曲歌词
fetch('http://localhost:5000/api/song/lyric?id=1952451873')
  .then(response => response.json())
  .then(data => console.log(data));
```

## 注意事项

1. 本服务仅用于学习和开发测试，请勿用于商业用途
2. 请遵守网易云音乐的API使用条款
3. 服务默认在本地启动，如需部署到服务器，请修改配置
4. 建议在生产环境中添加API密钥验证和请求频率限制

## 许可证

MIT
