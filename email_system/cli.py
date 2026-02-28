"""
命令行接口
"""

import argparse
import sys
import os
from datetime import datetime
from .sender import EmailSender, EmailWithAttachment
from .config import EmailConfig
from .templates import TemplateManager

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="OpenClaw 邮件系统命令行工具")
    subparsers = parser.add_subparsers(dest="command", help="命令")
    
    # test 命令
    test_parser = subparsers.add_parser("test", help="发送测试邮件")
    test_parser.add_argument("--to", help="收件人邮箱")
    test_parser.add_argument("--config", help="配置文件路径")
    
    # stock 命令
    stock_parser = subparsers.add_parser("stock", help="发送股票分析报告")
    stock_parser.add_argument("--pdf", required=True, help="PDF文件路径")
    stock_parser.add_argument("--to", help="收件人邮箱")
    stock_parser.add_argument("--config", help="配置文件路径")
    
    # weekly 命令
    weekly_parser = subparsers.add_parser("weekly", help="发送周报")
    weekly_parser.add_argument("--to", help="收件人邮箱")
    weekly_parser.add_argument("--config", help="配置文件路径")
    
    # config 命令
    config_parser = subparsers.add_parser("config", help="配置管理")
    config_parser.add_argument("--show", action="store_true", help="显示当前配置")
    config_parser.add_argument("--init", action="store_true", help="初始化配置")
    config_parser.add_argument("--file", help="配置文件路径")
    
    # template 命令
    template_parser = subparsers.add_parser("template", help="模板管理")
    template_parser.add_argument("--list", action="store_true", help="列出所有模板")
    template_parser.add_argument("--show", help="显示模板内容")
    template_parser.add_argument("--create", help="创建新模板")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # 处理命令
    if args.command == "test":
        send_test_email(args)
    elif args.command == "stock":
        send_stock_report(args)
    elif args.command == "weekly":
        send_weekly_report(args)
    elif args.command == "config":
        manage_config(args)
    elif args.command == "template":
        manage_templates(args)
    else:
        parser.print_help()

def send_test_email(args):
    """发送测试邮件"""
    print("📧 发送测试邮件")
    print("=" * 50)
    
    config_path = args.config or "config/email_config.json"
    
    try:
        sender = EmailSender(config_path)
        success = sender.send_test_email(args.to)
        
        if success:
            print("\n✅ 测试邮件发送成功！")
            print("请检查邮箱收件箱")
        else:
            print("\n❌ 测试邮件发送失败")
            sys.exit(1)
            
    except Exception as e:
        print(f"❌ 错误: {e}")
        sys.exit(1)

def send_stock_report(args):
    """发送股票分析报告"""
    print("📈 发送股票分析报告")
    print("=" * 50)
    
    config_path = args.config or "config/email_config.json"
    
    # 检查PDF文件
    if not os.path.exists(args.pdf):
        print(f"❌ PDF文件不存在: {args.pdf}")
        sys.exit(1)
    
    file_size = os.path.getsize(args.pdf) / 1024
    print(f"📄 文件: {args.pdf} ({file_size:.1f} KB)")
    
    try:
        sender = EmailWithAttachment(config_path)
        success = sender.send_stock_report(args.pdf, args.to)
        
        if success:
            print("\n✅ 股票分析报告发送成功！")
            print("请检查邮箱收件箱和附件")
        else:
            print("\n❌ 股票分析报告发送失败")
            sys.exit(1)
            
    except Exception as e:
        print(f"❌ 错误: {e}")
        sys.exit(1)

def send_weekly_report(args):
    """发送周报"""
    print("📊 发送周报")
    print("=" * 50)
    
    config_path = args.config or "config/email_config.json"
    
    try:
        # 这里可以调用周报生成逻辑
        print("⚠️ 周报功能正在开发中...")
        print("请使用测试邮件功能")
        
        # 临时使用测试邮件
        sender = EmailSender(config_path)
        success = sender.send_test_email(args.to)
        
        if success:
            print("\n✅ 测试邮件发送成功！")
        else:
            print("\n❌ 测试邮件发送失败")
            sys.exit(1)
            
    except Exception as e:
        print(f"❌ 错误: {e}")
        sys.exit(1)

def manage_config(args):
    """配置管理"""
    print("⚙️ 配置管理")
    print("=" * 50)
    
    config_path = args.file or "config/email_config.json"
    
    config = EmailConfig()
    
    if args.init:
        print("初始化配置...")
        config.set_defaults()
        config.update_from_env()
        
        # 交互式配置
        if not config.get("sender_email"):
            email = input("请输入发件人邮箱: ")
            config.set("sender_email", email)
        
        if not config.get("sender_password"):
            password = input("请输入邮箱授权码: ")
            config.set("sender_password", password)
        
        if not config.get("default_recipient"):
            recipient = input("请输入默认收件人邮箱: ")
            config.set("default_recipient", recipient)
        
        if config.validate():
            config.save(config_path)
            print(f"✅ 配置已保存到: {config_path}")
        else:
            print("❌ 配置验证失败")
            sys.exit(1)
    
    elif args.show:
        if config.load(config_path):
            config.show()
        else:
            print("❌ 无法加载配置")
            sys.exit(1)
    
    else:
        print("请使用 --show 或 --init 参数")
        sys.exit(1)

def manage_templates(args):
    """模板管理"""
    print("📝 模板管理")
    print("=" * 50)
    
    manager = TemplateManager()
    
    if args.list:
        templates = manager.list_templates()
        if templates:
            print("可用模板:")
            for template in templates:
                print(f"  • {template}")
        else:
            print("暂无模板")
    
    elif args.show:
        if args.show:
            content = manager.get_template(args.show)
            if content:
                print(f"模板: {args.show}")
                print("-" * 50)
                print(content[:500] + "..." if len(content) > 500 else content)
            else:
                print(f"❌ 模板不存在: {args.show}")
                sys.exit(1)
    
    elif args.create:
        print("创建新模板...")
        print("请输入模板内容（以空行结束）:")
        
        lines = []
        while True:
            try:
                line = input()
                if line == "":
                    break
                lines.append(line)
            except EOFError:
                break
        
        content = "\n".join(lines)
        if content:
            if manager.create_template(args.create, content):
                print(f"✅ 模板创建成功: {args.create}")
            else:
                print(f"❌ 模板创建失败")
                sys.exit(1)
        else:
            print("❌ 模板内容为空")
            sys.exit(1)
    
    else:
        print("请使用 --list, --show 或 --create 参数")
        sys.exit(1)

if __name__ == "__main__":
    main()