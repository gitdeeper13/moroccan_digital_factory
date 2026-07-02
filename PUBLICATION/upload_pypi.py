#!/usr/bin/env python3

"""Moroccan Digital Factory Upload v1.0.0 - PyPI"""

import requests
import hashlib
import os
import glob
import sys


print("="*60)
print("🇲🇦 Moroccan Digital Factory v1.0.0 Upload - PyPI")
print("="*60)

try:
    with open('README.md', 'r', encoding='utf-8') as f:
        readme = f.read()
    print(f"📄 README.md: {len(readme)} حرف")
except:
    readme = "Moroccan Digital Factory - Phased Implementation Framework"

# البحث عن ملفات التوزيع
wheel_files = glob.glob("dist/*.whl")
tar_files = glob.glob("dist/*.tar.gz")

if not wheel_files and not tar_files:
    print("\n📦 جاري بناء الحزمة...")
    os.system("python -m build")
    wheel_files = glob.glob("dist/*.whl")
    tar_files = glob.glob("dist/*.tar.gz")

if not wheel_files and not tar_files:
    print("\n❌ لا توجد ملفات توزيع")
    sys.exit(1)

print(f"\n📦 الملفات المكتشفة:")
for f in wheel_files + tar_files:
    print(f"   • {os.path.basename(f)}")

# رفع الملفات
success = True
for filepath in wheel_files + tar_files:
    filename = os.path.basename(filepath)
    print(f"\n📤 رفع: {filename}")

    if filename.endswith('.tar.gz'):
        filetype = 'sdist'
        pyversion = 'source'
    else:
        filetype = 'bdist_wheel'
        pyversion = 'py3'

    with open(filepath, 'rb') as f:
        content = f.read()
    md5_hash = hashlib.md5(content).hexdigest()
    sha256_hash = hashlib.sha256(content).hexdigest()

    data = {
        ':action': 'file_upload',
        'metadata_version': '2.1',
        'name': 'moroccan_digital_factory',
        'version': '1.0.0',
        'filetype': filetype,
        'pyversion': pyversion,
        'md5_digest': md5_hash,
        'sha256_digest': sha256_hash,
        'description': readme,
        'description_content_type': 'text/markdown',
        'author': 'Samir Baladi',
        'author_email': 'gitdeeper@gmail.com',
        'license': 'MIT',
        'summary': 'A Phased Implementation Framework for Moroccan Digital and Knowledge Sovereignty',
        'home_page': 'https://moroccan-ai.netlify.app',
        'requires_python': '>=3.11',
        'keywords': 'morocco, digital-sovereignty, cloud-first, darija, nlp'
    }

    try:
        response = requests.post(
            'https://upload.pypi.org/legacy/',
            files={'content': (filename, content, 'application/octet-stream')},
            data=data,
            auth=('__token__', TOKEN),
            timeout=120
        )

        print(f"   ✅ الحالة: {response.status_code}")

        if response.status_code in [200, 201]:
            print("   ✅✅✅ نجاح!")
        else:
            print(f"   ❌ خطأ: {response.text[:300]}")
            success = False
    except Exception as e:
        print(f"   ❌ استثناء: {str(e)}")
        success = False

print("\n" + "="*60)
if success:
    print("✅ تم رفع الحزمة بنجاح!")
    print("🔗 https://pypi.org/project/moroccan_digital_factory/1.0.0/")
else:
    print("⚠️ حدثت بعض الأخطاء أثناء الرفع.")
print("="*60)
