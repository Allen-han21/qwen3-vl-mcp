# Qwen3-VL MCP Server

> 🚀 Local OCR and image analysis powered by Qwen3-VL with **zero API costs**

MCP (Model Context Protocol) server that enables Claude Code and other MCP clients to analyze images using the local Qwen3-VL model through Ollama.

## ✨ Features

- 🆓 **100% Free**: Runs locally with no API costs
- 🌍 **Multilingual**: Supports 32 languages including Korean, English, Chinese, Japanese
- 📄 **OCR Excellence**: Robust text extraction even in challenging conditions (blur, tilt, poor lighting)
- 🖼️ **Image Understanding**: Goes beyond OCR - understands context, layout, and visual elements
- ⚡ **Batch Processing**: Analyze multiple images in one request
- 🔒 **Privacy**: All processing happens locally - no data leaves your machine

## 📋 Prerequisites

1. **Ollama** installed and running ([ollama.com](https://ollama.com))
2. **Qwen3-VL model** pulled:
   ```bash
   ollama pull qwen3-vl
   ```
3. **Claude Code** or any MCP-compatible client
4. **Python 3.10+** and `uv` package manager

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/Allen-han21/qwen3-vl-mcp.git
cd qwen3-vl-mcp
```

### 2. Install dependencies

```bash
uv venv
uv pip install -e .
```

### 3. Register with Claude Code

```bash
claude mcp add --scope user --transport stdio qwen-ocr -- \
  uv --directory ~/path/to/qwen3-vl-mcp run python server.py
```

Replace `~/path/to/qwen3-vl-mcp` with the actual path.

### 4. Restart Claude Code

```bash
exit  # Exit current session
claude  # Start new session
```

## 📖 Usage

Once installed, the MCP server provides two tools that Claude Code can use automatically:

### Tool 1: `analyze_image`

Analyzes a single image with natural language questions.

**Parameters:**
- `image_path` (required): Absolute path to the image file
- `question` (optional): Natural language question about the image
  - Default: "이 이미지의 내용을 자세히 설명해줘."
- `language` (optional): Response language (`ko` or `en`)
  - Default: `ko`

**Example prompts in Claude Code:**

```
User: Analyze this screenshot: /Users/allen/Downloads/screenshot.png

User: What text is in this image? /path/to/document.jpg

User: 이 PDF 첫 페이지를 분석해줘 (after converting to PNG)
```

### Tool 2: `batch_analyze_images`

Analyzes multiple images at once - perfect for multi-page documents.

**Parameters:**
- `image_paths` (required): Array of image file paths
- `question` (optional): Question to ask about each image
- `language` (optional): Response language

**Example:**

```
User: Analyze all pages of this PDF document
      (Claude will convert PDF to images and use batch_analyze_images)
```

## 🎯 Use Cases

### 📄 Document OCR
```
User: Extract all text from this scanned document
      /path/to/scan.png
```

### 📊 Data Extraction
```
User: Convert this table to JSON format
      /path/to/table-screenshot.png
```

### 🖼️ Screenshot Analysis
```
User: What error is shown in this screenshot?
      /path/to/error-screenshot.png
```

### 📚 Multi-page Documents
```
User: Summarize this 24-page PDF presentation
      /path/to/presentation.pdf

      (Claude converts each page to PNG and analyzes with batch_analyze_images)
```

### 🌐 Multilingual Documents
```
User: Translate the Korean text in this image to English
      /path/to/korean-doc.jpg
```

## 🔧 How It Works

```
┌─────────────┐
│ Claude Code │  Detects image analysis need
└──────┬──────┘
       │
       ↓ (calls MCP tool)
┌──────────────────┐
│ qwen-ocr Server  │  Receives request
└────────┬─────────┘
         │
         ↓ (executes command)
┌─────────────────┐
│ Ollama CLI      │  Runs Qwen3-VL model
└────────┬────────┘
         │
         ↓ (returns analysis)
┌─────────────────┐
│ Claude Code     │  Uses result to answer user
└─────────────────┘
```

## 🆚 Comparison with Cloud APIs

| Feature | Qwen3-VL MCP | GPT-4V API | Claude Opus API |
|---------|--------------|------------|-----------------|
| **Cost per image** | $0 | ~$0.01 | ~$0.01 |
| **Privacy** | 100% local | Cloud | Cloud |
| **Languages** | 32 | ~50 | ~50 |
| **Speed** | GPU-dependent | ~2-5s | ~2-5s |
| **Offline** | ✅ Yes | ❌ No | ❌ No |

## 🔍 Model Information

**Qwen3-VL** by Alibaba Cloud:
- **Size**: 6.1 GB (default version)
- **Context**: Images + text
- **Languages**: 32 languages with OCR support
- **Strengths**:
  - Rare characters and ancient scripts
  - Technical terminology
  - Low-light and tilted text
  - Long document structure parsing

## 🐛 Troubleshooting

### Qwen3-VL not found
```bash
# Pull the model
ollama pull qwen3-vl

# Verify it's installed
ollama list
```

### MCP server not loading
```bash
# Check MCP configuration
cat ~/.claude.json

# Verify server path is correct
ls ~/path/to/qwen3-vl-mcp/server.py
```

### Timeout errors
The default timeout is 60 seconds. For large images or slow systems:
1. Consider using a smaller model (`qwen3-vl:2b`)
2. Or upgrade to a GPU-accelerated system

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details

## 🙏 Acknowledgments

- [Qwen Team](https://github.com/QwenLM/Qwen3-VL) for the amazing Qwen3-VL model
- [Ollama](https://ollama.com) for making local LLM deployment easy
- [Anthropic](https://anthropic.com) for the MCP protocol and Claude Code

## 🔗 Links

- [Qwen3-VL GitHub](https://github.com/QwenLM/Qwen3-VL)
- [Ollama](https://ollama.com)
- [MCP Documentation](https://modelcontextprotocol.io)
- [Claude Code](https://www.anthropic.com/claude/code)

---

Made with ❤️ by [Allen-han21](https://github.com/Allen-han21)
