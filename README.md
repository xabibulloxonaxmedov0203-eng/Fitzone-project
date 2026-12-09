# FitZone — Gym Membership Management System

FitZone is a simple **Python** console application for managing gym members, membership plans, trainers, group classes, and check-ins.

## Features

* **Member Management:** register new members, view all members, check member details, update phone numbers, renew or change plans, and delete members
* **Membership Plans & Discounts:**
  * **Basic:** $25/month, 12 visits/month, gym access only
  * **Student:** $30/month, 16 visits/month, group classes, extra 15% discount for age 25 or younger
  * **Premium:** $45/month, unlimited visits, group classes, and a personal trainer
  * **Duration Discounts:** 5% for 3+ months, 10% for 6+ months, and 20% for 12 months
* **Check-In System:** verify remaining visit limits and record member visits
* **Group Classes:** book spots in *Yoga*, *Boxing*, and *Zumba* classes with capacity checks
* **Personal Trainers:** assign trainers to *Premium* members (up to 3 clients per trainer)
* **BMI Calculator:** calculate Body Mass Index from weight (kg) and height (cm) with basic fitness advice
* **Gym Report:** view member, trainer, and class counts, total income, breakdown by plan, class bookings, and the most active member

## Project Structure

* `FitZone.py` — main program file containing input validation helpers, OOP classes (`Person`, `Member`, `Trainer`, `Membership` plans, `GymClass`, `Gym`), menus, BMI calculator, report, and sample startup data

## How to Run

Make sure **Python 3** is installed on your computer. Open a terminal or PowerShell in the project folder and run:

```bash
python FitZone (3).py
```

Sample trainers, classes, and members are loaded automatically on startup for testing.

## Team (PCAD Project Work)

* **Team Leader:** Habibulloxon Ahmedov (@xabibulloxonaxmedov0203-eng)
* **Team Member:** Islomjon Agzamov (@islomjonagzamov77)
* **Team Member:** Muhammadali Uktamov (@muhammadali1uktamov-collab)
