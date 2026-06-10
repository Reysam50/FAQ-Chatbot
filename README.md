# FAQ Chatbot using NLP

## 📌 Project Overview

The FAQ Chatbot is an intelligent desktop application developed using Python and Natural Language Processing (NLP). The chatbot answers user questions by matching them with the most relevant Frequently Asked Questions (FAQs) stored in a knowledge base.

Instead of relying on exact keyword matching, the system uses text preprocessing, TF-IDF vectorization, and cosine similarity to understand user queries and retrieve the most appropriate response.
![alt text](<Screenshot 2026-06-10 210651.png>) 
![alt text](<Screenshot 2026-06-10 210556.png>)
---

## 🚀 Features

* Interactive chatbot interface built with CustomTkinter
* FAQ dataset stored in JSON format
* Text preprocessing using NLTK
* Tokenization and stop-word removal
* TF-IDF vectorization for text representation
* Cosine similarity for question matching
* Confidence threshold for handling unrelated questions
* Scrollable chat interface with modern chat bubbles
* Responsive desktop GUI

---

## 🛠 Technologies Used

### Programming Language

* Python 3

### Libraries

* CustomTkinter
* NLTK
* Scikit-learn
* JSON
* Regular Expressions (re)

### NLP Techniques

* Text Cleaning
* Tokenization
* Stop Word Removal
* TF-IDF Vectorization
* Cosine Similarity

---

## 📂 Project Structure

```text
FAQ_Chatbot/
│
├── assets/
│   └── chatbot.ico
│
├── chatbot/
│   ├── chatbot.py
│   ├── preprocessing.py
│   └── similarity.py
│
├── data/
│   └── faq.json
│
├── ui/
│   └── chat_ui.py
│
├── main.py
├── test_chatbot.py
├── test_match.py
├── test_preprocessing.py
├── test_vectors.py
├── setup_nltk.py
├── requirements.txt
└── README.md
```

---

## ⚙️ How It Works

### Step 1: User Enters a Question

Example:

```text
How do I reset my password?
```

### Step 2: Text Preprocessing

The text is:

* Converted to lowercase
* Cleaned of punctuation
* Tokenized into words
* Stop words are removed

Example:

```text
reset password
```

### Step 3: TF-IDF Vectorization

The processed question is converted into a numerical vector representation using TF-IDF.

### Step 4: Similarity Calculation

The chatbot compares the user's question against all stored FAQ questions using cosine similarity.

### Step 5: Best Match Retrieval

The FAQ with the highest similarity score is selected.

### Step 6: Response Generation

The corresponding answer is displayed in the chat interface.

---

## 🖥 Installation

### Clone the Repository

```bash
git clone <your-repository-url>
cd FAQ_Chatbot
```

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate the Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux/Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Download NLTK Resources

```bash
python setup_nltk.py
```

---

## ▶️ Running the Application

Start the chatbot by running:

```bash
python main.py
```

---

## 🧠 Example Interaction

```text
You: How do I register for courses?

UniBot:
You can register for courses through the student portal during the registration period.
```

```text
You: How do I reset my password?

UniBot:
Click on the Forgot Password option on the student portal login page.
```

```text
You: Who won the FIFA World Cup?

UniBot:
Sorry, I couldn't find a relevant answer.
```

---

## 📈 Future Improvements

* Larger FAQ knowledge base
* Database integration (SQLite)
* FAQ management dashboard
* Voice input support
* Speech synthesis responses
* Web-based version using Flask or Django
* AI-powered semantic search using embeddings
* Integration with university information systems

---

## 🎯 Learning Outcomes

Through this project, the following concepts were applied:

* Natural Language Processing (NLP)
* Text preprocessing techniques
* Information retrieval
* Similarity-based question answering
* GUI development with CustomTkinter
* Software architecture and modular design
* Python package organization

---


## 👨‍💻 Author

**Lyson Reysam Mbughi**

Computer Network Engineering Student
University of Malawi (UNIMA)

GitHub: https://github.com/Reysam50

Portfolio: https://lyson-reysam-mbughi-portifolio-webs.vercel.app

LinkedIn: www.linkedin.com/in/lyson-mbughi-455743353


---

## 📜 License

This project was created for educational and internship purposes.
