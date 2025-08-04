# 🔍 Avatar Account Checker

Ứng dụng kiểm tra ảnh đại diện Facebook từ danh sách Access Token.

## ✨ Tính năng

- 🔍 Kiểm tra trạng thái ảnh đại diện của token Facebook
- 📁 Nạp danh sách token từ file JSON
- 💾 Lưu token theo phân loại (có/không có ảnh đại diện)
- 🎨 Giao diện hiện đại và thân thiện
- ⚡ Xử lý bất đồng bộ, không bị treo giao diện

## 🚀 Cài đặt

1. Clone repository:
```bash
git clone <repository-url>
cd Avatar_Account_Checker
```

2. Cài đặt dependencies:
```bash
pip install -r requirements.txt
```

3. Chạy ứng dụng:
```bash
python main.py
```

## 📖 Cách sử dụng

### 1. Nạp danh sách token
- Nhấn nút "📁 Nạp Token" để chọn file JSON chứa danh sách token
- Hoặc nhập trực tiếp token vào ô text

### 2. Kiểm tra token
- Nhấn nút "🔍 Kiểm Tra Token" để bắt đầu kiểm tra
- Kết quả sẽ hiển thị trong phần "📊 Kết quả kiểm tra"

### 3. Lưu kết quả
- **💾 Lưu Tất Cả**: Lưu toàn bộ token đã nhập
- **✅ Lưu Token Có AVT**: Chỉ lưu token có ảnh đại diện
- **❌ Lưu Token Không Có AVT**: Chỉ lưu token không có ảnh đại diện

## 📁 Cấu trúc dự án

```
Avatar_Account_Checker/
├── main.py                 # File chính
├── requirements.txt        # Dependencies
├── README.md              # Hướng dẫn
└── src/                   # Mã nguồn
    ├── __init__.py
    ├── api/
    │   ├── __init__.py
    │   └── facebook_api.py    # Xử lý API Facebook
    ├── gui/
    │   ├── __init__.py
    │   └── modern_gui.py      # Giao diện hiện đại
    └── utils/
        ├── __init__.py
        ├── file_handler.py    # Xử lý file
        └── token_processor.py # Xử lý token
```

## 🔧 Cấu hình

### Format file JSON token:
```json
[
    "token1",
    "token2",
    "token3"
]
```

## ⚠️ Lưu ý

- Token Facebook phải có quyền truy cập `user_posts` hoặc `user_photos`
- Ứng dụng sử dụng Facebook Graph API v16.0
- Kết quả được lưu dưới dạng file .txt, mỗi token một dòng

## 🐛 Báo lỗi

Nếu gặp lỗi, vui lòng kiểm tra:
1. Kết nối internet
2. Tính hợp lệ của token Facebook
3. Quyền truy cập của token

## 📄 License

MIT License 