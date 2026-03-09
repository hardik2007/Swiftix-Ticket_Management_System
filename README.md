# SWIFTIX: Event Ticket Management & Resale System

SWIFTIX is a robust Python-based CLI application designed to streamline the lifecycle of event ticketing. It bridges the gap between event organizers and attendees by providing a centralized platform for primary bookings and a secure secondary marketplace for ticket resale.

## 🚀 Features

### Admin / Management Portal
* [cite_start]**Event Creation**: Register new events with unique IDs, venue details, pricing tiers, and real-time inventory tracking[cite: 58, 93].
* [cite_start]**Inventory Management**: Dynamically update or delete event listings to reflect current availability[cite: 60, 107].
* [cite_start]**Live Monitoring**: View comprehensive logs of all active events and their ticket statuses[cite: 113].

### Customer Portal
* [cite_start]**Smart Booking**: Integrated booking system that validates ticket availability and generates unique transaction IDs[cite: 63, 125].
* [cite_start]**Secondary Marketplace**: A dedicated resale platform allowing users to list purchased tickets at custom price points[cite: 66, 159].
* [cite_start]**Price Dynamics**: Sellers can modify listing prices based on market demand[cite: 68, 215].
* [cite_start]**Secure Transfers**: Automated logic to handle the transfer of ownership from sellers to buyers[cite: 67, 171].

## 🛠️ Tech Stack

* [cite_start]**Language**: Python 3.x [cite: 50, 89]
* [cite_start]**Database**: MySQL [cite: 51, 91]
* **Libraries**: `mysql-connector-python`, `python-dotenv`

## 📋 Database Schema

The system relies on a relational database consisting of three primary tables:
1. [cite_start]**EVENT**: Stores show details, venues, and ticket counts[cite: 73, 325].
2. [cite_start]**BUYER**: Records successful transactions and owner contact info[cite: 74, 327].
3. [cite_start]**SELLER**: Manages the resale inventory and secondary pricing[cite: 75, 326].



## 🔧 Setup & Installation

1. **Clone the repository**:
   ```bash
   git clone [https://github.com/hardik2007/swiftix.git](https://github.com/hardik2007/swiftix.git)
   cd swiftix