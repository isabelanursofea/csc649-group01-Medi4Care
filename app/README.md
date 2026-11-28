## How to Open the Clinic Website & Medi4Care Chatbot

### 1. Start the Medi4Care Chatbot
From the root project directory (`csc649-group01-healthbuddy-main`), launch the Gradio application:

```bash
python app/app.py
```

Wait until the terminal confirms the server is running at **`http://127.0.0.1:7860`**.

### 2. Start & Open the Clinic Home Page (`app/website/`)
In a **second terminal** from the root project directory, start a local HTTP server for the `app/website` folder:

```bash
python -m http.server 8000 --directory app/website
```

*(Alternatively, if your terminal is already inside `app/website`, run `python -m http.server 8000`.)*

Open your web browser and go to:

```text
http://localhost:8000
```

### 3. Launch the Medi4Care Chat Assistant
Click the **"Need Help? Medi4Care is here to assist"** chat button in the **bottom-right corner** of the clinic home page to open the **Medi4Care** assistant (`http://127.0.0.1:7860`).