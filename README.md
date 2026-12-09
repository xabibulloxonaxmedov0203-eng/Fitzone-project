# FitZone — Gym Membership Management System

## Team Members
* **Habibulloxon Ahmedov** — Student ID: `[Your Student ID]` (Team Leader)
* **Islomjon Agzamov** — Student ID: `[Islomjon Student ID]`
* **Muhammadali Uktamov** — Student ID: `[Muhammadali Student ID]`

## Problem & Solution Description
Managing a gym manually—tracking member visits, membership durations, discounts, group class capacities, and personal trainer limits—often leads to calculation mistakes and disorganized records.

**FitZone** is a Python console application that automates gym membership management. It handles member registration, plan pricing and discounts, check-in visit tracking, group class bookings, personal trainer assignments, BMI calculation, and summary reporting.

## How to Build and Run
1. Make sure **Python 3** is installed on your machine.
2. Download or clone the repository and open a terminal or PowerShell in the project folder.
3. Run the application:
   ```bash
   python "FitZone (3).py"
   ```
*(No external libraries or build steps are required; sample data loads automatically on startup.)*

## Main Features & Screenshots
* **Member Management:** Register new members, view member lists and details, update phone numbers, renew/change plans, and delete members.
* **Membership Plans & Discounts:** Supports *Basic* ($25/mo, 12 visits/mo), *Student* ($30/mo, 16 visits/mo, group classes, extra 15% off for age 25 or younger), and *Premium* ($45/mo, unlimited visits, group classes, personal trainer), plus duration discounts (5% for 3+ months, 10% for 6+ months, 20% for 12 months).
* **Check-In & Class/Trainer Booking:** Tracks remaining visits on check-in, books spots in *Yoga*, *Boxing*, and *Zumba* classes based on capacity, and assigns personal trainers to *Premium* members (max 3 clients per trainer).
* **BMI Calculator & Gym Report:** Calculates BMI from weight and height with fitness advice, and generates a summary report of members, income, plan counts, class bookings, and the most active member.

### Screenshots
* **Main Menu:** `![Main Menu](screenshots/main_menu.png)`
* **Member & Class Management:** `![Member Management](screenshots/members.png)`
* **Gym Report:** `![Gym Report](screenshots/report.png)`
