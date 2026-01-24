# 🚀 Production Deployment Guide (VPS)

This guide walks you through deploying the Feedback Monitor System on a Linux VPS (Ubuntu 20.04/22.04 recommended).

---

## 1. Connect to your VPS

Open your terminal and SSH into your server:

```bash
ssh root@your_vps_ip_address
```

---

## 2. Install Docker & Git

Update the system and install necessary tools:

```bash
# Update system packages
sudo apt update && sudo apt upgrade -y

# Install Git and Curl
sudo apt install -y git curl

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Install Docker Compose (if not included in Docker script)
sudo apt install -y docker-compose-plugin
# OR for older systems: sudo apt install docker-compose
```

Verify installation:
```bash
docker --version
docker compose version
```

---

## 3. Clone the Repository

Clone your project from GitHub to the server:

```bash
# Navigate to a directory (e.g., /var/www or /opt)
cd /opt

# Clone the repo
git clone https://github.com/YOUR_USERNAME/feedback_monitor.git

# Enter the project folder
cd feedback_monitor
```

*Note: You may need to provide your Git credentials or use an SSH key if the repo is private.*

---

## 4. Deploy the Application

Start the application using Docker Compose. This builds the image and starts the container in the background.

```bash
docker compose up -d --build
```

**Check if it's running:**
```bash
docker compose ps
```
You should see `feedback_monitor_web` with status `Up`.

---

## 5. Configure Firewall (Important)

Allow traffic on Port 8000 (or whichever port you use).

```bash
# Allow SSH (Port 22) - DON'T LOCK YOURSELF OUT!
sudo ufw allow 22

# Allow Web Traffic (Port 8000)
sudo ufw allow 8000

# Enable Firewall
sudo ufw enable
```

---

## 6. Access the Application

Open your browser and navigate to:
`http://your_vps_ip_address:8000`

You should be redirected to the Login page.

---

## 7. Managing the App

### Create an Admin User (Superuser)
Since this is a fresh deploy (unless you committed db.sqlite3 with a user), you need an admin account.

```bash
# Enter the running container
docker exec -it feedback_monitor_web python manage.py createsuperuser
```
Follow the prompts to create the user.

### View Logs
```bash
docker compose logs -f
```

### Stop the App
```bash
docker compose down
```

### Update Code
To deploy changes pushed to GitHub:
```bash
git pull origin master
docker compose up -d --build
```

---

## 8. (Optional) Domain & SSL with Nginx

For a professional setup (e.g., `feedback.gov.kh` instead of IP:8000), you should use Nginx as a reverse proxy.

1. **Install Nginx**: `sudo apt install nginx -y`
2. **Create Config**: `sudo nano /etc/nginx/sites-available/feedback`
   ```nginx
   server {
       listen 80;
       server_name your_domain.com;

       location / {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
   }
   ```
3. **Enable**: `sudo ln -s /etc/nginx/sites-available/feedback /etc/nginx/sites-enabled/` and `sudo service nginx restart`.
