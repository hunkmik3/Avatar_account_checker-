import threading
from typing import List, Dict, Any
from tkinter import messagebox
import sys
import os

# Thêm path để import
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from api.facebook_api import FacebookAPI


class TokenProcessor:
    """Lớp xử lý và phân loại token"""
    
    def __init__(self):
        self.valid_tokens: List[str] = []
        self.no_picture_tokens: List[str] = []
        self.results: List[str] = []
    
    def process_tokens(self, tokens: List[str], result_callback=None) -> None:
        """
        Xử lý danh sách token và phân loại
        
        Args:
            tokens (List[str]): Danh sách token cần kiểm tra
            result_callback: Callback function để cập nhật UI
        """
        if not tokens:
            messagebox.showerror("Lỗi", "Danh sách token trống.")
            return
        
        # Reset kết quả
        self.valid_tokens = []
        self.no_picture_tokens = []
        self.results = []
        
        for i, token in enumerate(tokens):
            result = FacebookAPI.check_profile_picture(token)
            
            if result["status"] == "valid":
                status = "Có ảnh đại diện" if result["has_picture"] else "Không có ảnh đại diện"
                result_text = f"Token {i + 1}: ID {result['user_id']} - {status}"
                
                if result["has_picture"]:
                    self.valid_tokens.append(token)
                else:
                    self.no_picture_tokens.append(token)
            else:
                result_text = f"Token {i + 1}: Lỗi - {result.get('error', 'Không xác định')}"
                self.no_picture_tokens.append(token)
            
            self.results.append(result_text)
            
            # Cập nhật UI nếu có callback
            if result_callback:
                result_callback(result_text)
        
        # Hiển thị thống kê
        messagebox.showinfo(
            "Thông báo", 
            f"Kiểm tra xong! Có {len(self.valid_tokens)} token có ảnh đại diện và {len(self.no_picture_tokens)} token không có ảnh đại diện."
        )
    
    def process_tokens_async(self, tokens: List[str], result_callback=None) -> None:
        """
        Xử lý token bất đồng bộ
        
        Args:
            tokens (List[str]): Danh sách token
            result_callback: Callback function
        """
        thread = threading.Thread(
            target=self.process_tokens,
            args=(tokens, result_callback)
        )
        thread.daemon = True
        thread.start()
    
    def get_valid_tokens(self) -> List[str]:
        """Lấy danh sách token có ảnh đại diện"""
        return self.valid_tokens
    
    def get_no_picture_tokens(self) -> List[str]:
        """Lấy danh sách token không có ảnh đại diện"""
        return self.no_picture_tokens
    
    def get_results(self) -> List[str]:
        """Lấy danh sách kết quả"""
        return self.results 