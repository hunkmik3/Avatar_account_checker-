import json
from typing import List
from tkinter import filedialog, messagebox


class FileHandler:
    """Lớp xử lý đọc/ghi file"""
    
    @staticmethod
    def load_tokens_from_json() -> List[str]:
        """
        Nạp danh sách token từ file JSON
        
        Returns:
            List[str]: Danh sách token
        """
        file_path = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json")],
            title="Nạp danh sách token"
        )
        
        if not file_path:
            return []
            
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                tokens = json.load(file)
            messagebox.showinfo(
                "Thông báo", 
                f"Nạp thành công {len(tokens)} token."
            )
            return tokens
        except Exception as e:
            messagebox.showerror("Lỗi", f"Lỗi khi nạp file: {str(e)}")
            return []
    
    @staticmethod
    def save_tokens_to_file(tokens: List[str], title: str, filename: str = None) -> bool:
        """
        Lưu danh sách token vào file
        
        Args:
            tokens (List[str]): Danh sách token
            title (str): Tiêu đề dialog
            filename (str): Tên file mặc định
            
        Returns:
            bool: True nếu lưu thành công, False nếu thất bại
        """
        if not tokens:
            messagebox.showerror("Lỗi", "Danh sách token trống.")
            return False
            
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt")],
            title=title,
            initialfile=filename
        )
        
        if not file_path:
            return False
            
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                for token in tokens:
                    f.write(token + "\n")
            messagebox.showinfo(
                "Thông báo", 
                f"Đã lưu {len(tokens)} token tại: {file_path}"
            )
            return True
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lưu file: {str(e)}")
            return False
    
    @staticmethod
    def parse_tokens_from_text(text: str) -> List[str]:
        """
        Parse danh sách token từ text
        
        Args:
            text (str): Text chứa token
            
        Returns:
            List[str]: Danh sách token đã được làm sạch
        """
        tokens = text.strip().split("\n")
        return [token.strip() for token in tokens if token.strip()] 