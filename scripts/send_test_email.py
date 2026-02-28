#!/usr/bin/env python3
"""
发送测试邮件脚本
"""

import sys
import os

# 添加父目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from email_system import EmailSender

def main():
    """主函数"""
    print("📧 OpenClaw 邮件系统 - 测试邮件")
    print("=" * 60)
    
    # 配置文件路径
    config_dir = os.path.join(os.path.dirname(__file__), '..', 'config')
    config_path = os.path.join(config_dir, 'email_config.json')
    
    # 确保配置目录存在
    os.makedirs(config_dir, exist_ok=True)
    
    # 创建发送器
    sender = EmailSender(config_path)
    
    # 发送测试邮件
    print("\n1. 发送测试邮件...")
    if sender.send_test_email():
        print("\n✅ 测试邮件发送成功！")
        print("请检查邮箱收件箱")
    else:
        print("\n❌ 测试邮件发送失败")
        sys.exit(1)

if __name__ == "__main__":
    main()