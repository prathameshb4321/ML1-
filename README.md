# 🌾 Fertilizer Recommendation System

This is a Python-based web application, built with the **Flask** framework, that serves as a **Fertiler Recommendation System**. It uses a **Decision Tree** machine learning algorithm to predict the required fertilizer based on user-provided soil and crop data.

---

## 🚀 Features

* **Web Interface:** A simple web UI built with Flask to accept user input.
* **Machine Learning Core:** Uses a trained **Decision Tree Classifier** to make predictions.
* **Real-time Prediction:** Instantly provides a fertilizer recommendation based on the data.
* **Easy to Use:** Designed for a user to input soil and crop data easily.

---

## 🛠️ Technology Stack

* **Backend:** Flask
* **Machine Learning:** Scikit-learn (for the Decision Tree), Pandas, Numpy
* **Programming Language:** Python
* **Frontend:** (Likely) HTML/CSS for the forms

---

## 💡 How It Works

1.  **User Input:** The user navigates to the web page and enters soil and crop parameters (e.g., N, P, K values, pH, crop type) into an HTML form.
2.  **Flask Backend:** The form data is sent to the Flask server.
3.  **Model Prediction:** The Flask app feeds this data into the pre-trained Decision Tree model.
4.  **Recommendation:** The model returns a prediction (the recommended fertilizer), which is sent back to the user and displayed on the web page.



[Image of a decision tree diagram]


---

## ⚙️ How to Run Locally

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git](https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git)
    cd YOUR-REPOSITORY
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    *(You will need to create a `requirements.txt` file using `pip freeze > requirements.txt`)*

4.  **Run the Flask app:**
    ```bash
    flask run
    ```
    *(Or `python app.py` depending on your setup)*

5.  **Open in browser:** Navigate to `http://127.0.0.1:5000`

