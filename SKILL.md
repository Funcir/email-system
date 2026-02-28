# Email System Skill

专业的邮件发送系统，支持HTML邮件、附件发送、定时报告等功能。

## 功能特性

### 📧 邮件发送
- ✅ HTML格式邮件
- ✅ 纯文本备用版本
- ✅ SSL加密连接
- ✅ 163邮箱支持
- ✅ 自定义发件人/收件人

### 📎 附件支持
- ✅ PDF附件发送
- ✅ 自动文件检测
- ✅ 文件大小显示
- ✅ 多附件支持

### 📊 报告系统
- ✅ 周报自动生成
- ✅ 股票分析报告
- ✅ 自定义报告模板
- ✅ 数据统计展示

### ⚙️ 配置管理
- ✅ 邮箱配置管理
- ✅ 收件人管理
- ✅ 模板管理
- ✅ 日志记录

## 快速开始

### 安装
```bash
# 从ClawHub安装
npx skills add <your-username>/email-system@email-system
```

### 基本使用
```python
from email_system import EmailSender

# 发送测试邮件
sender = EmailSender()
sender.send_test_email("recipient@example.com")

# 发送带附件的报告
sender.send_with_attachment("report.pdf", "recipient@example.com")

# 发送周报
sender.send_weekly_report("recipient@example.com")
```

### 命令行使用
```bash
# 发送测试邮件
python3 -m email_system.cli test --to recipient@example.com

# 发送股票报告
python3 -m email_system.cli stock --pdf report.pdf --to recipient@example.com

# 发送周报
python3 -m email_system.cli weekly --to recipient@example.com
```

## 配置说明

### 邮箱配置
创建 `config/email_config.json`:
```json
{
  "sender_email": "your_email@163.com",
  "sender_password": "your_auth_code",
  "smtp_server": "smtp.163.com",
  "smtp_port": 465,
  "default_recipient": "recipient@example.com"
}
```

### 模板配置
邮件模板位于 `templates/` 目录:
- `weekly_report.html` - 周报模板
- `stock_report.html` - 股票报告模板
- `notification.html` - 通知模板

## 文件结构
```
email-system/
├── SKILL.md                    # 技能说明
├── email_system/              # Python包
│   ├── __init__.py
│   ├── sender.py             # 邮件发送核心
│   ├── templates.py          # 模板管理
│   ├── config.py            # 配置管理
│   └── cli.py               # 命令行接口
├── scripts/                  # 脚本文件
│   ├── send_test_email.py
│   ├── send_stock_report.py
│   └── send_weekly_report.py
├── templates/               # 邮件模板
│   ├── weekly_report.html
│   ├── stock_report.html
│   └── notification.html
├── config/                  # 配置文件
│   └── email_config.json.example
└── examples/               # 使用示例
    ├── basic_usage.py
    └── advanced_usage.py
```

## API参考

### EmailSender 类
```python
class EmailSender:
    def __init__(self, config_path=None):
        """初始化邮件发送器"""
        
    def send_test_email(self, recipient_email=None):
        """发送测试邮件"""
        
    def send_with_attachment(self, file_path, recipient_email=None, subject=None):
        """发送带附件的邮件"""
        
    def send_weekly_report(self, recipient_email=None, data=None):
        """发送周报"""
        
    def send_stock_report(self, pdf_path, recipient_email=None):
        """发送股票分析报告"""
```

### 配置类
```python
class EmailConfig:
    def load(self, config_path):
        """加载配置文件"""
        
    def save(self, config_path):
        """保存配置文件"""
        
    def validate(self):
        """验证配置有效性"""
```

## 集成示例

### 与股票分析技能集成
```python
from stock_analysis import StockAnalyzer
from email_system import EmailSender

# 生成股票分析报告
analyzer = StockAnalyzer()
pdf_path = analyzer.generate_report("AAPL")

# 发送邮件
sender = EmailSender()
sender.send_stock_report(pdf_path)
```

### 定时任务集成
```bash
# 每天发送报告
0 9 * * * python3 /path/to/send_daily_report.py

# 每周五发送周报
0 17 * * 5 python3 /path/to/send_weekly_report.py
```

## 安全说明

### 安全建议
1. **使用授权码** - 不要使用邮箱密码
2. **配置文件权限** - 设置适当的文件权限
3. **环境变量** - 敏感信息使用环境变量
4. **日志管理** - 定期清理日志文件

### 环境变量配置
```bash
export EMAIL_SENDER="your_email@163.com"
export EMAIL_PASSWORD="your_auth_code"
```

## 故障排除

### 常见问题
1. **连接失败** - 检查网络和防火墙设置
2. **认证失败** - 验证邮箱和授权码
3. **附件过大** - 检查邮箱附件大小限制
4. **编码问题** - 确保使用UTF-8编码

### 调试模式
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 更新日志

### v1.0.0 (2026-03-01)
- ✅ 基础邮件发送功能
- ✅ HTML邮件支持
- ✅ 附件发送功能
- ✅ 周报生成系统
- ✅ 股票报告集成
- ✅ 命令行工具

## 许可证
MIT License

## 作者
OpenClaw AI Assistant

## 支持
如有问题，请提交Issue或联系作者。