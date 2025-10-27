#!/usr/bin/env python3
"""
Installation Verification Script
Checks if all components are properly installed and configured
"""

import sys
import os
from pathlib import Path

def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def check_python_version():
    """Check Python version"""
    print("\n✓ Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"  ✓ Python {version.major}.{version.minor}.{version.micro} (OK)")
        return True
    else:
        print(f"  ✗ Python {version.major}.{version.minor}.{version.micro} (Need 3.8+)")
        return False

def check_files():
    """Check if all required files exist"""
    print("\n✓ Checking project files...")
    
    required_files = [
        'main.py',
        'requirements.txt',
        'config.yaml',
        '.env.example',
        'src/__init__.py',
        'src/config.py',
        'src/ai_engine.py',
        'src/youtube_manager.py',
        'src/thumbnail_generator.py',
        'src/scheduler.py',
        'src/cli.py',
    ]
    
    all_exist = True
    for file in required_files:
        if Path(file).exists():
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} (MISSING)")
            all_exist = False
    
    return all_exist

def check_documentation():
    """Check if documentation exists"""
    print("\n✓ Checking documentation...")
    
    docs = [
        'START_HERE.md',
        'GETTING_STARTED.md',
        'SETUP.md',
        'README_YOUTUBE_AGENT.md',
        'PROJECT_OVERVIEW.md',
    ]
    
    all_exist = True
    for doc in docs:
        if Path(doc).exists():
            print(f"  ✓ {doc}")
        else:
            print(f"  ✗ {doc} (MISSING)")
            all_exist = False
    
    return all_exist

def check_dependencies():
    """Check if dependencies can be imported"""
    print("\n✓ Checking dependencies...")
    
    dependencies = [
        ('dotenv', 'python-dotenv'),
        ('yaml', 'pyyaml'),
        ('openai', 'openai'),
        ('PIL', 'Pillow'),
        ('schedule', 'schedule'),
        ('colorama', 'colorama'),
    ]
    
    all_installed = True
    for module, package in dependencies:
        try:
            __import__(module)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} (NOT INSTALLED)")
            all_installed = False
    
    return all_installed

def check_configuration():
    """Check if configuration is set up"""
    print("\n✓ Checking configuration...")
    
    if Path('.env').exists():
        print("  ✓ .env file exists")
        env_ok = True
    else:
        print("  ✗ .env file not found (copy from .env.example)")
        env_ok = False
    
    if Path('config.yaml').exists():
        print("  ✓ config.yaml exists")
        config_ok = True
    else:
        print("  ✗ config.yaml not found")
        config_ok = False
    
    return env_ok and config_ok

def check_syntax():
    """Check Python syntax"""
    print("\n✓ Checking Python syntax...")
    
    python_files = [
        'main.py',
        'src/__init__.py',
        'src/config.py',
        'src/ai_engine.py',
        'src/youtube_manager.py',
        'src/thumbnail_generator.py',
        'src/scheduler.py',
        'src/cli.py',
    ]
    
    all_valid = True
    for file in python_files:
        try:
            with open(file, 'r') as f:
                compile(f.read(), file, 'exec')
            print(f"  ✓ {file}")
        except SyntaxError as e:
            print(f"  ✗ {file} (SYNTAX ERROR: {e})")
            all_valid = False
    
    return all_valid

def main():
    """Run all checks"""
    print_header("YouTube Automation AI Agent - Installation Verification")
    
    checks = [
        ("Python Version", check_python_version),
        ("Project Files", check_files),
        ("Documentation", check_documentation),
        ("Dependencies", check_dependencies),
        ("Configuration", check_configuration),
        ("Python Syntax", check_syntax),
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n  ✗ Error checking {name}: {e}")
            results.append((name, False))
    
    # Summary
    print_header("Verification Summary")
    
    all_passed = True
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"  {status} - {name}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 60)
    
    if all_passed:
        print("\n✓ All checks passed! Your installation is ready.")
        print("\nNext steps:")
        print("  1. Setup your API keys in .env")
        print("  2. Configure config.yaml for your channel")
        print("  3. Run: python3 main.py workflow")
        print("\nRead START_HERE.md to get started!")
        return 0
    else:
        print("\n✗ Some checks failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("  - Install dependencies: pip install -r requirements.txt")
        print("  - Copy .env file: cp .env.example .env")
        print("  - Check file permissions")
        print("\nSee SETUP.md for detailed instructions.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
