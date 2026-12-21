# -*- coding: utf-8 -*-
import ast
import os
import py_compile
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = [
    "scripts/test_runner.py",
    "scripts/base/spider.py",
    "examples/示例蜘蛛.py",
]
for rel in files:
    path = os.path.join(ROOT, rel)
    py_compile.compile(path, doraise=True)
    ast.parse(open(path, encoding="utf-8").read(), feature_version=(3, 8))
    print("OK", rel)
for rel in ["SKILL.md", "README.md", "SHELL_COMPAT.md", "requirements.txt"]:
    assert os.path.isfile(os.path.join(ROOT, rel)), rel
    print("OK", rel)
print("selftest PASS")
