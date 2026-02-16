# Cricket Assistant AI Setup Guide

Follow these steps to set up and run the Cricket Assistant AI on your new laptop.

## 1. Prerequisites

- **Python 3.x**: Ensure you have Python installed. You can download it from [python.org](https://www.python.org/).
- **Git**: (Optional) For cloning the repository.

## 2. Installation Steps

### Step 1: Clone or Download the Project
Copy the project folder to your new laptop.

### Step 2: Install Dependencies
Open a terminal in the project directory and run:
```bash
py -m pip install -r requirements.txt
```

### Step 3: (Optional) Refresh Cricket Data
If you have the source PDF (`IPL_2024_2025_CSK_Complete_Dataset.pdf`), place it in your **Downloads** folder and run:
```bash
py -m data.load_ipl_data
```
*Note: The project already comes with `data/ipl_csk_data.json` pre-loaded.*

## 3. Running the Application

### Start the Backend Server
In your terminal, run:
```bash
py app.py
```
Wait until you see `Server: http://localhost:5000`.

### Open the UI
1. Open `index.html` (located in the root folder) in your web browser.
2. Start chatting with the Cricket Assistant!

## Troubleshooting
- **Server Not Reached**: Ensure `py app.py` is running in the background.
- **Port Conflict**: If port 5000 is busy, you can change it in the last line of `app.py`.
