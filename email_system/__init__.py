"""
Email System - 专业的邮件发送系统
支持HTML邮件、附件发送、定时报告等功能
"""

from .sender import EmailSender, EmailWithAttachment
from .config import EmailConfig
from .templates import TemplateManager

__version__ = "1.0.0"
__author__ = "OpenClaw AI Assistant"
__all__ = ["EmailSender", "EmailWithAttachment", "EmailConfig", "TemplateManager"]