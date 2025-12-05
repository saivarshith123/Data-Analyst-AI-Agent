📊 Data Analyst AI Agent
========================

A Streamlit-based application that utilizes Google's Gemini models to act as an intelligent data analyst. This tool allows users to upload CSV files and ask natural language questions about their data, receiving accurate insights and analysis in return.

**Built by:** Gotam Sai Varshith

🚀 Features
-----------

*   **Interactive Interface:** User-friendly web interface built with Streamlit.
    
*   **Data Upload:** Support for uploading CSV files for instant analysis.
    
*   **AI-Powered Analysis:** Uses gemini-1.5-flash via LangChain to interpret natural language queries and analyze data frames.
    
*   **Data Preview:** Automatically generates a preview of the uploaded dataset.
    
*   **Secure:** Supports API key management via .env files or direct input in the UI.
    

🛠️ Tech Stack
--------------

*   **Language:** Python
    
*   **Frontend:** Streamlit
    
*   **AI/LLM:** Google Gemini (gemini-1.5-flash), LangChain (Google GenAI & Experimental)
    
*   **Data Manipulation:** Pandas

⚙️ Installation & Setup
-----------------------

1. Clone the repository
    ```bash
    git clone https://github.com/saivarshith123/Data-Analyst-AI-Agent.git
    ```
    ```bash
    cd data-analyst-ai-agent
    ```
    
2.  Install dependencies: Ensure you have Python installed, then run:
    ```bash
    pip install -r requirements.txt
    ```
    Dependencies included: streamlit, pandas, python-dotenv, langchain-experimental, langchain-google-genai, PyPDF2, matplotlib, tabulate._
    
3.  **Configure API Key:**
    
    *   ```Code snippet
        GOOGLE\_API\_KEY="Your\_Actual\_API\_Key\_Here"
        ```
        
    *   **Option B:** Enter the API key directly in the sidebar when the app launches.
        

▶️ Usage
--------

1.  Run the app:
    ```Bash
    streamlit run app.py
    ```
    
2.  **Upload Data:**
    
    *   Click "Choose a file" and upload a CSV file (e.g., Testing/sales\_data.csv).
        
    *   The app will display a preview of the data.
        
3.  **Ask Questions:**
    
    *   Type a question in the text box, such as:
        
        *   _"What is the total sales amount?"_
            
        *   _"Show the average marks for Science."_
            
    *   The AI Agent will process the dataframe and return the answer.
        

📝 Example Data
---------------

The Testing/ folder contains sample CSVs you can use to test the application:

*   **sales\_data.csv:** Contains fields like Date, Product, Region, Sales\_Amount, and Quantity.
    
*   **student\_marks.csv:** Contains Student ID, Name, Subject, Marks, and Attendance.
