"""
Git Hooks 安装脚本

功能：
1. 配置 Git 使用自定义 hooks 目录
2. 在 Windows 上创建兼容的 hook 文件
3. 验证 hooks 是否正确安装

使用方法：
    python backend/scripts/install_hooks.py
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path


def get_project_root():
    """获取项目根目录"""
    script_dir = Path(__file__).parent
    return script_dir.parent.parent


def check_git_installed():
    """检查 Git 是否已安装"""
    try:
        subprocess.run(['git', '--version'], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def is_git_repository(project_root):
    """检查是否在 Git 仓库中"""
    git_dir = project_root / '.git'
    return git_dir.exists()


def configure_hooks_path(project_root):
    """配置 Git hooks 路径"""
    hooks_path = '.githooks'
    
    try:
        # 配置 Git 使用自定义 hooks 目录
        subprocess.run(
            ['git', 'config', 'core.hooksPath', hooks_path],
            cwd=str(project_root),
            check=True
        )
        print(f"✅ Git hooks 路径已配置: {hooks_path}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 配置失败: {e}")
        return False


def make_hooks_executable(project_root):
    """使 hooks 文件可执行（Unix/Linux/Mac）"""
    hooks_dir = project_root / '.githooks'
    
    if not hooks_dir.exists():
        print(f"❌ Hooks 目录不存在: {hooks_dir}")
        return False
    
    # 在 Unix 系统上设置执行权限
    if os.name != 'nt':  # 非 Windows
        for hook_file in hooks_dir.glob('*'):
            if hook_file.is_file() and not hook_file.suffix:
                try:
                    os.chmod(hook_file, 0o755)
                    print(f"✅ 设置执行权限: {hook_file.name}")
                except Exception as e:
                    print(f"⚠️  无法设置执行权限 {hook_file.name}: {e}")
    
    return True


def create_windows_hooks(project_root):
    """在 Windows 上创建批处理版本的 hooks"""
    if os.name != 'nt':
        return True
    
    hooks_dir = project_root / '.githooks'
    
    # 检查是否已有 .bat 版本
    pre_commit_bat = hooks_dir / 'pre-commit.bat'
    if pre_commit_bat.exists():
        print(f"✅ Windows hook 已存在: {pre_commit_bat.name}")
        return True
    
    # 如果需要，可以自动创建
    print("ℹ️  Windows 系统将使用 pre-commit.bat")
    return True


def verify_installation(project_root):
    """验证 hooks 是否正确安装"""
    try:
        # 检查 Git 配置
        result = subprocess.run(
            ['git', 'config', 'core.hooksPath'],
            cwd=str(project_root),
            capture_output=True,
            text=True,
            check=True
        )
        
        hooks_path = result.stdout.strip()
        if hooks_path == '.githooks':
            print(f"✅ Git hooks 配置验证成功: {hooks_path}")
            return True
        else:
            print(f"⚠️  Git hooks 路径不正确: {hooks_path}")
            return False
    except subprocess.CalledProcessError:
        print("⚠️  无法验证 Git hooks 配置")
        return False


def test_hook(project_root):
    """测试 hook 是否可以运行"""
    hook_script = project_root / '.githooks' / 'pre-commit'
    
    if not hook_script.exists():
        print(f"⚠️  Hook 脚本不存在: {hook_script}")
        return False
    
    print("\n🧪 测试 pre-commit hook...")
    print("   (这将运行一次 hook 脚本)")
    
    try:
        if os.name == 'nt':  # Windows
            result = subprocess.run(
                ['python', str(hook_script)],
                cwd=str(project_root),
                capture_output=True,
                text=True,
                timeout=10
            )
        else:  # Unix/Linux/Mac
            result = subprocess.run(
                [str(hook_script)],
                cwd=str(project_root),
                capture_output=True,
                text=True,
                timeout=10
            )
        
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
        
        print("✅ Hook 测试完成")
        return True
    except subprocess.TimeoutExpired:
        print("⚠️  Hook 执行超时")
        return False
    except Exception as e:
        print(f"⚠️  Hook 测试失败: {e}")
        return False


def main():
    """主函数"""
    print("="*60)
    print("🔧 Git Hooks 安装工具")
    print("="*60 + "\n")
    
    # 获取项目根目录
    project_root = get_project_root()
    print(f"📁 项目目录: {project_root}\n")
    
    # 检查 Git
    if not check_git_installed():
        print("❌ 错误: Git 未安装或不在 PATH 中")
        return 1
    print("✅ Git 已安装\n")
    
    # 检查是否在 Git 仓库中
    if not is_git_repository(project_root):
        print("❌ 错误: 当前目录不是 Git 仓库")
        print("   请先执行: git init")
        return 1
    print("✅ 当前在 Git 仓库中\n")
    
    # 检查 hooks 目录
    hooks_dir = project_root / '.githooks'
    if not hooks_dir.exists():
        print(f"❌ 错误: Hooks 目录不存在: {hooks_dir}")
        return 1
    print(f"✅ Hooks 目录存在\n")
    
    # 配置 hooks 路径
    print("📝 配置 Git hooks 路径...")
    if not configure_hooks_path(project_root):
        return 1
    print()
    
    # 设置执行权限（Unix/Linux/Mac）
    if os.name != 'nt':
        print("🔐 设置执行权限...")
        make_hooks_executable(project_root)
        print()
    else:
        print("💻 Windows 系统 - 跳过执行权限设置")
        create_windows_hooks(project_root)
        print()
    
    # 验证安装
    print("🔍 验证安装...")
    if not verify_installation(project_root):
        print("⚠️  验证失败，但 hooks 可能已正确配置")
    print()
    
    # 测试 hook
    test_hook(project_root)
    
    print("\n" + "="*60)
    print("✅ Git Hooks 安装完成！")
    print("="*60)
    print("\n📖 使用说明:")
    print("   - 每次提交时会自动检测 models.py 变更")
    print("   - 如果检测到变更，会提醒你更新文档")
    print("   - 可以选择自动生成文档")
    print("\n🔧 卸载方法:")
    print("   git config --unset core.hooksPath")
    print("\n⚠️  注意事项:")
    print("   - 确保 Python 环境已配置")
    print("   - 首次使用前请测试 hook 是否正常工作")
    print()
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
