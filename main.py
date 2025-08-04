#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Avatar Account Checker
Ứng dụng kiểm tra ảnh đại diện Facebook từ danh sách Access Token

Author: AI Assistant
Version: 2.0
"""

import sys
import os

# Thêm thư mục src vào path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from gui.modern_gui import ModernGUI


def main():
    """Hàm chính khởi chạy ứng dụng"""
    try:
        # Khởi tạo và chạy giao diện hiện đại
        app = ModernGUI()
        app.run()
    except Exception as e:
        print(f"Lỗi khởi chạy ứng dụng: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()