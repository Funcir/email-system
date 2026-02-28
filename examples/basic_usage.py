#!/usr/bin/env python3
"""
基本使用示例
"""

import sys
import os

# 添加父目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from email_system import EmailSender, EmailWithAttachment

def example_1_basic_email():
    """示例1: 基本邮件发送"""
    print("示例1: 基本邮件发送")
    print("-" * 40)
    
    # 创建发送器（使用默认配置）
    sender = EmailSender()
    
    # 发送测试邮件
    success = sender.send_test_email()
    
    if success:
        print("✅ 测试邮件发送成功")
    else:
        print("❌ 测试邮件发送失败")
    
    return success

def example_2_email_with_attachment():
    """示例2: 带附件的邮件"""
    print("\n示例2: 带附件的邮件")
    print("-" * 40)
    
    # 创建带附件支持的发送器
    sender = EmailWithAttachment()
    
    # 假设有一个PDF文件
    pdf_path = "/path/to/your/report.pdf"
    
    # 检查文件是否存在
    if os.path.exists(pdf_path):
        success = sender.send_stock_report(pdf_path)
        
        if success:
            print("✅ 带附件的邮件发送成功")
        else:
            print("❌ 带附件的邮件发送失败")
    else:
        print(f"⚠️ 文件不存在: {pdf_path}")
        print("请修改文件路径后重试")
        success = False
    
    return success

def example_3_custom_config():
    """示例3: 自定义配置"""
    print("\n示例3: 自定义配置")
    print("-" * 40)
    
    # 创建自定义配置文件
    config_content = {
        "sender_email": "your_custom_email@163.com",
        "sender_password": "your_custom_auth_code",
        "smtp_server": "smtp.163.com",
        "smtp_port": 465,
        "default_recipient": "your_recipient@example.com"
    }
    
    # 保存配置文件
    config_dir = "config"
    os.makedirs(config_dir, exist_ok=True)
    
    config_path = os.path.join(config_dir, "custom_config.json")
    
    import json
    with open(config_path, 'w', encoding='utf-8') as f:
        json.dump(config_content, f, indent=2)
    
    print(f"📝 配置文件已创建: {config_path}")
    
    # 使用自定义配置
    sender = EmailSender(config_path)
    success = sender.send_test_email()
    
    if success:
        print("✅ 使用自定义配置的邮件发送成功")
    else:
        print("❌ 使用自定义配置的邮件发送失败")
    
    return success

def example_4_command_line():
    """示例4: 命令行使用"""
    print("\n示例4: 命令行使用")
    print("-" * 40)
    
    print("可以通过命令行使用邮件系统:")
    print()
    print("1. 发送测试邮件:")
    print("   python3 -m email_system.cli test --to recipient@example.com")
    print()
    print("2. 发送股票报告:")
    print("   python3 -m email_system.cli stock --pdf report.pdf --to recipient@example.com")
    print()
    print("3. 管理配置:")
    print("   python3 -m email_system.cli config --show")
    print("   python3 -m email_system.cli config --init")
    print()
    print("4. 管理模板:")
    print("   python3 -m email_system.cli template --list")
    print("   python3 -m email_system.cli template --show weekly_report.html")
    
    return True

def main():
    """主函数"""
    print("📧 OpenClaw 邮件系统 - 使用示例")
    print("=" * 60)
    
    # 运行示例
    results = []
    
    results.append(example_1_basic_email())
    results.append(example_2_email_with_attachment())
    results.append(example_3_custom_config())
    results.append(example_4_command_line())
    
    # 统计结果
    success_count = sum(results)
    total_count = len(results)
    
    print(f"\n📊 示例完成: {success_count}/{total_count} 成功")
    
    if success_count == total_count:
        print("🎉 所有示例都运行成功！")
    else:
        print("⚠️ 部分示例运行失败，请检查配置和文件路径")

if __name__ == "__main__":
    main()