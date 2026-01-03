# anthropics-skills-demo

一个极简的 Python 示例工程，演示如何用 `anthropics.skills` 的思路注册和调用“技能”函数。示例避免了外部依赖，便于在离线环境中理解和试跑。

## 快速开始

1. 创建虚拟环境并激活（可选）：

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. 运行演示脚本：

   ```bash
   # 列出技能
   python demo.py list

   # 调用技能（payload 需是 JSON）
   python demo.py call greet '{"name": "小明"}'
   python demo.py call estimate_shipping '{"weight_kg": 2.5, "distance_km": 80}'
   python demo.py call summarize '{"text": "这是一段需要摘要的长文本", "max_words": 5}'
   ```

## 示例说明

- `anthropics/skills.py`：一个轻量级的技能注册器，演示如何用装饰器收集技能并按名称调用。
- `demo.py`：定义了三个技能（问候、运费估算、文本摘要），并提供命令行入口展示注册与调用流程。
- `tests/test_skills.py`：基础单元测试，验证注册、列出和调用技能的最小行为。

> 如果你有官方的 `anthropics.skills` 依赖，可把其中的注册/调用逻辑替换成真实 SDK，即可无缝迁移到实际场景。
