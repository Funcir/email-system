"""
配置管理模块
"""

import json
import os
from typing import Dict, Any, Optional

class EmailConfig:
    """邮箱配置管理"""
    
    def __init__(self):
        self.config: Dict[str, Any] = {}
        
    def load(self, config_path: str) -> bool:
        """
        加载配置文件
        
        Args:
            config_path: 配置文件路径
            
        Returns:
            bool: 是否加载成功
        """
        try:
            if os.path.exists(config_path):
                with open(config_path, 'r', encoding='utf-8') as f:
                    self.config = json.load(f)
                print(f"✅ 配置文件加载成功: {config_path}")
                return True
            else:
                print(f"⚠️ 配置文件不存在: {config_path}")
                return False
        except Exception as e:
            print(f"❌ 配置文件加载失败: {e}")
            return False
    
    def save(self, config_path: str) -> bool:
        """
        保存配置文件
        
        Args:
            config_path: 配置文件路径
            
        Returns:
            bool: 是否保存成功
        """
        try:
            os.makedirs(os.path.dirname(config_path), exist_ok=True)
            with open(config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
            print(f"✅ 配置文件保存成功: {config_path}")
            return True
        except Exception as e:
            print(f"❌ 配置文件保存失败: {e}")
            return False
    
    def validate(self) -> bool:
        """
        验证配置有效性
        
        Returns:
            bool: 配置是否有效
        """
        required_fields = ["sender_email", "sender_password", "smtp_server", "smtp_port"]
        
        for field in required_fields:
            if field not in self.config:
                print(f"❌ 缺少必要字段: {field}")
                return False
        
        # 验证邮箱格式
        if "@" not in self.config["sender_email"]:
            print(f"❌ 邮箱格式不正确: {self.config['sender_email']}")
            return False
        
        # 验证端口号
        try:
            port = int(self.config["smtp_port"])
            if port <= 0 or port > 65535:
                print(f"❌ 端口号无效: {port}")
                return False
        except ValueError:
            print(f"❌ 端口号必须是数字: {self.config['smtp_port']}")
            return False
        
        print("✅ 配置验证通过")
        return True
    
    def set_defaults(self):
        """设置默认配置"""
        default_config = {
            "sender_email": "",
            "sender_password": "",
            "smtp_server": "smtp.163.com",
            "smtp_port": 465,
            "default_recipient": "",
            "enable_ssl": True,
            "timeout": 30,
            "debug": False
        }
        
        for key, value in default_config.items():
            if key not in self.config:
                self.config[key] = value
    
    def update_from_env(self):
        """从环境变量更新配置"""
        env_mapping = {
            "EMAIL_SENDER": "sender_email",
            "EMAIL_PASSWORD": "sender_password",
            "EMAIL_SMTP_SERVER": "smtp_server",
            "EMAIL_SMTP_PORT": "smtp_port",
            "EMAIL_RECIPIENT": "default_recipient"
        }
        
        for env_var, config_key in env_mapping.items():
            value = os.getenv(env_var)
            if value:
                self.config[config_key] = value
                print(f"📝 从环境变量设置 {config_key}: {value[:10]}...")
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        获取配置值
        
        Args:
            key: 配置键
            default: 默认值
            
        Returns:
            Any: 配置值
        """
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any):
        """
        设置配置值
        
        Args:
            key: 配置键
            value: 配置值
        """
        self.config[key] = value
    
    def show(self):
        """显示当前配置（隐藏敏感信息）"""
        print("📋 当前配置:")
        for key, value in self.config.items():
            if "password" in key.lower():
                display_value = "********"
            elif "email" in key.lower() and "@" in str(value):
                # 显示邮箱但隐藏部分
                parts = str(value).split("@")
                if len(parts) == 2:
                    username = parts[0]
                    if len(username) > 3:
                        display_username = username[:3] + "***"
                    else:
                        display_username = "***"
                    display_value = f"{display_username}@{parts[1]}"
                else:
                    display_value = "***@***"
            else:
                display_value = value
            
            print(f"  {key}: {display_value}")