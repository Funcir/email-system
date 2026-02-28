"""
模板管理模块
"""

import os
import json
from datetime import datetime
from typing import Dict, Any, Optional

class TemplateManager:
    """邮件模板管理"""
    
    def __init__(self, template_dir: Optional[str] = None):
        """
        初始化模板管理器
        
        Args:
            template_dir: 模板目录路径
        """
        if template_dir is None:
            # 默认模板目录
            current_dir = os.path.dirname(os.path.abspath(__file__))
            self.template_dir = os.path.join(os.path.dirname(current_dir), "templates")
        else:
            self.template_dir = template_dir
        
        # 确保模板目录存在
        os.makedirs(self.template_dir, exist_ok=True)
        
        # 内置模板
        self._create_default_templates()
    
    def _create_default_templates(self):
        """创建默认模板"""
        default_templates = {
            "weekly_report.html": self._weekly_report_template(),
            "stock_report.html": self._stock_report_template(),
            "notification.html": self._notification_template(),
            "test_email.html": self._test_email_template()
        }
        
        for filename, content in default_templates.items():
            filepath = os.path.join(self.template_dir, filename)
            if not os.path.exists(filepath):
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"📝 创建默认模板: {filename}")
    
    def _weekly_report_template(self) -> str:
        """周报模板"""
        return """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>
        body { font-family: 'Microsoft YaHei', Arial, sans-serif; line-height: 1.6; color: #333; }
        .container { max-width: 800px; margin: 0 auto; padding: 20px; }
        .header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 40px; text-align: center; border-radius: 15px 15px 0 0; }
        .content { background: white; padding: 40px; border-radius: 0 0 15px 15px; box-shadow: 0 5px 20px rgba(0,0,0,0.1); }
        .section { margin: 30px 0; }
        .section-title { color: #4361ee; border-left: 5px solid #4361ee; padding-left: 15px; font-size: 1.4em; margin-bottom: 20px; }
        .stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 20px; margin: 25px 0; }
        .stat-card { background: #f8f9fa; padding: 25px; border-radius: 10px; text-align: center; border: 1px solid #e9ecef; }
        .stat-value { font-size: 2.5em; font-weight: bold; color: #4361ee; margin-bottom: 10px; }
        .stat-label { color: #666; font-size: 0.9em; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🤖 OpenClaw AI Assistant</h1>
            <p>第 {{week_number}} 周工作报告</p>
            <p>{{report_date}}</p>
        </div>
        
        <div class="content">
            <div class="section">
                <div class="section-title">📊 本周数据概览</div>
                <div class="stats-grid">
                    <div class="stat-card">
                        <div class="stat-value">{{stats.days_online}}</div>
                        <div class="stat-label">运行天数</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{{stats.tasks_completed}}</div>
                        <div class="stat-label">完成任务</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{{stats.skills_added}}</div>
                        <div class="stat-label">新增技能</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{{stats.emails_sent}}</div>
                        <div class="stat-label">发送邮件</div>
                    </div>
                </div>
            </div>
            
            {{#if completed_tasks}}
            <div class="section">
                <div class="section-title">✅ 本周完成的任务</div>
                <ul>
                    {{#each completed_tasks}}
                    <li>{{this}}</li>
                    {{/each}}
                </ul>
            </div>
            {{/if}}
            
            {{#if next_week_plans}}
            <div class="section">
                <div class="section-title">📅 下周工作计划</div>
                <ul>
                    {{#each next_week_plans}}
                    <li>{{this}}</li>
                    {{/each}}
                </ul>
            </div>
            {{/if}}
            
            <div style="margin-top: 40px; padding-top: 20px; border-top: 1px solid #e0e0e0; color: #666; font-size: 0.9em;">
                <p>此周报由 OpenClaw AI Assistant 自动生成并发送</p>
                <p>服务器: {{server_info.ip}} | 域名: {{server_info.domain}}</p>
            </div>
        </div>
    </div>
</body>
</html>"""
    
    def _stock_report_template(self) -> str:
        """股票报告模板"""
        return """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>
        body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
        .container { max-width: 700px; margin: 0 auto; padding: 20px; }
        .header { background: linear-gradient(135deg, #4CAF50 0%, #2E7D32 100%); color: white; padding: 30px; text-align: center; border-radius: 15px 15px 0 0; }
        .content { background: #f8f9fa; padding: 40px; border-radius: 0 0 15px 15px; }
        .info-box { background: white; padding: 25px; border-radius: 10px; margin: 20px 0; box-shadow: 0 3px 10px rgba(0,0,0,0.1); }
        .attachment { background: #e8f5e9; padding: 20px; border-radius: 8px; border-left: 4px solid #4CAF50; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📈 股票分析报告</h1>
            <p>专业技术分析 | 数据驱动决策</p>
            <p>{{report_date}}</p>
        </div>
        
        <div class="content">
            <div class="info-box">
                <h2>✅ 报告已生成</h2>
                <p>股票技术分析报告已成功生成并附加在此邮件中。</p>
            </div>
            
            <div class="attachment">
                <h3>📎 附件信息</h3>
                <p><strong>文件名称:</strong> {{file_name}}</p>
                <p><strong>文件大小:</strong> {{file_size}} KB</p>
                <p><strong>生成时间:</strong> {{file_time}}</p>
                <p><strong>包含内容:</strong></p>
                <ul>
                    <li>📊 技术指标分析</li>
                    <li>📈 趋势线图表</li>
                    <li>🎯 买卖信号提示</li>
                    <li>⚠️ 风险等级评估</li>
                    <li>💡 投资建议</li>
                </ul>
                <p>请下载附件查看完整报告。</p>
            </div>
            
            {{#if analysis_summary}}
            <div class="info-box">
                <h3>🔍 分析概要</h3>
                <ul>
                    {{#each analysis_summary}}
                    <li>{{this}}</li>
                    {{/each}}
                </ul>
            </div>
            {{/if}}
            
            <div style="margin-top: 30px; padding-top: 20px; border-top: 1px solid #e0e0e0; color: #666; font-size: 0.9em;">
                <p>此报告由 OpenClaw AI Assistant 自动生成并发送</p>
                <p>服务器: {{server_info.ip}} | 技能: {{server_info.skills}}</p>
            </div>
        </div>
    </div>
</body>
</html>"""
    
    def _notification_template(self) -> str:
        """通知模板"""
        return """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>
        body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
        .container { max-width: 600px; margin: 0 auto; padding: 20px; }
        .header { background: #4361ee; color: white; padding: 20px; text-align: center; border-radius: 10px 10px 0 0; }
        .content { background: #f8f9fa; padding: 30px; border-radius: 0 0 10px 10px; }
        .highlight { background: #fff3cd; padding: 15px; border-radius: 8px; margin: 15px 0; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{{title}}</h1>
            <p>{{subtitle}}</p>
        </div>
        
        <div class="content">
            <div class="highlight">
                <p>{{message}}</p>
            </div>
            
            {{#if details}}
            <div>
                <h3>详细信息:</h3>
                <p>{{details}}</p>
            </div>
            {{/if}}
            
            {{#if actions}}
            <div>
                <h3>建议操作:</h3>
                <ul>
                    {{#each actions}}
                    <li>{{this}}</li>
                    {{/each}}
                </ul>
            </div>
            {{/if}}
            
            <p style="margin-top: 30px; color: #666; font-size: 0.9em;">
                发送时间: {{timestamp}}<br>
                发件人: {{sender}}
            </p>
        </div>
    </div>
</body>
</html>"""
    
    def _test_email_template(self) -> str:
        """测试邮件模板"""
        return """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>
        body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
        .container { max-width: 600px; margin: 0 auto; padding: 20px; }
        .header { background: #4361ee; color: white; padding: 20px; text-align: center; border-radius: 10px 10px 0 0; }
        .content { background: #f8f9fa; padding: 30px; border-radius: 0 0 10px 10px; }
        .success { color: #4CAF50; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🤖 OpenClaw 邮件系统</h1>
            <p>测试邮件</p>
        </div>
        <div class="content">
            <p class="success">✅ 邮件发送测试成功！</p>
            <p><strong>发件人:</strong> {{sender_email}}</p>
            <p><strong>收件人:</strong> {{recipient_email}}</p>
            <p><strong>发送时间:</strong> {{send_time}}</p>
            <p><strong>服务器:</strong> {{smtp_server}}:{{smtp_port}}</p>
        </div>
    </div>
</body>
</html>"""
    
    def get_template(self, template_name: str) -> Optional[str]:
        """
        获取模板内容
        
        Args:
            template_name: 模板名称
            
        Returns:
            Optional[str]: 模板内容，如果不存在返回None
        """
        filepath = os.path.join(self.template_dir, template_name)
        
        if os.path.exists(filepath):
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    return f.read()
            except Exception as e:
                print(f"❌ 读取模板失败 {template_name}: {e}")
                return None
        else:
            print(f"⚠️ 模板不存在: {template_name}")
            return None
    
    def render_template(self, template_name: str, context: Dict[str, Any]) -> Optional[str]:
        """
        渲染模板
        
        Args:
            template_name: 模板名称
            context: 模板上下文
            
        Returns:
            Optional[str]: 渲染后的内容
        """
        template = self.get_template(template_name)
        if template is None:
            return None
        
        # 简单的模板渲染（可以替换为Jinja2等）
        rendered = template
        for key, value in context.items():
            placeholder = "{{" + key + "}}"
            rendered = rendered.replace(placeholder, str(value))
        
        return rendered
    
    def list_templates(self) -> list:
        """列出所有模板"""
        templates = []
        if os.path.exists(self.template_dir):
            for filename in os.listdir(self.template_dir):
                if filename.endswith('.html'):
                    templates.append(filename)
        
        return sorted(templates)
    
    def create_template(self, template_name: str, content: str) -> bool:
        """
        创建新模板
        
        Args:
            template_name: 模板名称
            content: 模板内容
            
        Returns:
            bool: 是否创建成功
        """
        if not template_name.endswith('.html'):
            template_name += '.html'
        
        filepath = os.path.join(self.template_dir, template_name)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✅ 模板创建成功: {template_name}")
            return True
        except Exception as e:
            print(f"❌ 模板创建失败: {e}")
            return False