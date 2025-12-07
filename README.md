# 🛍️ E-commerce Review Analysis System

An AI agent-based e-commerce review analysis and management system. This system utilizes the Strands framework and Claude Sonnet to provide features such as review moderation, keyword extraction, sentiment analysis, and automatic responses, and allows you to experience agent deployment and operation through AgentCore.

## 📋 Project Overview

This project is a system that automatically analyzes and manages customer reviews on e-commerce platforms using AI. Each Lab handles independent functionality, implementing progressively more complex AI agent features step by step.

### 🎯 Main Goals
- **Review Quality Management**: Automatic moderation of inappropriate reviews
- **Customer Insight Extraction**: Deriving product improvement points through keyword and sentiment analysis
- **Customer Service Automation**: AI-based automatic response system
- **Integrated Management**: Orchestration of all analysis features
- **Cloud Deployment**: Production deployment through Amazon Bedrock AgentCore

## 🏗️ Project Structure

```
📦 ecomm-review-agent/
├── 📁 lab01_review_sentiment_analyzer/ # Sentiment Analysis System
├── 📁 lab02_review_keyword_extractor/  # Keyword Extraction System
├── 📁 lab03_review_moderator/          # Review Moderation System
├── 📁 lab04_review_auto_response/      # Auto Response System
├── 📁 lab05_orchestrator/              # Integrated Orchestrator
├── 📁 images/                          # Test Images
├── 📄 requirements.txt                 # Project Dependencies
├── 📄 setup_venv.sh                    # Virtual Environment Setup Script
└── 📄 README.md                        # This File
```

## 🚀 Detailed Description by Lab

### Lab 01: Sentiment Analyzer ✅
**Completion: 100%**

A system that analyzes review sentiment to determine positive/negative/neutral.

**Key Features:**
- Hybrid sentiment analysis (LLM + dictionary-based)
- Korean slang/neologism recognition
- Confidence score provision
- Analysis path tracking (llm/llm→dict/dict_fallback)

**How to Run:**
```bash
cd lab01_review_sentiment_analyzer
streamlit run streamlit_app.py
```

**Features:**
- Support for Korean internet terms such as "존좋", "개좋다", "노답", "헬게이트"
- Automatic dictionary-based re-analysis when LLM is uncertain
- Detailed analysis rationale provided

**Recent Improvements:**
- Agent logic improvements and optimization
- UI updates for better usability

---

### Lab 02: Keyword Extractor ✅
**Completion: 100%**

A system that automatically extracts product feature-related keywords from reviews.

**Key Features:**
- Product feature keyword extraction (sound quality, battery, comfort, etc.)
- Search reviews by keyword
- Database storage and management
- Agent debugging information provided

**How to Run:**
```bash
cd lab02_review_keyword_extractor
streamlit run streamlit_app.py
```

**Features:**
- Extracts up to 3 core keywords only
- Excludes emotional expressions (objective features only)
- Korean-specific keyword dictionary

**Recent Improvements:**
- Changed from JSON format to TXT format (registered_keywords.json → registered_keywords.txt)
- Simplified keyword management and improved readability

---

### Lab 03: Review Moderator ✅
**Completion: 100%**

A system that automatically moderates inappropriate reviews.

**Key Features:**
- Profanity/explicit content detection
- Image-text matching verification
- Rating-content consistency analysis
- Comprehensive PASS/FAIL judgment

**How to Run:**
```bash
cd lab03_review_moderator
streamlit run streamlit_app.py
```

**Technologies Used:**
- Strands Agent Framework
- Claude 3.7 Sonnet
- PIL-based image analysis
- SQLite database

**Recent Improvements:**
- Switched to PIL (Python Imaging Library) based approach
- Improved to support single image
- Optimized image processing performance

---

### Lab 04: Auto Response ✅
**Completion: 80%**

A system that generates AI-based automatic responses to customer reviews.

**Key Features:**
- Customized responses based on review sentiment
- Brand tone and manner reflection
- Response generation to improve customer satisfaction
- Response quality evaluation system

**How to Run:**
```bash
cd lab04_review_auto_response
streamlit run streamlit_app.py
```

**Tech Stack:**
- Strands Agent + Claude 3.7
- Response template system
- Brand guideline compliance

**Recent Improvements:**
- UI simplification and removal of unnecessary features
- Auto response logic improvements

---

### Lab 05: Orchestrator ✅
**Completion: 90%**

A system that integrates all analysis features to provide an automated workflow.

**Key Features:**
- Automatically executes all analyses when a review is entered
- Sequential execution: sentiment analysis → keyword extraction → moderation → auto response
- Integrated result visualization through dashboard
- Sub-agent based architecture

**How to Run:**
```bash
cd lab05_orchestrator
streamlit run streamlit_app.py
```

