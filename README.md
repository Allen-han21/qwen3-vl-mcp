# Qwen3-VL MCP Server

> 🚀 로컬에서 실행하는 OCR(광학 문자 인식) 및 이미지 분석 - **API 비용 제로**

MCP (Model Context Protocol, 모델 컨텍스트 프로토콜) 서버로, Claude Code 및 다른 MCP 클라이언트에서 로컬 Qwen3-VL 모델을 통해 이미지를 분석할 수 있게 합니다.

## ✨ 주요 특징 (Features)

- 🆓 **100% 무료**: 로컬 실행으로 API 비용 없음
- 🌍 **다국어 지원**: 한국어, 영어, 중국어, 일본어 포함 32개 언어
- 📄 **강력한 OCR**: 흐릿함, 기울어짐, 저조도 등 어려운 조건에서도 텍스트 추출
- 🖼️ **이미지 이해**: 단순 OCR을 넘어 맥락, 레이아웃, 시각적 요소 이해
- ⚡ **배치 처리 (Batch Processing)**: 한 번에 여러 이미지 분석
- 🔒 **프라이버시**: 모든 처리가 로컬에서 진행 - 데이터가 외부로 나가지 않음

## 📋 사전 요구사항 (Prerequisites)

1. **Ollama** 설치 및 실행 ([ollama.com](https://ollama.com))
2. **Qwen3-VL 모델** 다운로드:
   ```bash
   ollama pull qwen3-vl
   ```
3. **Claude Code** 또는 MCP 호환 클라이언트
4. **Python 3.10+** 및 `uv` 패키지 관리자

## 🚀 설치 방법 (Installation)

### 1. 저장소 복제 (Clone)

```bash
git clone https://github.com/Allen-han21/qwen3-vl-mcp.git
cd qwen3-vl-mcp
```

### 2. 의존성 설치 (Install dependencies)

```bash
uv venv
uv pip install -e .
```

### 3. Claude Code에 등록 (Register)

```bash
claude mcp add --scope user --transport stdio qwen-ocr -- \
  uv --directory ~/path/to/qwen3-vl-mcp run python server.py
```

`~/path/to/qwen3-vl-mcp`를 실제 경로로 바꿔주세요.

### 4. Claude Code 재시작 (Restart)

```bash
exit  # 현재 세션 종료
claude  # 새 세션 시작
```

## 📖 사용 방법 (Usage)

설치 후, MCP 서버는 Claude Code가 자동으로 사용할 수 있는 두 가지 도구를 제공합니다:

### 도구 1: `analyze_image` (단일 이미지 분석)

자연어 질문으로 이미지를 분석합니다.

**파라미터 (Parameters):**
- `image_path` (필수): 이미지 파일의 절대 경로
- `question` (선택): 이미지에 대한 자연어 질문
  - 기본값: "이 이미지의 내용을 자세히 설명해줘."
- `language` (선택): 응답 언어 (`ko` 또는 `en`)
  - 기본값: `ko`

**Claude Code 사용 예시:**

```
User: 이 스크린샷을 분석해줘: /Users/allen/Downloads/screenshot.png

User: 이 이미지에 어떤 텍스트가 있어? /path/to/document.jpg

User: 이 PDF 첫 페이지를 분석해줘 (PNG로 변환 후)
```

### 도구 2: `batch_analyze_images` (배치 분석)

여러 이미지를 한 번에 분석 - 다중 페이지 문서에 최적화.

**파라미터 (Parameters):**
- `image_paths` (필수): 이미지 파일 경로 배열
- `question` (선택): 각 이미지에 물어볼 질문
- `language` (선택): 응답 언어

**예시:**

```
User: 이 PDF 문서의 모든 페이지를 분석해줘
      (Claude가 PDF를 이미지로 변환 후 batch_analyze_images 사용)
```

## 🎯 활용 사례 (Use Cases)

### 📄 문서 OCR (광학 문자 인식)
```
User: 이 스캔된 문서에서 모든 텍스트를 추출해줘
      /path/to/scan.png
```

### 📊 데이터 추출 (Data Extraction)
```
User: 이 표를 JSON 형식으로 변환해줘
      /path/to/table-screenshot.png
```

### 🖼️ 스크린샷 분석
```
User: 이 스크린샷에 어떤 에러가 나와있어?
      /path/to/error-screenshot.png
```

### 📚 다중 페이지 문서 (Multi-page Documents)
```
User: 이 24페이지 PDF 프레젠테이션을 요약해줘
      /path/to/presentation.pdf

      (Claude가 각 페이지를 PNG로 변환 후 batch_analyze_images로 분석)
```

### 🌐 다국어 문서 (Multilingual Documents)
```
User: 이 이미지의 한국어 텍스트를 영어로 번역해줘
      /path/to/korean-doc.jpg
```

## 🔧 작동 원리 (How It Works)

```
┌─────────────┐
│ Claude Code │  이미지 분석 필요 감지
└──────┬──────┘
       │
       ↓ (MCP 도구 호출)
┌──────────────────┐
│ qwen-ocr Server  │  요청 수신
└────────┬─────────┘
         │
         ↓ (명령 실행)
┌─────────────────┐
│ Ollama CLI      │  Qwen3-VL 모델 실행
└────────┬────────┘
         │
         ↓ (분석 결과 반환)
┌─────────────────┐
│ Claude Code     │  결과를 활용해 사용자에게 답변
└─────────────────┘
```

## 🆚 클라우드 API와 비교 (Comparison)

| 특징 | Qwen3-VL MCP | GPT-4V API | Claude Opus API |
|---------|--------------|------------|-----------------|
| **이미지당 비용** | $0 | ~$0.01 | ~$0.01 |
| **프라이버시** | 100% 로컬 | 클라우드 | 클라우드 |
| **지원 언어** | 32개 | ~50개 | ~50개 |
| **속도** | GPU 의존적 | ~2-5초 | ~2-5초 |
| **오프라인** | ✅ 가능 | ❌ 불가 | ❌ 불가 |

## 🔍 모델 정보 (Model Information)

**Qwen3-VL** by Alibaba Cloud:
- **크기**: 6.1 GB (기본 버전)
- **컨텍스트**: 이미지 + 텍스트
- **언어**: OCR 지원 32개 언어
- **강점 (Strengths)**:
  - 희귀 문자 및 고대 문자
  - 전문 용어
  - 저조도 및 기울어진 텍스트
  - 긴 문서 구조 파싱

## 🐛 문제 해결 (Troubleshooting)

### Qwen3-VL을 찾을 수 없음
```bash
# 모델 다운로드
ollama pull qwen3-vl

# 설치 확인
ollama list
```

### MCP 서버가 로드되지 않음
```bash
# MCP 설정 확인
cat ~/.claude.json

# 서버 경로 확인
ls ~/path/to/qwen3-vl-mcp/server.py
```

### 타임아웃 에러 (Timeout errors)
기본 타임아웃은 60초입니다. 큰 이미지나 느린 시스템의 경우:
1. 더 작은 모델 사용 고려 (`qwen3-vl:2b`)
2. 또는 GPU 가속 시스템으로 업그레이드

## 🤝 기여하기 (Contributing)

기여를 환영합니다! Pull Request를 자유롭게 제출해주세요.

## 📄 라이선스 (License)

MIT License - 자세한 내용은 [LICENSE](LICENSE) 파일 참조

## 🙏 감사의 말 (Acknowledgments)

- [Qwen Team](https://github.com/QwenLM/Qwen3-VL) - 훌륭한 Qwen3-VL 모델
- [Ollama](https://ollama.com) - 로컬 LLM 배포를 쉽게 만들어줌
- [Anthropic](https://anthropic.com) - MCP 프로토콜과 Claude Code

## 🔗 관련 링크 (Links)

- [Qwen3-VL GitHub](https://github.com/QwenLM/Qwen3-VL)
- [Ollama](https://ollama.com)
- [MCP 문서 (Documentation)](https://modelcontextprotocol.io)
- [Claude Code](https://www.anthropic.com/claude/code)

---

Made with ❤️ by [Allen-han21](https://github.com/Allen-han21)
