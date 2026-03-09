# SWIFTIX: Event Ticket Management & Resale System

SWIFTIX is a robust Python-based CLI application designed to streamline the lifecycle of event ticketing. It bridges the gap between event organizers and attendees by providing a centralized platform for primary bookings and a secure secondary marketplace for ticket resale.

## 🚀 Features

### Admin / Management Portal
* **Event Creation**: Register new events with unique IDs, venue details, pricing tiers, and real-time inventory tracking.
* **Inventory Management**: Dynamically update or delete event listings to reflect current availability.
* **Live Monitoring**: View comprehensive logs of all active events and their ticket statuses.

### Customer Portal
* **Smart Booking**: Integrated booking system that validates ticket availability and generates unique transaction IDs.
* **Secondary Marketplace**: A dedicated resale platform allowing users to list purchased tickets at custom price points.
* **Price Dynamics**: Sellers can modify listing prices based on market demand.
* **Secure Transfers**: Automated logic to handle the transfer of ownership from sellers to buyers.

## 🛠️ Tech Stack

* **Language**: Python 3.x 
* **Database**: MySQL 
* **Libraries**: `mysql-connector-python`, `python-dotenv`

## 📋 Database Schema

The system relies on a relational database consisting of three primary tables:
1. **EVENT**: Stores show details, venues, and ticket counts.
2. **BUYER**: Records successful transactions and owner contact info.
3. **SELLER**: Manages the resale inventory and secondary pricing.



## 🔧 Setup & Installation

1. **Clone the repository**:
   ```bash
   git clone [https://github.com/hardik2007/swiftix.git](https://github.com/hardik2007/swiftix.git)
   cd swiftix