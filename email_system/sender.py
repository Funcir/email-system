"""
邮件发送核心模块
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from datetime import datetime
import os
import json
from typing import Optional, List, Dict, Any

class EmailSender:
    """邮件发送器基类"""
    
    def __init__(self, config_path: Optional[str] = None):
        """
        初始化邮件发送器
        
        Args:
            config_path: 配置文件路径，如果为None则使用默认配置
        """
        self.config = self._load_config(config_path)
        
    def _load_config(self, config_path: Optional[str]) -> Dict[str, Any]:
        """加载配置"""
        default_config = {
            "sender_email": "scsagentclub@163.com",
            "sender_password": "EV3Hg385DSrSqhNc",
            "smtp_server": "smtp.163.com",
            "smtp_port": 465,
            "default_recipient": "zigzaging@163.com"
        }
        
        if config_path and os.path.exists(config_path):
            try:
                with open(config_path, 'r', encoding='utf-8') as f:
                    user_config = json.load(f)
                    default_config.update(user_config)
            except Exception as e:
                print(f"⚠️ 加载配置文件失败，使用默认配置: {e}")
        
        return default_config
    
    def send_test_email(self, recipient_email: Optional[str] = None) -> bool:
        """发送测试邮件"""
        recipient = recipient_email or self.config["default_recipient"]
        
        try:
            subject = "✅ OpenClaw 邮件系统测试"
            
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head><meta charset="utf-8"></head>
            <body style="font-family: Arial, sans-serif; line-height: 1.6;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                    <div style="background: #4361ee; color: white; padding: 20px; text-align: center; border-radius: 10px;">
                        <h1>🤖 OpenClaw 邮件系统</h1>
                        <p>测试邮件</p>
                    </div>
                    <div style="background: #f8f9fa; padding: 30px; border-radius: 0 0 10px 10px;">
                        <p style="color: #4CAF50; font-weight: bold;">✅ 邮件发送测试成功！</p>
                        <p><strong>发件人:</strong> {self.config['sender_email']}</p>
                        <p><strong>收件人:</strong> {recipient}</p>
                        <p><strong>发送时间:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                        <p><strong>服务器:</strong> {self.config['smtp_server']}:{self.config['smtp_port']}</p>
                    </div>
                </div>
            </body>
            </html>
            """
            
            text_content = f"""
            OpenClaw 邮件系统测试
            
            ✅ 邮件发送测试成功！
            
            发件人: {self.config['sender_email']}
            收件人: {recipient}
            发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            服务器: {self.config['smtp_server']}:{self.config['smtp_port']}
            """
            
            return self._send_email(recipient, subject, text_content, html_content)
            
        except Exception as e:
            print(f"❌ 测试邮件发送失败: {e}")
            return False
    
    def _send_email(self, recipient: str, subject: str, text_content: str, 
                   html_content: str, attachments: Optional[List[str]] = None) -> bool:
        """发送邮件内部方法"""
        try:
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = self.config["sender_email"]
            message["To"] = recipient
            
            # 添加文本和HTML版本
            part1 = MIMEText(text_content, "plain")
            part2 = MIMEText(html_content, "html")
            message.attach(part1)
            message.attach(part2)
            
            # 添加附件
            if attachments:
                for attachment_path in attachments:
                    if os.path.exists(attachment_path):
                        self._add_attachment(message, attachment_path)
            
            # 发送邮件
            context = ssl.create_default_context()
            with smtplib.SMTP_SSL(self.config["smtp_server"], self.config["smtp_port"], 
                                 context=context) as server:
                server.login(self.config["sender_email"], self.config["sender_password"])
                server.sendmail(self.config["sender_email"], recipient, message.as_string())
            
            print(f"✅ 邮件发送成功: {subject}")
            print(f"   收件人: {recipient}")
            print(f"   时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
            return True
            
        except Exception as e:
            print(f"❌ 邮件发送失败: {e}")
            return False
    
    def _add_attachment(self, message: MIMEMultipart, file_path: str):
        """添加附件"""
        try:
            with open(file_path, "rb") as f:
                part = MIMEBase("application", "octet-stream")
                part.set_payload(f.read())
            
            encoders.encode_base64(part)
            
            filename = os.path.basename(file_path)
            part.add_header(
                "Content-Disposition",
                f"attachment; filename={filename}",
            )
            
            message.attach(part)
            print(f"   附件: {filename} ({os.path.getsize(file_path)/1024:.1f} KB)")
            
        except Exception as e:
            print(f"⚠️ 添加附件失败 {file_path}: {e}")


class EmailWithAttachment(EmailSender):
    """带附件支持的邮件发送器"""
    
    def send_stock_report(self, pdf_path: str, recipient_email: Optional[str] = None) -> bool:
        """发送股票分析报告"""
        recipient = recipient_email or self.config["default_recipient"]
        
        try:
            if not os.path.exists(pdf_path):
                print(f"❌ PDF文件不存在: {pdf_path}")
                return False
            
            file_size = os.path.getsize(pdf_path) / 1024
            file_time = datetime.fromtimestamp(os.path.getctime(pdf_path))
            
            subject = f"📈 股票分析报告 - {datetime.now().strftime('%Y年%m月%d日')}"
            
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head><meta charset="utf-8"></head>
            <body style="font-family: Arial, sans-serif;">
                <div style="max-width: 700px; margin: 0 auto;">
                    <div style="background: linear-gradient(135deg, #4CAF50 0%, #2E7D32 100%); color: white; padding: 30px; text-align: center;">
                        <h1>📈 股票分析报告</h1>
                        <p>专业技术分析 | 数据驱动决策</p>
                    </div>
                    <div style="background: #f8f9fa; padding: 40px;">
                        <div style="background: #e8f5e9; padding: 20px; border-radius: 8px; margin: 20px 0;">
                            <h3>📎 附件信息</h3>
                            <p><strong>文件:</strong> {os.path.basename(pdf_path)}</p>
                            <p><strong>大小:</strong> {file_size:.1f} KB</p>
                            <p><strong>生成时间:</strong> {file_time.strftime('%Y-%m-%d %H:%M:%S')}</p>
                        </div>
                    </div>
                </div>
            </body>
            </html>
            """
            
            text_content = f"""
            股票分析报告
            
            报告时间: {datetime.now().strftime('%Y年%m月%d日 %H:%M')}
            
            附件信息:
            文件: {os.path.basename(pdf_path)}
            大小: {file_size:.1f} KB
            生成时间: {file_time.strftime('%Y-%m-%d %H:%M:%S')}
            
            请查看附件获取完整分析报告。
            """
            
            return self._send_email(recipient, subject, text_content, html_content, [pdf_path])
            
        except Exception as e:
            print(f"❌ 股票报告发送失败: {e}")
            return False
    
    def send_with_attachment(self, file_path: str, recipient_email: Optional[str] = None, 
                           subject: Optional[str] = None) -> bool:
        """发送带附件的通用邮件"""
        recipient = recipient_email or self.config["default_recipient"]
        
        if not subject:
            filename = os.path.basename(file_path)
            subject = f"📎 文件附件 - {filename}"
        
        try:
            if not os.path.exists(file_path):
                print(f"❌ 文件不存在: {file_path}")
                return False
            
            file_size = os.path.getsize(file_path) / 1024
            
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head><meta charset="utf-8"></head>
            <body style="font-family: Arial, sans-serif;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                    <h2>📎 文件附件</h2>
                    <p>文件 <strong>{os.path.basename(file_path)}</strong> 已附加在此邮件中。</p>
                    <p>大小: {file_size:.1f} KB</p>
                    <p>发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                </div>
            </body>
            </html>
            """
            
            text_content = f"""
            文件附件
            
            文件: {os.path.basename(file_path)}
            大小: {file_size:.1f} KB
            发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            
            请查看附件。
            """
            
            return self._send_email(recipient, subject, text_content, html_content, [file_path])
            
        except Exception as e:
            print(f"❌ 附件邮件发送失败: {e}")
            return False