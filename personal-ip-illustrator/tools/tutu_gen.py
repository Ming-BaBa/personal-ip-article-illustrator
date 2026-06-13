#!/usr/bin/env python3
"""涂涂配图生图脚本 - 调用豆包 Seedream API

用 curl 做 HTTP 请求，避免 macOS Python urllib 的 SSL 证书问题。

Usage:
  export ARK_API_KEY="your-volcengine-ark-api-key"
  python3 tutu_gen.py "<prompt>" [output.png]

Env:
  ARK_API_KEY  必填，火山方舟 API Key
  ARK_MODEL    可选，默认 doubao-seedream-5-0-260128（Seedream 5.0，质量最好）
  ARK_SIZE     可选，默认 2560x1440（16:9 2K，Seedream 5.0 要求 ≥3.7M 像素）
"""

import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

URL = "https://ark.cn-beijing.volces.com/api/v3/images/generations"


def _curl_post(url: str, headers: dict, payload: dict, timeout: int = 180) -> dict:
    cmd = ["curl", "-sS", "--max-time", str(timeout), "-X", "POST", url]
    for k, v in headers.items():
        cmd.extend(["-H", f"{k}: {v}"])
    cmd.extend(["-d", json.dumps(payload)])

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"curl error: {result.stderr}")

    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError as e:
        sys.exit(f"failed to parse response as JSON: {e}\nResponse: {result.stdout}")


def _curl_download(url: str, output_path: str, timeout: int = 60):
    result = subprocess.run(
        ["curl", "-sS", "--max-time", str(timeout), "-o", output_path, url],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        sys.exit(f"curl download error: {result.stderr}")


def generate(prompt: str, output_path: str = None) -> str:
    api_key = os.environ.get("ARK_API_KEY")
    if not api_key:
        sys.exit("ERROR: ARK_API_KEY 未设置。先 export ARK_API_KEY=...")

    model = os.environ.get("ARK_MODEL", "doubao-seedream-5-0-260128")
    size = os.environ.get("ARK_SIZE", "2560x1440")

    payload = {
        "model": model,
        "prompt": prompt,
        "size": size,
        "response_format": "url",
    }
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    print(f"[tutu] model={model} size={size} prompt={len(prompt)}chars", file=sys.stderr)
    data = _curl_post(URL, headers, payload)

    if "error" in data:
        sys.exit(f"API error: {json.dumps(data['error'], ensure_ascii=False)}")

    image_url = data["data"][0]["url"]
    print("[tutu] generated, downloading...", file=sys.stderr)

    if output_path is None:
        Path("generated").mkdir(exist_ok=True)
        output_path = f"generated/tutu_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    _curl_download(image_url, output_path)

    print(f"[tutu] saved -> {output_path}", file=sys.stderr)
    return output_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: tutu_gen.py <prompt> [output.png]")
    prompt = sys.argv[1]
    output = sys.argv[2] if len(sys.argv) > 2 else None
    print(generate(prompt, output))
