#!/usr/bin/env python3
"""
Qwen3-VL OCR MCP Server
로컬 Ollama로 이미지를 분석하는 MCP 도구
"""

import subprocess
import json
from pathlib import Path
from mcp.server import Server
from mcp.types import Tool, TextContent
import mcp.server.stdio

app = Server("qwen-ocr")

@app.list_tools()
async def list_tools() -> list[Tool]:
    """사용 가능한 도구 목록"""
    return [
        Tool(
            name="analyze_image",
            description="Analyze image using local Qwen3-VL model. Use this when you need to: extract text from images (OCR), understand image content, analyze screenshots, read documents/PDFs converted to images. This tool runs locally with no API costs.",
            inputSchema={
                "type": "object",
                "properties": {
                    "image_path": {
                        "type": "string",
                        "description": "Absolute path to the image file (PNG, JPG, etc.)"
                    },
                    "question": {
                        "type": "string",
                        "description": "Question or instruction about the image in natural language. Examples: '이 이미지의 텍스트를 추출해줘', 'Summarize this document', 'What does this screenshot show?'",
                        "default": "이 이미지의 내용을 자세히 설명해줘."
                    },
                    "language": {
                        "type": "string",
                        "enum": ["ko", "en"],
                        "description": "Response language preference",
                        "default": "ko"
                    }
                },
                "required": ["image_path"]
            }
        ),
        Tool(
            name="batch_analyze_images",
            description="Analyze multiple images in batch. Useful for multi-page documents or comparing multiple screenshots.",
            inputSchema={
                "type": "object",
                "properties": {
                    "image_paths": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of absolute paths to image files"
                    },
                    "question": {
                        "type": "string",
                        "description": "Question to ask about each image",
                        "default": "이 이미지의 내용을 요약해줘."
                    },
                    "language": {
                        "type": "string",
                        "enum": ["ko", "en"],
                        "default": "ko"
                    }
                },
                "required": ["image_paths"]
            }
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """도구 실행"""

    if name == "analyze_image":
        image_path = arguments["image_path"]
        question = arguments.get("question", "이 이미지의 내용을 자세히 설명해줘.")
        language = arguments.get("language", "ko")

        # 파일 존재 확인
        if not Path(image_path).exists():
            return [TextContent(
                type="text",
                text=f"Error: Image file not found: {image_path}"
            )]

        # Qwen3-VL 실행
        try:
            result = subprocess.run(
                ["ollama", "run", "qwen3-vl", question, image_path],
                capture_output=True,
                text=True,
                timeout=60
            )

            if result.returncode != 0:
                return [TextContent(
                    type="text",
                    text=f"Error running Qwen3-VL: {result.stderr}"
                )]

            # 출력에서 ANSI 코드 제거
            output = result.stdout.strip()
            # stderr에는 로딩 애니메이션이 있으므로 무시

            return [TextContent(
                type="text",
                text=f"## Qwen3-VL Analysis\n\n**Image:** {image_path}\n**Question:** {question}\n\n---\n\n{output}"
            )]

        except subprocess.TimeoutExpired:
            return [TextContent(
                type="text",
                text="Error: Qwen3-VL analysis timed out (60s limit)"
            )]
        except Exception as e:
            return [TextContent(
                type="text",
                text=f"Error: {str(e)}"
            )]

    elif name == "batch_analyze_images":
        image_paths = arguments["image_paths"]
        question = arguments.get("question", "이 이미지의 내용을 요약해줘.")
        language = arguments.get("language", "ko")

        results = []
        for idx, image_path in enumerate(image_paths, 1):
            if not Path(image_path).exists():
                results.append(f"## Page {idx}\n\n**Error:** File not found: {image_path}\n")
                continue

            try:
                result = subprocess.run(
                    ["ollama", "run", "qwen3-vl", question, image_path],
                    capture_output=True,
                    text=True,
                    timeout=60
                )

                if result.returncode != 0:
                    results.append(f"## Page {idx}\n\n**Error:** {result.stderr}\n")
                else:
                    output = result.stdout.strip()
                    results.append(f"## Page {idx}\n\n{output}\n")

            except Exception as e:
                results.append(f"## Page {idx}\n\n**Error:** {str(e)}\n")

        combined = "\n---\n\n".join(results)
        return [TextContent(
            type="text",
            text=f"# Batch Analysis Results\n\n{combined}"
        )]

    return [TextContent(type="text", text=f"Unknown tool: {name}")]


async def main():
    """MCP 서버 시작"""
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
