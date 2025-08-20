# Aspiro 🚀

Aspiro is a Python-based **Automated Job Scraper Bot** that fetches job
listings from [RemoteOK](https://remoteok.com/remote-python-jobs),
filters them based on keywords, and sends job alerts directly to your
email inbox.

## ✨ Features

-   Scrapes job listings from RemoteOK using **Requests** and
    **BeautifulSoup**.
-   Filters job listings by keywords (e.g., `Python`, `Intern`,
    `Remote`).
-   Sends job alerts via email using **SMTP** (Gmail).
-   Credentials are securely managed using a **.env** file.

## 🛠️ Tech Stack

-   Python 3.x
-   [Requests](https://pypi.org/project/requests/)
-   [BeautifulSoup4](https://pypi.org/project/beautifulsoup4/)
-   [smtplib](https://docs.python.org/3/library/smtplib.html)
-   [python-dotenv](https://pypi.org/project/python-dotenv/)

## 📂 Project Structure

    Aspiro/
    │── main.py          # Main scraper + email sender script
    │── .env             # Stores sensitive information (not pushed to GitHub)
    │── requirements.txt # Python dependencies
    │── README.md        # Project documentation

## ⚙️ Setup Instructions

### 1. Clone the repository

``` bash
git clone https://github.com/Hiteshchr7/Aspiro.git
cd Aspiro
```

### 2. Create and activate virtual environment (optional but recommended)

``` bash
python -m venv venv
source venv/bin/activate   # For Linux/Mac
venv\Scripts\activate    # For Windows
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and add:

    email=your_gmail@gmail.com
    password=your_gmail_app_password
    to_email=recipient_email@gmail.com

⚠️ Use a **Gmail App Password** instead of your actual Gmail password
for security.

### 5. Run the bot

``` bash
python main.py
```

If matching jobs are found, you'll receive them in your email inbox 🎉

------------------------------------------------------------------------

## 📧 Example Email Output

    Subject: Job Alerts - Python/Intern/Remote

    Python Developer @ Example Company
    https://remoteok.com/example-job

    Remote Internship @ ABC Corp
    https://remoteok.com/example-internship

------------------------------------------------------------------------

## 📝 Notes

-   Only jobs matching **Python**, **Intern**, or **Remote** in their
    title will be sent.
-   The script is designed for **RemoteOK** but can be extended to other
    job boards.

------------------------------------------------------------------------

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first
to discuss.

------------------------------------------------------------------------

## 📜 License

This project is licensed under the MIT License.
