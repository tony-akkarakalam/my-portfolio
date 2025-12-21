# Detailed Deployment Guide for Your Portfolio

This guide will walk you through hosting your Flask portfolio website for free using **Render**.

## Prerequisites

1.  **GitHub Account:** If you don't have one, sign up at [github.com](https://github.com/).
2.  **Render Account:** Sign up at [dashboard.render.com](https://dashboard.render.com/) using your GitHub account.
3.  **Git Installed:** Make sure you have Git installed on your computer. You can check by typing `git --version` in your terminal.

---

## Step 1: Prepare Your Project for GitHub

1.  **Open your terminal** (Command Prompt or PowerShell) and navigate to your project folder:
    ```bash
    cd C:\Users\tony7\.gemini\antigravity\scratch\flask_portfolio
    ```

2.  **Initialize Git:**
    ```bash
    git init
    ```

3.  **Add your files:**
    ```bash
    git add .
    ```

4.  **Commit your changes:**
    ```bash
    git commit -m "Ready for deployment"
    ```

5.  **Rename the branch to main:**
    ```bash
    git branch -M main
    ```

---

## Step 2: Push to GitHub

1.  Go to [github.com/new](https://github.com/new) to create a new repository.
2.  **Repository Name:** `my-portfolio` (or any name you like).
3.  **Public/Private:** Choose **Public** (easier) or Private.
4.  **Do NOT** initialize with README, .gitignore, or License (leave those unchecked).
5.  Click **Create repository**.
6.  Copy the URL provided in the section **"…or push an existing repository from the command line"**. It looks like:
    `https://github.com/YOUR_USERNAME/my-portfolio.git`
7.  Back in your terminal, run these commands (replace the URL with yours):
    ```bash
    git remote add origin https://github.com/YOUR_USERNAME/my-portfolio.git
    git push -u origin main
    ```

---

## Step 3: Deploy on Render

1.  Go to your [Render Dashboard](https://dashboard.render.com/).
2.  Click the **"New +"** button in the top right and select **"Web Service"**.
3.  Select **"Build and deploy from a Git repository"**.
4.  Find your `my-portfolio` repository in the list and click **"Connect"**.
5.  **Configure the service:**
    *   **Name:** `antony-joe-portfolio` (this will be part of your URL).
    *   **Region:** Choose the one closest to you (e.g., Singapore or Frankfurt).
    *   **Branch:** `main`
    *   **Runtime:** `Python 3`
    *   **Build Command:** `pip install -r requirements.txt`
    *   **Start Command:** `gunicorn app:app`
    *   **Instance Type:** Select **"Free"**.
6.  Click **"Create Web Service"**.

---

## Step 4: Wait and Visit!

Render will now build your website. You will see logs scrolling in the "Events" or "Logs" tab.
*   It might take a few minutes.
*   Once it says **"Live"** or **"Your service is live"**, click the URL at the top left (e.g., `https://antony-joe-portfolio.onrender.com`).

**Congratulations! Your portfolio is now online!**

---

## How to Update Your Website

Making changes is easy! Render will automatically update your live site whenever you push changes to GitHub.

1.  **Make changes** to your code locally (e.g., update text, add images, change colors).
2.  **Open your terminal** in the project folder.
3.  **Run these commands:**
    ```bash
    git add .
    git commit -m "Updated my portfolio"
    git push
    ```
4.  **Done!** Render will detect the new commit and automatically update your website in a few minutes.
