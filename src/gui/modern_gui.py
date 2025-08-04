import tkinter as tk
from tkinter import ttk, messagebox
import threading
from typing import List
import sys
import os

# Thêm path để import
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from utils.file_handler import FileHandler
from utils.token_processor import TokenProcessor


class ModernGUI:
    """Giao diện hiện đại cho ứng dụng kiểm tra token"""
    
    def __init__(self):
        self.window = tk.Tk()
        self.token_processor = TokenProcessor()
        self.setup_window()
        self.create_widgets()
        self.apply_styles()
    
    def setup_window(self):
        """Thiết lập cửa sổ chính"""
        self.window.title("🔍 Avatar Account Checker - Kiểm tra ảnh đại diện Facebook")
        self.window.geometry("900x700")
        self.window.configure(bg='#f0f0f0')
        
        # Center window
        self.window.update_idletasks()
        x = (self.window.winfo_screenwidth() // 2) - (900 // 2)
        y = (self.window.winfo_screenheight() // 2) - (700 // 2)
        self.window.geometry(f"900x700+{x}+{y}")
        
        # Icon (nếu có)
        try:
            self.window.iconbitmap('icon.ico')
        except:
            pass
    
    def create_widgets(self):
        """Tạo các widget cho giao diện"""
        # Main container
        main_frame = tk.Frame(self.window, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(
            main_frame, 
            text="🔍 Avatar Account Checker", 
            font=('Segoe UI', 24, 'bold'),
            fg='#2c3e50',
            bg='#f0f0f0'
        )
        title_label.pack(pady=(0, 20))
        
        # Input section
        input_frame = tk.LabelFrame(
            main_frame, 
            text="📝 Nhập danh sách Access Token", 
            font=('Segoe UI', 10, 'bold'),
            fg='#2c3e50',
            bg='#f0f0f0',
            relief=tk.RAISED,
            bd=2
        )
        input_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Input text area
        self.input_box = tk.Text(
            input_frame, 
            height=8, 
            width=80,
            font=('Consolas', 10),
            bg='#ffffff',
            fg='#2c3e50',
            insertbackground='#3498db',
            relief=tk.SOLID,
            borderwidth=1,
            selectbackground='#3498db',
            selectforeground='white'
        )
        self.input_box.pack(fill=tk.BOTH, expand=True, pady=10, padx=10)
        
        # Button frame
        button_frame = tk.Frame(input_frame, bg='#f0f0f0')
        button_frame.pack(fill=tk.X, pady=(0, 10), padx=10)
        
        # Buttons
        self.load_button = tk.Button(
            button_frame, 
            text="📁 Nạp Token", 
            command=self.load_tokens,
            font=('Segoe UI', 10, 'bold'),
            bg='#3498db',
            fg='white',
            relief=tk.RAISED,
            bd=2,
            padx=15,
            pady=5,
            cursor='hand2'
        )
        self.load_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.process_button = tk.Button(
            button_frame, 
            text="🔍 Kiểm Tra Token", 
            command=self.process_tokens,
            font=('Segoe UI', 10, 'bold'),
            bg='#2ecc71',
            fg='white',
            relief=tk.RAISED,
            bd=2,
            padx=15,
            pady=5,
            cursor='hand2'
        )
        self.process_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Save buttons frame
        save_frame = tk.Frame(input_frame, bg='#f0f0f0')
        save_frame.pack(fill=tk.X, padx=10)
        
        self.save_all_button = tk.Button(
            save_frame, 
            text="💾 Lưu Tất Cả", 
            command=self.save_all_tokens,
            font=('Segoe UI', 10),
            bg='#95a5a6',
            fg='white',
            relief=tk.RAISED,
            bd=2,
            padx=15,
            pady=5,
            cursor='hand2'
        )
        self.save_all_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.save_valid_button = tk.Button(
            save_frame, 
            text="✅ Lưu Token Có AVT", 
            command=self.save_valid_tokens,
            font=('Segoe UI', 10),
            bg='#27ae60',
            fg='white',
            relief=tk.RAISED,
            bd=2,
            padx=15,
            pady=5,
            cursor='hand2'
        )
        self.save_valid_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.save_no_picture_button = tk.Button(
            save_frame, 
            text="❌ Lưu Token Không Có AVT", 
            command=self.save_no_picture_tokens,
            font=('Segoe UI', 10),
            bg='#e74c3c',
            fg='white',
            relief=tk.RAISED,
            bd=2,
            padx=15,
            pady=5,
            cursor='hand2'
        )
        self.save_no_picture_button.pack(side=tk.LEFT)
        
        # Results section
        results_frame = tk.LabelFrame(
            main_frame, 
            text="📊 Kết quả kiểm tra", 
            font=('Segoe UI', 10, 'bold'),
            fg='#2c3e50',
            bg='#f0f0f0',
            relief=tk.RAISED,
            bd=2
        )
        results_frame.pack(fill=tk.BOTH, expand=True)
        
        # Results text area
        self.result_box = tk.Text(
            results_frame, 
            height=12, 
            width=80,
            font=('Consolas', 9),
            bg='#f8f9fa',
            fg='#2c3e50',
            relief=tk.SOLID,
            borderwidth=1,
            state=tk.DISABLED,
            selectbackground='#3498db',
            selectforeground='white'
        )
        self.result_box.pack(fill=tk.BOTH, expand=True, pady=10, padx=10)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Sẵn sàng")
        status_bar = tk.Label(
            main_frame, 
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W,
            font=('Segoe UI', 9),
            bg='#ecf0f1',
            fg='#2c3e50',
            bd=1
        )
        status_bar.pack(fill=tk.X, pady=(10, 0))
        
        # Bind hover effects
        self.bind_hover_effects()
    
    def apply_styles(self):
        """Áp dụng styles cho giao diện - Không cần thiết với tk.Button"""
        pass
    
    def load_tokens(self):
        """Nạp token từ file"""
        tokens = FileHandler.load_tokens_from_json()
        if tokens:
            self.input_box.delete(1.0, tk.END)
            self.input_box.insert(tk.END, "\n".join(tokens))
            self.status_var.set(f"Đã nạp {len(tokens)} token")
    
    def process_tokens(self):
        """Xử lý kiểm tra token"""
        text = self.input_box.get("1.0", tk.END)
        tokens = FileHandler.parse_tokens_from_text(text)
        
        if not tokens:
            messagebox.showerror("Lỗi", "Danh sách token trống.")
            return
        
        # Clear results
        self.result_box.config(state=tk.NORMAL)
        self.result_box.delete(1.0, tk.END)
        self.result_box.config(state=tk.DISABLED)
        
        self.status_var.set("Đang kiểm tra token...")
        self.process_button.config(state=tk.DISABLED)
        
        # Process tokens asynchronously
        self.token_processor.process_tokens_async(
            tokens, 
            self.update_result
        )
    
    def update_result(self, result_text: str):
        """Cập nhật kết quả vào text box"""
        self.result_box.config(state=tk.NORMAL)
        self.result_box.insert(tk.END, result_text + "\n")
        self.result_box.see(tk.END)
        self.result_box.config(state=tk.DISABLED)
        self.window.update()
    
    def save_all_tokens(self):
        """Lưu tất cả token"""
        text = self.input_box.get("1.0", tk.END)
        tokens = FileHandler.parse_tokens_from_text(text)
        FileHandler.save_tokens_to_file(
            tokens, 
            "Lưu tất cả token",
            "all_tokens.txt"
        )
    
    def save_valid_tokens(self):
        """Lưu token có ảnh đại diện"""
        valid_tokens = self.token_processor.get_valid_tokens()
        if not valid_tokens:
            messagebox.showerror("Lỗi", "Không có token nào có ảnh đại diện để lưu.")
            return
        
        FileHandler.save_tokens_to_file(
            valid_tokens, 
            "Lưu token có ảnh đại diện",
            "valid_tokens.txt"
        )
    
    def save_no_picture_tokens(self):
        """Lưu token không có ảnh đại diện"""
        no_picture_tokens = self.token_processor.get_no_picture_tokens()
        if not no_picture_tokens:
            messagebox.showerror("Lỗi", "Không có token nào không có ảnh đại diện để lưu.")
            return
        
        FileHandler.save_tokens_to_file(
            no_picture_tokens, 
            "Lưu token không có ảnh đại diện",
            "no_picture_tokens.txt"
        )
    
    def on_process_complete(self):
        """Callback khi xử lý hoàn thành"""
        self.process_button.config(state=tk.NORMAL)
        self.status_var.set("Hoàn thành kiểm tra")
    
    def bind_hover_effects(self):
        """Bind hiệu ứng hover cho các nút"""
        buttons = [
            (self.load_button, '#3498db', '#2980b9'),
            (self.process_button, '#2ecc71', '#27ae60'),
            (self.save_all_button, '#95a5a6', '#7f8c8d'),
            (self.save_valid_button, '#27ae60', '#229954'),
            (self.save_no_picture_button, '#e74c3c', '#c0392b')
        ]
        
        for button, normal_color, hover_color in buttons:
            button.bind('<Enter>', lambda e, b=button, c=hover_color: b.config(bg=c))
            button.bind('<Leave>', lambda e, b=button, c=normal_color: b.config(bg=c))
    
    def run(self):
        """Chạy giao diện"""
        self.window.mainloop() 