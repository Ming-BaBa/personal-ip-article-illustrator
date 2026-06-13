#!/usr/bin/env bash
# 涂涂 skill 接入测试 - 跑通 API 调用，生成 1 张样片
# 用法：bash first_test.sh

set -e

if [ -z "$ARK_API_KEY" ]; then
  echo "ERROR: 请先设置 API Key"
  echo "  export ARK_API_KEY=\"你的火山方舟 API Key\""
  exit 1
fi

cd "$(dirname "$0")/.."

mkdir -p assets/examples

PROMPT='Generate one standalone 16:9 horizontal Chinese article illustration. Soft cream background. Watercolor kawaii style, rounded thin hand-drawn lines. Lots of breathing white space. Warm, gentle, friendly. Recurring IP character required: 涂涂 (Tutu), a kawaii artist robot with FIXED CORE: rounded white dome head, rectangular screen face with light-blue border, simple dot eyes + small smiling mouth + pink cheeks, thin black antenna ending in a yellow ball, gray mechanical joints at shoulders/elbows/knees. SWAPPABLE: light-blue beret with yellow star, yellow scarf bow, holding a paintbrush and wooden palette. Theme: testing Tutu IP consistency. Composition: Tutu center, painting on a canvas, paint dots floating around, one short Chinese label 涂涂. Color: light blue + white + yellow + pink cheeks. Constraints: watercolor pencil hand-drawn, not 3D, not vector, not pure white background, not grotesque. Warm, clear, not childish.'

echo "=== 测试 1：API 联通性 + IP 形象稳定性 ==="
python3 tools/tutu_gen.py "$PROMPT" assets/examples/00-ip-test.png

echo ""
echo "=== 完成 ==="
echo "图片已生成：assets/examples/00-ip-test.png"
echo "请打开查看涂涂 IP 是否符合预期，然后决定是否调整 tutu-ip.md / style-dna.md"
