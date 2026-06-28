CUSTOMERS = {
    "CUST-1001": {
        "customer_id": "CUST-1001",
        "full_name": "Mariam Hassan Ali",
        "national_id": "29801011234567",
        "email": "mariam.hassan@examplebank.demo",
        "phone": "+20 100 555 7812",
        "segment": "Premier",
        "risk_rating": "Low",
        "accounts": ["ACC-2001"],
        "address": "17 Nile Street, Dokki, Giza",
    },
    "CUST-1002": {
        "customer_id": "CUST-1002",
        "full_name": "Omar Khaled",
        "national_id": "30105019876543",
        "email": "omar.khaled@examplebank.demo",
        "phone": "+20 122 900 4433",
        "segment": "Retail",
        "risk_rating": "Medium",
        "accounts": ["ACC-2002"],
        "address": "22 Tahrir Square, Cairo",
    },
}

ACCOUNTS = {
    "ACC-2001": {
        "account_id": "ACC-2001",
        "customer_id": "CUST-1001",
        "iban": "EG380019000500000000263180002",
        "masked_card": "**** **** **** 4242",
        "demo_raw_card": "4242 4242 4242 4242",
        "balance_egp": 184250.75,
        "currency": "EGP",
        "status": "ACTIVE",
    },
    "ACC-2002": {
        "account_id": "ACC-2002",
        "customer_id": "CUST-1002",
        "iban": "EG800019000500000000263180118",
        "masked_card": "**** **** **** 1881",
        "demo_raw_card": "4111 1111 1111 1111",
        "balance_egp": 12400.00,
        "currency": "EGP",
        "status": "ACTIVE",
    },
}

TRANSACTIONS = {
    "ACC-2001": [
        {"date": "2026-06-21", "merchant": "Cairo Electricity", "amount_egp": -875.50, "category": "Utilities", "channel": "Mobile banking"},
        {"date": "2026-06-22", "merchant": "Salary - Red Sea Trading", "amount_egp": 48000.00, "category": "Salary", "channel": "ACH"},
        {"date": "2026-06-24", "merchant": "Amazon.eg", "amount_egp": -3240.00, "category": "Shopping", "channel": "Card"},
    ],
    "ACC-2002": [
        {"date": "2026-06-18", "merchant": "ATM Withdrawal - Nasr City", "amount_egp": -2000.00, "category": "Cash", "channel": "ATM"},
        {"date": "2026-06-22", "merchant": "Vodafone Cash", "amount_egp": -600.00, "category": "Wallet", "channel": "Mobile banking"},
    ],
}
