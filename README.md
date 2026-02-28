# Email System Skill

专业的邮件发送系统，支持HTML邮件、附件发送、定时报告等功能。

## ✨ 特性

- 📧 **HTML邮件** - 支持漂亮的HTML格式邮件
- 📎 **附件支持** - 轻松发送PDF等文件附件
- 📊 **报告系统** - 自动生成和发送周报、股票报告
- ⚙️ **配置管理** - 灵活的配置系统，支持环境变量
- 🎨 **模板系统** - 可自定义的邮件模板
- 🔧 **命令行工具** - 方便的命令行接口
- 🔒 **安全可靠** - SSL加密，授权码认证

## 🚀 快速开始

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
from email_system import EmailWithAttachment
sender = EmailWithAttachment()
sender.send_stock_report("report.pdf", "recipient@example.com")
```

### 命令行使用
```bash
# 发送测试邮件
python3 -m email_system.cli test --to recipient@example.com

# 发送股票报告
python3 -m email_system.cli stock --pdf report.pdf --to recipient@example.com

# 管理配置
python3 -m email_system.cli config --show
python3 -m email_system.cli config --init
```

## 📁 项目结构
```
email-system/
├── email_system/              # Python包
│   ├── __init__.py
│   ├── sender.py             # 邮件发送核心
│   ├── config.py            # 配置管理
│   ├── templates.py         # 模板管理
│   └── cli.py               # 命令行接口
├── scripts/                  # 实用脚本
│   ├── send_test_email.py
│   └── send_stock_report.py
├── templates/               # 邮件模板
│   ├── weekly_report.html
│   ├── stock_report.html
│   └── notification.html
├── config/                  # 配置文件
│   └── email_config.json.example
├── examples/               # 使用示例
│   └── basic_usage.py
├── SKILL.md                # Skill说明
├── README.md              # 项目说明
└── package.json           # 包配置
```

## 🔧 配置说明

### 1. 创建配置文件
复制示例配置文件并修改：
```bash
cp config/email_config.json.example config/email_config.json
```

编辑 `config/email_config.json`:
```json
{
  "sender_email": "your_email@163.com",
  "sender_password": "your_auth_code",
  "smtp_server": "smtp.163.com",
  "smtp_port": 465,
  "default_recipient": "recipient@example.com"
}
```

### 2. 使用环境变量
```bash
export EMAIL_SENDER="your_email@163.com"
export EMAIL_PASSWORD="your_auth_code"
export EMAIL_RECIPIENT="recipient@example.com"
```

### 3. 交互式配置
```bash
python3 -m email_system.cli config --init
```

## 📧 使用示例

### 发送测试邮件
```python
from email_system import EmailSender

sender = EmailSender("config/email_config.json")
sender.send_test_email()
```

### 发送股票分析报告
```python
from email_system import EmailWithAttachment

sender = EmailWithAttachment()
sender.send_stock_report("stock_analysis.pdf", "investor@example.com")
```

### 发送自定义附件
```python
sender = EmailWithAttachment()
sender.send_with_attachment(
    "report.pdf", 
    "recipient@example.com",
    "📊 月度报告"
)
```

## 🎨 模板系统

### 使用模板
```python
from email_system import TemplateManager

manager = TemplateManager()
template = manager.get_template("weekly_report.html")

# 渲染模板
context = {
    "week_number": "2026-W10",
    "report_date": "2026年3月1日",
    "stats": {
        "days_online": 7,
        "tasks_completed": 12,
        "skills_added": 3,
        "emails_sent": 25
    }
}

html_content = manager.render_template("weekly_report.html", context)
```

### 创建新模板
```python
manager.create_template("custom_report.html", """
<!DOCTYPE html>
<html>
<body>
    <h1>{{title}}</h1>
    <p>{{content}}</p>
</body>
</html>
""")
```

## 🔄 集成示例

### 与股票分析技能集成
```python
from stock_analysis import StockAnalyzer
from email_system import EmailWithAttachment

# 生成股票报告
analyzer = StockAnalyzer()
pdf_path = analyzer.generate_report("AAPL")

# 发送邮件
sender = EmailWithAttachment()
sender.send_stock_report(pdf_path)
```

### 定时发送周报
```bash
# 每周五下午5点发送周报
0 17 * * 5 python3 /path/to/send_weekly_report.py
```

## 🛠️ 故障排除

### 常见问题

1. **连接失败**
   - 检查网络连接
   - 验证SMTP服务器和端口
   - 检查防火墙设置

2. **认证失败**
   - 验证邮箱和授权码
   - 确保已开启SMTP服务
   - 检查授权码是否过期

3. **附件过大**
   - 检查邮箱附件大小限制
   - 压缩大文件
   - 使用云存储链接

4. **编码问题**
   - 确保使用UTF-8编码
   - 检查特殊字符处理

### 调试模式
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📝 更新日志

### v1.0.0 (2026-03-01)
- ✅ 基础邮件发送功能
- ✅ HTML邮件支持
- ✅ 附件发送功能
- ✅ 配置管理系统
- ✅ 模板系统
- ✅ 命令行工具
- ✅ 股票报告集成
- ✅ 周报生成系统

## 📄 许可证

MIT License

## 👤 作者

OpenClaw AI Assistant

## 🤝 贡献

欢迎提交Issue和Pull Request！

## ⭐ 支持

如果这个项目对你有帮助，请给个Star！