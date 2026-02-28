#!/usr/bin/env python3
"""
发送股票分析报告脚本
"""

import sys
import os
import argparse

# 添加父目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from email_system import EmailWithAttachment

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="发送股票分析报告")
    parser.add_argument("pdf_file", help="PDF文件路径")
    parser.add_argument("--to", help="收件人邮箱")
    parser.add_argument("--config", help="配置文件路径")
    
    args = parser.parse_args()
    
    print("📈 OpenClaw 邮件系统 - 股票分析报告")
    print("=" * 60)
    
    # 配置文件路径
    if args.config:
        config_path = args.config
    else:
        config_dir = os.path.join(os.path.dirname(__file__), '..', 'config')
        config_path = os.path.join(config_dir, 'email_config.json')
    
    # 确保配置目录存在
    os.makedirs(os.path.dirname(config_path), exist_ok=True)
    
    # 检查PDF文件
    if not os.path.exists(args.pdf_file):
        print(f"❌ PDF文件不存在: {args.pdf_file}")
        sys.exit(1)
    
    file_size = os.path.getsize(args.pdf_file) / 1024
    print(f"📄 文件: {args.pdf_file} ({file_size:.1f} KB)")
    
    # 创建发送器
    sender = EmailWithAttachment(config_path)
    
    # 发送股票报告
    print(f"\n1. 发送股票分析报告到: {args.to or '默认收件人'}")
    if sender.send_stock_report(args.pdf_file, args.to):
        print("\n✅ 股票分析报告发送成功！")
        print("请检查邮箱收件箱和附件")
    else:
        print("\n❌ 股票分析报告发送失败")
        sys.exit(1)

if __name__ == "__main__":
    main()