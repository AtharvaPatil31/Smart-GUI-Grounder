# 🚀 Smart GUI Grounder

**Smart GUI Grounder** is an AI-powered visual grounding system that detects and locates specific UI elements on your screen using natural language instructions (e.g., *"Which icon is the Notion icon?"*, *"click zoom"*).

It captures live desktop screenshots, intelligently crops focused regions (such as the Windows taskbar), queries state-of-the-art Vision-Language Models (VLMs) via OpenRouter, and maps predicted normalized coordinates back to precise screen pixel locations.

---

## ✨ Features

- 📸 **Automated Screenshot Capture**: Takes live full-resolution desktop screenshots.
- 🖼️ **Focus Cropping**: Crops specific UI regions (e.g., taskbar autofocus) for higher precision visual grounding.
- 🤖 **Vision-Language Model Integration**: Powered by `qwen/qwen3-vl-32b-instruct` (via OpenRouter API).
- 📐 **Smart Coordinate Parsing**: Intelligently handles normalized `[0..1000]`, `[0..1]`, and raw pixel coordinate spaces using robust regex parsing.
- 🎯 **Visual Overlay & Prediction**: Plots red crosshairs and target markers directly onto the full-resolution screenshot.

---

## 🛠️ Project Structure

```text
SmartGUIGrounder/
├── app.py                  # Main execution entry point
├── config.py               # API keys and model configuration
├── .gitignore              # Ignored files (API keys, output logs, weights)
├── requirements.txt        # Python dependencies
├── screen/
│   └── screenshot.py       # Desktop screenshot utility
├── models/
│   └── gui_grounder.py     # OpenRouter VLM vision grounding interface
├── grounding/
│   ├── parser.py           # Robust normalized/pixel coordinate parser
│   ├── autofocus.py        # Taskbar / cropped region grounding pipeline
│   └── bbox_parser.py     # Bounding box JSON parser
├── utils/
│   ├── taskbar_crop.py     # Taskbar area extraction
│   └── draw.py             # Prediction overlay drawing utility
└── prompts/
    └── grounding.txt       # System prompts for visual grounding
```

---

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.10+ installed
- Google Gemini API Key (or OpenRouter API Key)

### 2. Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/AtharvaPatil31/Smart-GUI-Grounder.git
cd Smart-GUI-Grounder

pip install -r requirements.txt
```

### 3. Environment Setup

Create a `.ENV` or `.env` file in the root directory with your API Key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
# OPENROUTER_API_KEY=your_openrouter_api_key_here
```

---

## 🎯 Usage

Run the main application:

```bash
python app.py
```

### Workflow:
1. Takes a screenshot of your screen (saved to `outputs/latest.png`).
2. Prompts you for an instruction (e.g., `click Notion icon` or `Which icon is the Zoom icon?`).
3. Crops the taskbar region for focused detection.
4. Queries the Vision Model and parses predicted target coordinates.
5. Generates `outputs/prediction.png` with a red marker overlaid on the exact UI element!

---

## 📌 Research Roadmap & Releases

| Tag | Milestone | Description | Status |
|---|---|---|---|
| `v0.1.0` | **Prototype Working** | Initial working prototype for full-desktop VLM grounding. | ✅ Released |
| `v0.2.0` | **AutoFocus** | Taskbar region cropping & normalized coordinate scaling parser. | ✅ Released |
| `v0.3.0` | **GroundingDINO** | Open-vocabulary object detection pipeline integration. | 🔄 Upcoming |
| `v0.4.0` | **OS-Atlas** | GUI-focused fine-tuned foundation model support. | 🔄 Upcoming |

---

## 📄 License

MIT License

