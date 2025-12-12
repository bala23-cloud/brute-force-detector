🔐 Brute-Force Login Attempt Detector (Linux Log Monitoring Tool)

A Python-based security monitoring tool that analyzes Linux authentication logs to detect brute-force attacks, repeated failed logins, and suspicious login behavior.

This project is perfect for cybersecurity learners, SOC analysts, ethical hackers, and anyone who wants hands-on experience in log monitoring and intrusion detection.

🚀 Features

✔ Monitors /var/log/auth.log for all login activity
✔ Counts failed SSH login attempts per IP
✔ Flags brute-force attempts (default: more than 5 failed logins)
✔ Detects repeated failed root logins
✔ Shows summary report of suspicious IPs
✔ Lightweight & easy to use—no external libraries
✔ Works on Kali Linux, Ubuntu, Debian, Parrot OS

📂 Project Structure
📁 BruteForce-Detector
│
├── brute_force_detector.py     # Main Python script
├── sample_auth.log             # Sample log (optional for testing)
└── README.md                   # Documentation

🛠️ Requirements

Make sure your system meets these:

Python 3.8+

SSH enabled (sudo systemctl enable ssh && sudo systemctl start ssh)

Logging enabled at /var/log/auth.log

▶️ How to Use in Linux
1️⃣ Enable SSH Logging

Kali Linux may not log SSH attempts by default.

Run:

sudo systemctl enable ssh
sudo systemctl start ssh


Enable root login (for generating logs):

sudo passwd root


Now generate failed login logs:

sudo ssh root@localhost


Type wrong password a few times → log entries are created.

2️⃣ Run the Brute-Force Detection Script

Go to your project folder:

cd BruteForce-Detector


Run the script:

python3 brute_force_detector.py

🧪 Sample Output
🔍 Scanning log file for brute-force attempts...

-----------------------------------------
🚨 Possible Brute-Force Attack Detected!
IP: 192.168.1.12
Failed Attempts: 14
-----------------------------------------

-----------------------------------------
⚠️ Suspicious Activity
IP: 10.0.0.8
Failed Attempts: 5
-----------------------------------------

✅ Scan Complete!

💡 How the Script Works

📝 The script reads the Linux authentication log:

/var/log/auth.log


It extracts:

Source IP address

Type of failed login

Number of failed attempts

Then it:

Counts failed attempts per IP

Compares with threshold (default: 5)

Prints alerts on dangerous or suspicious activity

This simulates how real SIEM tools detect attacks.

🔧 Linux Commands Used
Purpose	Command
Start SSH service	sudo systemctl start ssh
Enable SSH on boot	sudo systemctl enable ssh
Try login (generate logs)	sudo ssh root@localhost
View logs manually	sudo cat /var/log/auth.log
Run the tool	python3 brute_force_detector.py
📈 Future Improvements

Real-time monitoring using watchdog

Email/SMS alert notifications

Export suspicious IPs to blacklist

Live dashboard using Flask

👩‍💻 Author

Rudhrabalan
Cybersecurity Student & Linux Security Enthusiast

⭐ Contribute

Fork the project, submit issues, or send a pull request!

If this tool helped you, please ⭐ the repository!