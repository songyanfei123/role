# Role-based Fashion Stylist Chatbot (Streamlit + OpenAI)

A role-based chatbot web app built with Streamlit. This version implements the **Fashion Stylist** role from your class prompt: the bot “thinks and speaks” like a professional stylist (color, silhouette, materials, occasion).

## 1) Project structure

```
role-based-fashion-chatbot/
  streamlit_app.py
  app/
    prompts.py
  .streamlit/
    config.toml
  requirements.txt
  .gitignore
```

## 2) Run locally

1. Create a virtual environment (recommended)
2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Set your API key (recommended via environment variable)

```bash
export OPENAI_API_KEY="YOUR_KEY"
# Windows PowerShell: setx OPENAI_API_KEY "YOUR_KEY"
```

4. Run

```bash
streamlit run streamlit_app.py
```

## 3) Deploy to Streamlit Community Cloud

1. Push this folder to a GitHub repository.
2. Go to Streamlit Community Cloud and create a new app.
3. Select:
   - Repository: your repo
   - Branch: main
   - Main file path: `streamlit_app.py`
4. Add secrets in Streamlit Cloud:
   - `OPENAI_API_KEY = "YOUR_KEY"`

(Alternatively, users can paste the key in the sidebar at runtime.)

## 4) Notes

- This app uses the **OpenAI Python SDK** and the **Responses API** (recommended for new projects).  
- Conversation state is kept in `st.session_state["messages"]`.

## 5) Customize the role

Edit `app/prompts.py` to change:
- role instructions (system prompt)
- examples shown in the UI
- additional roles (optional)
