# Resume Bot 🤖

A smart chatbot that automatically generates professional responses to job screening questions using your resume/profile and local AI models via Ollama.

## ✨ Features

- **AI-Powered Responses**: Uses local Ollama models to generate contextually relevant answers
- **Profile-Based**: Tailors responses based on your personal profile/resume data
- **Professional Tone**: Generates concise, professional responses suitable for job applications
- **Local Processing**: All AI processing happens locally on your machine for privacy
- **Windows Optimized**: Specifically designed for Windows environments with automatic Ollama detection

## 🚀 Quick Start

### Prerequisites

1. **Python 3.7+** installed on your system
2. **Ollama** installed and running locally
3. **A profile/resume file** in JSON format

### Installation

1. **Clone or download** this project to your local machine

2. **Install Ollama** (if not already installed):

   - Download from [https://ollama.ai/](https://ollama.ai/)
   - Install and start the Ollama service

3. **Install a model** (required for first use):
   ```bash
   ollama pull phi3
   ```
   Alternative models you can use:
   ```bash
   ollama pull llama3.2
   ollama pull mistral
   ollama pull codellama
   ```

### Usage

1. **Ensure Ollama is running** (the service should be active)

2. **Run the chatbot**:

   ```bash
   python chatBot.py
   ```

3. **The bot will automatically**:
   - Detect your Ollama installation
   - Check available models
   - Load your profile data
   - Generate a sample response

## 📁 Project Structure

```
Resume Bot/
├── chatBot.py          # Main chatbot script
├── Profile.json        # Your resume/profile data
└── README.md           # This documentation
```

## ⚙️ Configuration

### Profile.json

Your `Profile.json` file should contain your professional information:

```json
{
  "name": "Your Name",
  "email": "your.email@example.com",
  "experience": [
    {
      "title": "Job Title",
      "company": "Company Name",
      "responsibilities": ["Responsibility 1", "Responsibility 2"]
    }
  ],
  "skills": {
    "languages": ["Python", "Java", "JavaScript"],
    "frameworks": ["React", "Spring Boot", "Django"]
  },
  "job_preferences": {
    "notice_period": "30 days",
    "current_ctc": "10 LPA",
    "expected_ctc": "15 LPA"
  }
}
```

### Customizing Questions

To ask different questions, modify the `question` variable in the `main()` function:

```python
question = "What is your experience with cloud platforms?"
```

## 🔧 Troubleshooting

### Common Issues

1. **"Ollama not found"**

   - Ensure Ollama is installed and running
   - Check if the service is active in Task Manager

2. **"Model not available"**

   - Install a model: `ollama pull phi3`
   - Check available models: `ollama list`

3. **Encoding errors**

   - The script automatically handles encoding issues
   - If problems persist, ensure your Profile.json uses UTF-8 encoding

4. **Timeout errors**
   - First run takes longer as the model loads
   - Subsequent runs are faster
   - Increase timeout in code if needed

### Windows-Specific Notes

- Ollama is typically installed at: `C:\Users\[Username]\AppData\Local\Programs\Ollama\`
- The script automatically detects the correct path
- Ensure Windows Defender doesn't block Ollama

## 🎯 How It Works

1. **Profile Loading**: Reads your professional profile from `Profile.json`
2. **Ollama Detection**: Automatically finds your Ollama installation
3. **Model Validation**: Checks if the required AI model is available
4. **Prompt Generation**: Creates a context-aware prompt using your profile
5. **AI Response**: Generates a professional answer using the local model
6. **Output**: Returns a concise, relevant response

## 🚀 Advanced Usage

### Interactive Mode

You can modify the script to accept user input:

```python
def interactive_mode():
    profile = load_profile()
    model_name = "phi3"

    while True:
        question = input("\nEnter your question (or 'quit' to exit): ")
        if question.lower() == 'quit':
            break

        answer = generate_answer(question, profile, model_name)
        print(f"Answer: {answer}")
```

### Batch Processing

Process multiple questions at once:

```python
questions = [
    "What is your notice period?",
    "Describe your experience with databases",
    "What are your salary expectations?"
]

for question in questions:
    answer = generate_answer(question, profile, model_name)
    print(f"Q: {question}")
    print(f"A: {answer}\n")
```

## 🤝 Contributing

Feel free to:

- Report bugs
- Suggest new features
- Improve the prompt engineering
- Add support for different AI models
- Enhance the profile structure

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- [Ollama](https://ollama.ai/) for providing local AI model capabilities
- The open-source community for AI model development

## 📞 Support

If you encounter issues:

1. Check the troubleshooting section above
2. Ensure Ollama is running and models are installed
3. Verify your Profile.json format is correct
4. Check Python version compatibility

---

**Happy job hunting! 🎯✨**
