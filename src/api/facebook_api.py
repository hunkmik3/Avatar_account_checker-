import requests
import json
from typing import Dict, Any


class FacebookAPI:
    """Lớp xử lý API Facebook"""
    
    @staticmethod
    def check_profile_picture(token: str) -> Dict[str, Any]:
        """
        Kiểm tra trạng thái ảnh đại diện của token Facebook
        
        Args:
            token (str): Access token Facebook
            
        Returns:
            Dict[str, Any]: Kết quả kiểm tra với các trường:
                - status: "valid", "invalid", hoặc "error"
                - user_id: ID người dùng (nếu valid)
                - has_picture: True/False (nếu valid)
                - error: Thông báo lỗi (nếu có)
        """
        try:
            url = f"https://graph.facebook.com/v16.0/me?fields=picture&access_token={token}"
            response = requests.get(url, timeout=10)
            data = response.json()

            if 'error' in data:
                return {
                    "status": "invalid", 
                    "error": data['error']['message']
                }

            is_silhouette = data.get('picture', {}).get('data', {}).get('is_silhouette', True)
            user_id = data.get('id', 'Unknown')
            
            return {
                "status": "valid", 
                "user_id": user_id, 
                "has_picture": not is_silhouette
            }
            
        except requests.exceptions.Timeout:
            return {"status": "error", "error": "Timeout - Không thể kết nối đến Facebook API"}
        except requests.exceptions.RequestException as e:
            return {"status": "error", "error": f"Lỗi kết nối: {str(e)}"}
        except Exception as e:
            return {"status": "error", "error": str(e)} 