
-----

# Full-Stack Conversational AI Chatbot

This repository contains the complete source code for a full-stack conversational chatbot application. The project features a human-like AI persona named "Alex" with persistent memory and contextual awareness. It was built to fulfill the requirements of the STAN Internship Challenge.

## ✨ Features

  * **Full-Stack Application:** Includes a self-contained vanilla JS front-end and a Python FastAPI back-end.
  * **Persistent Memory:** Remembers user details and conversation history across sessions using a JSON-based store.
  * **Consistent Personality:** Maintains a predefined persona using a detailed system prompt, ensuring it never breaks character.
  * **Responsive UI:** A clean, modern chat interface with a loading indicator for a smooth user experience.
  * **High-Speed Responses:** Powered by the Groq API for near-instantaneous replies.

-----

## 🛠️ Tech Stack

  * **Front-End:** HTML, CSS, Vanilla JavaScript
  * **Back-End:** Python, FastAPI
  * **LLM Provider:** Groq API (Llama 3.1)
  * **Database:** Simple file-based JSON for memory persistence.

-----

## 🚀 Setup and Installation

Follow these steps to get the project running locally.

### 1\. Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2\. Set Up the Back-End

  * **Create and Activate a Virtual Environment**

      * Create the environment:
        ```bash
        python -m venv venv
        ```
      * Activate the environment:
          * **On Windows:** `.\venv\Scripts\activate`
          * **On Mac/Linux:** `source venv/bin/activate`

  * **Install Dependencies**

    ```bash
    pip install "fastapi[all]" groq python-dotenv
    ```

  * **Set Up Environment Variables**

      * Create a new file named `.env` in the root of the project folder.
      * Add your Groq API key to this file:
        ```
        GROQ_API_KEY="YOUR_API_KEY_HERE"
        ```

### 3\. Set Up the Front-End

No special setup is required. The front-end is a single, self-contained `index.html` file.

-----

## ▶️ How to Run

You need to run both the back-end server and the front-end client.

### 1\. Start the Back-End Server

  * Make sure you are in the project's root directory with your virtual environment activated.
  * Run the following command in your terminal:
    ```bash
    uvicorn main:app --reload
    ```
  * The API will now be running at **`http://127.0.0.1:8000`**.

### 2\. Launch the Front-End

  * Simply open the **`index.html`** file in your web browser.
  * For the best experience (and to avoid potential issues), it's recommended to serve the file using a simple local server. If you are using VS Code, you can use the **"Live Server"** extension.

-----

## 💬 How to Use

Once the back-end server is running and the `index.html` page is open in your browser, you can begin a conversation. Type a message into the input box and press **Enter** or click the **Send** button to chat with Alex.