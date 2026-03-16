#!/bin/bash

# 脚本名: run_gem5.sh

# 切换到 gem5 的源代码目录
cd /usr/code/gem5

# 运行 gem5 模拟器，使用 run4.py 作为配置脚本
build/RISCV/gem5.opt /usr/code/sd/gem5_assignment_template/run5.py
