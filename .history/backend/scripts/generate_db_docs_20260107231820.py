"""
数据库文档自动生成脚本

功能：
1. 扫描所有Django应用的models.py文件
2. 提取模型定义、字段信息、注释等
3. 生成包含中文注释的数据库文档DATABASE.md
4. 记录变更历史到CHANGELOG.md
5. 支持版本化归档（基于Git commit或migration版本）

使用方法：
    python backend/scripts/generate_db_docs.py
    python backend/scripts/generate_db_docs.py -m "变更说明"
    python backend/scripts/generate_db_docs.py --version
    python backend/scripts/generate_db_docs.py --archive
"""

import os
import sys
import ast
import inspect
import shutil
import hashlib
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any, Optional

# 添加项目路径到Python路径
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

# 配置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
import django
django.setup()

from django.apps import apps
from django.db import models


class DatabaseDocGenerator:
    """数据库文档生成器"""
    
    def __init__(self, enable_versioning=True):
        self.docs_dir = BASE_DIR.parent / 'docs' / 'database'
        self.docs_dir.mkdir(parents=True, exist_ok=True)
        self.database_doc_path = self.docs_dir / 'DATABASE.md'
        self.changelog_path = self.docs_dir / 'CHANGELOG.md'
        
        # 版本化目录
        self.enable_versioning = enable_versioning
        self.versions_dir = self.docs_dir / 'versions'
        if self.enable_versioning:
            self.versions_dir.mkdir(parents=True, exist_ok=True)
        
    def get_field_info(self, field) -> Dict[str, Any]:
        """获取字段详细信息"""
        info = {
            'name': field.name,
            'type': field.get_internal_type(),
            'verbose_name': str(field.verbose_name),
            'help_text': field.help_text or '',
            'null': field.null,
            'blank': field.blank,
            'unique': field.unique,
            'default': None,
            'max_length': getattr(field, 'max_length', None),
            'choices': None,
            'related_model': None,
            'on_delete': None,
        }
        
        # 获取默认值
        if field.has_default():
            default = field.default
            if callable(default):
                info['default'] = f"{default.__name__}()"
            elif default != models.NOT_PROVIDED:
                info['default'] = str(default)
        
        # 获取choices
        if field.choices:
            info['choices'] = [(k, v) for k, v in field.choices]
        
        # 获取外键信息
        if isinstance(field, (models.ForeignKey, models.OneToOneField)):
            info['related_model'] = field.related_model.__name__
            info['on_delete'] = field.remote_field.on_delete.__name__
        elif isinstance(field, models.ManyToManyField):
            info['related_model'] = field.related_model.__name__
        
        return info
    
    def get_model_docstring(self, model) -> str:
        """获取模型的文档字符串"""
        return inspect.getdoc(model) or "无描述"
    
    def get_model_methods(self, model) -> List[Dict[str, str]]:
        """获取模型的自定义方法"""
        methods = []
        for name, method in inspect.getmembers(model, predicate=inspect.isfunction):
            if not name.startswith('_') and name not in ['clean', 'save', 'delete', 'validate_unique']:
                doc = inspect.getdoc(method) or "无描述"
                methods.append({
                    'name': name,
                    'doc': doc
                })
        return methods
    
    def get_model_indexes(self, model) -> List[Dict[str, Any]]:
        """获取模型的索引信息"""
        indexes = []
        if hasattr(model._meta, 'indexes'):
            for idx in model._meta.indexes:
                indexes.append({
                    'fields': idx.fields,
                    'name': idx.name or 'unnamed'
                })
        return indexes
    
    def get_model_unique_together(self, model) -> List[tuple]:
        """获取模型的unique_together约束"""
        return list(model._meta.unique_together)
    
    def generate_field_table(self, fields: List[Dict[str, Any]]) -> str:
        """生成字段信息表格"""
        lines = [
            "| 字段名 | 类型 | 中文名称 | 必填 | 唯一 | 默认值 | 说明 |",
            "|--------|------|----------|------|------|--------|------|"
        ]
        
        for field in fields:
            required = "✓" if not field['blank'] and not field['null'] else ""
            unique = "✓" if field['unique'] else ""
            default = field['default'] or "-"
            
            # 构建说明列
            help_parts = []
            if field['help_text']:
                help_parts.append(str(field['help_text']))
            if field['max_length']:
                help_parts.append(f"最大长度: {field['max_length']}")
            if field['choices']:
                choices_str = ", ".join([f"{k}={str(v)}" for k, v in field['choices']])
                help_parts.append(f"可选值: {choices_str}")
            if field['related_model']:
                help_parts.append(f"关联: {field['related_model']}")
                if field['on_delete']:
                    help_parts.append(f"删除策略: {field['on_delete']}")
            
            help_text = " | ".join(help_parts) if help_parts else "-"
            
            lines.append(
                f"| {field['name']} | {field['type']} | {field['verbose_name']} | "
                f"{required} | {unique} | {default} | {help_text} |"
            )
        
        return "\n".join(lines)
    
    def generate_model_doc(self, model) -> str:
        """生成单个模型的文档"""
        model_name = model.__name__
        table_name = model._meta.db_table
        docstring = self.get_model_docstring(model)
        
        doc_lines = [
            f"### {model_name}",
            "",
            f"**数据库表名：** `{table_name}`",
            "",
            f"**模型说明：** {docstring}",
            "",
        ]
        
        # 获取字段信息
        fields = []
        for field in model._meta.get_fields():
            if not field.many_to_many and not field.one_to_many:
                fields.append(self.get_field_info(field))
        
        doc_lines.append("#### 字段信息")
        doc_lines.append("")
        doc_lines.append(self.generate_field_table(fields))
        doc_lines.append("")
        
        # 索引信息
        indexes = self.get_model_indexes(model)
        if indexes:
            doc_lines.append("#### 索引")
            doc_lines.append("")
            for idx in indexes:
                doc_lines.append(f"- **{idx['name']}**: {', '.join(idx['fields'])}")
            doc_lines.append("")
        
        # unique_together约束
        unique_together = self.get_model_unique_together(model)
        if unique_together:
            doc_lines.append("#### 唯一性约束")
            doc_lines.append("")
            for constraint in unique_together:
                doc_lines.append(f"- {', '.join(constraint)}")
            doc_lines.append("")
        
        # 自定义方法
        methods = self.get_model_methods(model)
        if methods:
            doc_lines.append("#### 模型方法")
            doc_lines.append("")
            for method in methods:
                doc_lines.append(f"- **{method['name']}()**: {method['doc']}")
            doc_lines.append("")
        
        doc_lines.append("---")
        doc_lines.append("")
        
        return "\n".join(doc_lines)
    
    def generate_database_doc(self):
        """生成完整的数据库文档"""
        print("🔍 开始扫描数据库模型...")
        
        doc_content = [
            "# 数据库文档",
            "",
            f"**生成时间：** {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}",
            "",
            "## 概述",
            "",
            "本文档包含吸烟识别系统的所有数据库表结构定义，包括字段说明、约束和索引信息。",
            "所有字段都包含中文注释，便于开发和维护。",
            "",
            "⚠️ **重要提示：**",
            "- 任何数据库模型变更必须更新此文档",
            "- AI助手在进行数据库操作前必须先阅读此文档",
            "- 字段命名遵循snake_case规范",
            "- 表名使用复数形式",
            "",
            "---",
            "",
            "## 数据库表列表",
            "",
        ]
        
        # 获取所有应用和模型
        app_models = {}
        for app_config in apps.get_app_configs():
            if app_config.name.startswith('apps.'):
                app_name = app_config.name.split('.')[-1]
                models_list = [model for model in app_config.get_models()]
                if models_list:
                    app_models[app_name] = models_list
        
        # 生成目录
        for app_name, models_list in sorted(app_models.items()):
            doc_content.append(f"### {app_name} 模块")
            doc_content.append("")
            for model in models_list:
                doc_content.append(f"- [{model.__name__}](#{model.__name__.lower()}) - {model._meta.db_table}")
            doc_content.append("")
        
        doc_content.append("---")
        doc_content.append("")
        
        # 生成每个模型的详细文档
        doc_content.append("## 数据表详细定义")
        doc_content.append("")
        
        for app_name, models_list in sorted(app_models.items()):
            doc_content.append(f"## {app_name.upper()} 模块")
            doc_content.append("")
            
            for model in models_list:
                print(f"  📝 处理模型: {app_name}.{model.__name__}")
                doc_content.append(self.generate_model_doc(model))
        
        # 写入文件
        with open(self.database_doc_path, 'w', encoding='utf-8') as f:
            f.write("\n".join(doc_content))
        
        print(f"✅ 数据库文档已生成: {self.database_doc_path}")
        return self.database_doc_path
    
    def update_changelog(self, message: str = None):
        """更新变更日志"""
        timestamp = datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')
        
        # 读取现有日志
        existing_content = ""
        if self.changelog_path.exists():
            with open(self.changelog_path, 'r', encoding='utf-8') as f:
                existing_content = f.read()
        
        # 如果是新文件，添加标题
        if not existing_content:
            existing_content = "# 数据库变更日志\n\n本文档记录所有数据库结构的变更历史。\n\n---\n\n"
        
        # 添加新的变更记录
        new_entry = f"## {timestamp}\n\n"
        if message:
            new_entry += f"{message}\n\n"
        else:
            new_entry += "数据库文档已自动更新\n\n"
        
        new_entry += "---\n\n"
        
        # 插入到标题后
        parts = existing_content.split("---\n\n", 1)
        if len(parts) == 2:
            new_content = parts[0] + "---\n\n" + new_entry + parts[1]
        else:
            new_content = existing_content + new_entry
        
        with open(self.changelog_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"✅ 变更日志已更新: {self.changelog_path}")
    
    def run(self, changelog_message: Optional[str] = None):
        """执行文档生成"""
        print("\n" + "="*60)
        print("📚 数据库文档自动生成工具")
        print("="*60 + "\n")
        
        self.generate_database_doc()
        self.update_changelog(changelog_message)
        
        print("\n" + "="*60)
        print("✨ 文档生成完成！")
        print("="*60 + "\n")


if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='生成数据库文档')
    parser.add_argument('-m', '--message', type=str, help='变更说明', default=None)
    
    args = parser.parse_args()
    
    generator = DatabaseDocGenerator()
    generator.run(changelog_message=args.message)