**Tech Stack:**
- Multi-Agent orchestration
- Sub-agent pattern (sentiment_analyzer, keyword_extractor, review_moderator, auto_responser)
- Data pipeline management
- Real-time monitoring

**Recent Improvements:**
- Orchestrator structure improvements
- Sub-agents integration and optimization
- Comprehensive review analysis workflow completion

## 🛠️ Installation and Setup

### 1. Automatic Setup (Recommended)

```bash
# Automatically create virtual environment and install dependencies
./setup_venv.sh
```

### 2. Manual Setup

```bash
# Python 3.8+ required
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Running

Each Lab can be run independently:

```bash
# Run Lab 01 (Sentiment Analysis)
cd lab01_review_sentiment_analyzer && streamlit run streamlit_app.py

# Run Lab 02 (Keyword Extraction)
cd lab02_review_keyword_extractor && streamlit run streamlit_app.py

# Run Lab 03 (Review Moderation)
cd lab03_review_moderator && streamlit run streamlit_app.py

# Run Lab 04 (Auto Response)
cd lab04_review_auto_response && streamlit run streamlit_app.py

# Run Lab 05 (Orchestrator)
cd lab05_orchestrator && streamlit run streamlit_app.py
```

## 📊 Test Data

Each system includes the following sample data:

- **Positive Review**: "이 제품 정말 좋아요! 음질도 훌륭하고 배터리도 오래 갑니다." (This product is really good! The sound quality is excellent and the battery lasts long.)
- **Negative Review**: "완전 쓰레기네요. 돈 아까워요." (It's complete garbage. Waste of money.)
- **Reviews with Images**: Provided with flower photos and earphone photos
- **Korean Slang**: "존좋", "개좋다", "노답", "헬게이트" etc.

## 🎯 Current Development Status

| Lab | Feature | Status | Completion |
|-----|---------|--------|------------|
| Lab 01 | Sentiment Analysis | ✅ Complete | 100% |
| Lab 02 | Keyword Extraction | ✅ Complete | 100% |
| Lab 03 | Review Moderation | ✅ Complete | 100% |
| Lab 04 | Auto Response | ✅ Nearly Complete | 80% |
| Lab 05 | Orchestrator | ✅ Nearly Complete | 90% |

## 📝 TODO & Roadmap

### 🔥 High Priority
- [ ] **Complete Lab 4 (Auto Response)**
  - [x] Basic auto response logic implementation
  - [x] UI simplification
  - [ ] Add response quality evaluation metrics (20%)

- [ ] **Complete Lab 5 (Orchestrator)**
  - [x] Multi-Agent workflow design
  - [x] Sub-agents integration (sentiment_analyzer, keyword_extractor, review_moderator, auto_responser)
  - [x] Integrated dashboard UI development
  - [ ] Batch processing system implementation (10%)

### 🚀 Production Deployment
- [ ] **AWS Bedrock AgentCore Deployment**
  - [ ] Bedrock AgentCore integration design
  - [ ] Cloud architecture configuration
  - [ ] API Gateway & Lambda setup
  - [ ] DynamoDB schema design

### ⚡ Performance Improvements
- [ ] **Asynchronous Multi-Review Processing System**
  - [ ] SQS-based queue system implementation
  - [ ] Parallel processing optimization
  - [ ] Real-time monitoring dashboard
  - [ ] Throughput scaling automation

### 🔧 Technical Improvements
- [x] Add project configuration files (requirements.txt, setup_venv.sh)
- [ ] Error handling and resilience enhancement
- [ ] Performance monitoring and logging system
- [ ] Unit tests and integration tests addition
- [ ] Database migration system
- [ ] Security enhancement (API key management, data encryption)

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/new-feature`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push to branch (`git push origin feature/new-feature`)
5. Create Pull Request

## 📚 References

- [Strands Framework Documentation](https://strands.ai)
- [Claude 3.7 Sonnet API](https://docs.anthropic.com)
- [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock)
- [Streamlit Documentation](https://docs.streamlit.io)

## 📄 License

MIT License - See [LICENSE](LICENSE) file for details.

---

**Developer**: YejinKM
**Version**: 2.0.0
**Last Updated**: October 2025

## 📌 Recent Changes (v2.0.0)

- Overall improvements and optimization of Lab 01-05
- Lab structure reorganization (changed order to: sentiment analysis → keyword extraction → moderation)
- Project setup automation (added requirements.txt, setup_venv.sh)
- Lab 04 auto response system implementation (80% complete)
- Lab 05 orchestrator Sub-agent architecture implementation (90% complete)
- Keyword management system improvements (JSON → TXT)
- Switched to PIL-based image processing

> 💡 **Tip**: Each Lab can be run independently, and it is recommended to experience them sequentially to understand the entire system.