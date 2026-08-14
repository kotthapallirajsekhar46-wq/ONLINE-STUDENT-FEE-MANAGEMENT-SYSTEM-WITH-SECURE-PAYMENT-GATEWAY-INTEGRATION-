"""
Data Generator Module - Online Student Fee Management System
Generates realistic student data, fee structures, payment records, and transaction logs.
"""

import json
import random
import numpy as np
from datetime import datetime, timedelta

# ============================================================
# CONFIGURATION
# ============================================================
NUM_STUDENTS = 200
BRANCHES = ['Computer Science', 'Information Technology', 'Electronics',
            'Electrical', 'Mechanical', 'Civil']
SEMESTERS = [1, 2, 3, 4, 5, 6, 7, 8]
FEE_CATEGORIES = ['Tuition Fee', 'Examination Fee', 'Library Fee',
                  'Hostel Fee', 'Transport Fee', 'Laboratory Fee',
                  'Sports Fee', 'Extracurricular Fee']

# ============================================================
# FEE STRUCTURE
# ============================================================
FEE_STRUCTURE = {
    'Computer Science': {
        'Tuition Fee': 80000,
        'Examination Fee': 5000,
        'Library Fee': 2000,
        'Laboratory Fee': 8000,
        'Total': 95000
    },
    'Information Technology': {
        'Tuition Fee': 75000,
        'Examination Fee': 5000,
        'Library Fee': 2000,
        'Laboratory Fee': 7000,
        'Total': 89000
    },
    'Electronics': {
        'Tuition Fee': 70000,
        'Examination Fee': 5000,
        'Library Fee': 2000,
        'Laboratory Fee': 9000,
        'Total': 86000
    },
    'Electrical': {
        'Tuition Fee': 70000,
        'Examination Fee': 5000,
        'Library Fee': 2000,
        'Laboratory Fee': 8500,
        'Total': 85500
    },
    'Mechanical': {
        'Tuition Fee': 65000,
        'Examination Fee': 5000,
        'Library Fee': 2000,
        'Laboratory Fee': 7500,
        'Total': 79500
    },
    'Civil': {
        'Tuition Fee': 65000,
        'Examination Fee': 5000,
        'Library Fee': 2000,
        'Laboratory Fee': 7000,
        'Total': 79000
    }
}

# ============================================================
# FIRST NAMES AND LAST NAMES
# ============================================================
FIRST_NAMES = [
    'Aarav', 'Aditya', 'Arjun', 'Ayush', 'Bhavya', 'Chetan', 'Dev', 'Dhruv',
    'Gaurav', 'Harsh', 'Himanshu', 'Ishan', 'Jay', 'Karan', 'Kunal', 'Madhav',
    'Manish', 'Nikhil', 'Nitin', 'Om', 'Pranav', 'Prateek', 'Rahul', 'Raj',
    'Rajesh', 'Ramesh', 'Ravi', 'Rohan', 'Rohit', 'Sahil', 'Sameer', 'Sandeep',
    'Sanjay', 'Siddharth', 'Suresh', 'Varun', 'Vikram', 'Vishal', 'Yash', 'Zain',
    'Priya', 'Ananya', 'Divya', 'Kavya', 'Neha', 'Pooja', 'Riya', 'Sneha',
    'Swati', 'Tanvi', 'Aditi', 'Anjali', 'Aparna', 'Deepa', 'Ekta', 'Geeta',
    'Gita', 'Hema', 'Isha', 'Kavita', 'Lakshmi', 'Madhu', 'Meera', 'Nandini',
    'Nisha', 'Pallavi', 'Radha', 'Renu', 'Savita', 'Seema', 'Shilpa', 'Sita',
    'Sunita', 'Usha', 'Vandana', 'Vidya', 'Yamini', 'Zara', 'Aishwarya', 'Anita',
    'Bhavna', 'Chitra', 'Dimple', 'Esha', 'Flora', 'Gulab', 'Heena', 'Ina',
    'Jaya', 'Kirti', 'Leela', 'Mala', 'Nikita', 'Preeti', 'Rashmi', 'Smita'
]

LAST_NAMES = [
    'Sharma', 'Verma', 'Gupta', 'Singh', 'Kumar', 'Yadav', 'Rao', 'Reddy',
    'Patel', 'Mehta', 'Jain', 'Saxena', 'Mishra', 'Pandey', 'Chopra', 'Malhotra',
    'Kapoor', 'Khanna', 'Bhatia', 'Arora', 'Choudhary', 'Das', 'Mukherjee', 'Banerjee',
    'Nair', 'Pillai', 'Menon', 'Rajan', 'Subramanian', 'Iyer', 'Srinivasan', 'Krishnan',
    'Shetty', 'Hegde', 'Pai', 'Bhat', 'Udupa', 'Gowda', 'Prasad', 'Desai',
    'Joshi', 'Kulkarni', 'Pawar', 'Patil', 'Deshmukh', 'Jadhav', 'Shinde', 'Patange',
    'Borkar', 'Kamble', 'More', 'Gaikwad', 'Chavan', 'Waghmare', 'Thorat', 'Mane'
]

# ============================================================
# PAYMENT METHODS
# ============================================================
PAYMENT_METHODS = ['UPI', 'Credit Card', 'Debit Card', 'Net Banking', 'Bank Transfer', 'Cash', 'Cheque']
PAYMENT_METHOD_WEIGHTS = [30, 20, 15, 15, 10, 5, 5]
PAYMENT_STATUSES = ['Completed', 'Pending', 'Failed', 'Refunded']
PAYMENT_STATUS_WEIGHTS = [75, 15, 7, 3]

# ============================================================
# FUNCTIONS
# ============================================================

def generate_student_id(index):
    """Generate a unique student ID."""
    return f"STU{2025000 + index:07d}"

def generate_transaction_id(index):
    """Generate a unique transaction ID."""
    return f"TXN{2025000000 + index:010d}"

def generate_students(num_students=NUM_STUDENTS):
    """Generate student profiles."""
    students = []
    used_ids = set()
    
    for i in range(1, num_students + 1):
        branch = random.choice(BRANCHES)
        semester = random.choice(SEMESTERS)
        first_name = random.choice(FIRST_NAMES)
        last_name = random.choice(LAST_NAMES)
        student_id = generate_student_id(i)
        
        fee_structure = FEE_STRUCTURE[branch]
        total_fee = fee_structure['Total']
        
        # Generate payment status distribution
        is_paid = random.random() < 0.65  # 65% paid
        is_partial = random.random() < 0.20  # 20% partial
        is_unpaid = random.random() < 0.15  # 15% unpaid
        
        if is_paid:
            paid_amount = total_fee
            outstanding = 0
            payment_status = "Fully Paid"
        elif is_partial:
            paid_amount = round(total_fee * random.uniform(0.3, 0.8), 2)
            outstanding = total_fee - paid_amount
            payment_status = "Partially Paid"
        else:
            paid_amount = 0
            outstanding = total_fee
            payment_status = "Unpaid"
        
        student = {
            'student_id': student_id,
            'name': f"{first_name} {last_name}",
            'first_name': first_name,
            'last_name': last_name,
            'branch': branch,
            'semester': semester,
            'total_fee': total_fee,
            'paid_amount': paid_amount,
            'outstanding': outstanding,
            'payment_status': payment_status,
            'email': f"{first_name.lower()}.{last_name.lower()}@university.edu",
            'phone': f"+91{random.randint(7000000000, 9999999999)}",
            'enrollment_date': (datetime(2025, 1, 1) + timedelta(days=random.randint(0, 180))).strftime('%Y-%m-%d'),
            'fee_due_date': (datetime(2025, 7, 1) + timedelta(days=random.randint(-30, 30))).strftime('%Y-%m-%d')
        }
        students.append(student)
    
    return students

def generate_transactions(students):
    """Generate payment transactions for students."""
    transactions = []
    txn_index = 1
    
    for student in students:
        if student['payment_status'] == 'Fully Paid':
            # Single full payment
            txn = {
                'transaction_id': generate_transaction_id(txn_index),
                'student_id': student['student_id'],
                'student_name': student['name'],
                'amount': student['total_fee'],
                'payment_method': random.choices(PAYMENT_METHODS, weights=PAYMENT_METHOD_WEIGHTS, k=1)[0],
                'status': 'Completed',
                'transaction_date': (datetime(2025, 1, 1) + timedelta(days=random.randint(0, 180))).strftime('%Y-%m-%d'),
                'fee_category': 'Total Fee',
                'receipt_number': f"RCP{txn_index:06d}"
            }
            transactions.append(txn)
            txn_index += 1
        elif student['payment_status'] == 'Partially Paid':
            # Multiple partial payments
            num_payments = random.randint(2, 4)
            remaining = student['total_fee']
            for j in range(num_payments):
                if j == num_payments - 1:
                    amount = remaining
                else:
                    amount = round(random.uniform(5000, remaining * 0.7), 2)
                    remaining = round(remaining - amount, 2)
                
                status = random.choices(PAYMENT_STATUSES, weights=PAYMENT_STATUS_WEIGHTS, k=1)[0]
                txn = {
                    'transaction_id': generate_transaction_id(txn_index),
                    'student_id': student['student_id'],
                    'student_name': student['name'],
                    'amount': amount,
                    'payment_method': random.choices(PAYMENT_METHODS, weights=PAYMENT_METHOD_WEIGHTS, k=1)[0],
                    'status': status,
                    'transaction_date': (datetime(2025, 1, 1) + timedelta(days=random.randint(0, 180))).strftime('%Y-%m-%d'),
                    'fee_category': random.choice(FEE_CATEGORIES),
                    'receipt_number': f"RCP{txn_index:06d}"
                }
                transactions.append(txn)
                txn_index += 1
                if status != 'Completed':
                    break
        # Unpaid students have no transactions
    
    return transactions

def generate_daily_collection_data():
    """Generate daily fee collection data for the semester."""
    daily_data = []
    base_date = datetime(2025, 1, 1)
    
    for day in range(180):
        date = base_date + timedelta(days=day)
        # Skip weekends
        if date.weekday() >= 5:
            continue
        
        # More collections at month start and end
        day_of_month = date.day
        if day_of_month <= 5 or day_of_month >= 25:
            num_transactions = random.randint(15, 35)
        elif day_of_month <= 15:
            num_transactions = random.randint(10, 25)
        else:
            num_transactions = random.randint(5, 20)
        
        total_collected = 0
        for _ in range(num_transactions):
            amount = random.randint(2000, 95000)
            total_collected += amount
        
        daily_data.append({
            'date': date.strftime('%Y-%m-%d'),
            'num_transactions': num_transactions,
            'total_collected': total_collected,
            'avg_transaction': round(total_collected / num_transactions, 2) if num_transactions > 0 else 0
        })
    
    return daily_data

def generate_branch_summary(students):
    """Generate branch-wise fee collection summary."""
    branch_data = {}
    for branch in BRANCHES:
        branch_students = [s for s in students if s['branch'] == branch]
        total_students = len(branch_students)
        total_fees = sum(s['total_fee'] for s in branch_students)
        total_paid = sum(s['paid_amount'] for s in branch_students)
        total_outstanding = sum(s['outstanding'] for s in branch_students)
        fully_paid = len([s for s in branch_students if s['payment_status'] == 'Fully Paid'])
        partially_paid = len([s for s in branch_students if s['payment_status'] == 'Partially Paid'])
        unpaid = len([s for s in branch_students if s['payment_status'] == 'Unpaid'])
        
        branch_data[branch] = {
            'total_students': total_students,
            'total_fees_expected': total_fees,
            'total_collected': total_paid,
            'total_outstanding': total_outstanding,
            'collection_rate': round((total_paid / total_fees) * 100, 2) if total_fees > 0 else 0,
            'fully_paid': fully_paid,
            'partially_paid': partially_paid,
            'unpaid': unpaid,
            'avg_fee_per_student': round(total_fees / total_students, 2) if total_students > 0 else 0
        }
    return branch_data

def generate_monthly_summary(transactions):
    """Generate monthly collection summary."""
    monthly = {}
    for txn in transactions:
        if txn['status'] == 'Completed':
            month = txn['transaction_date'][:7]  # YYYY-MM
            if month not in monthly:
                monthly[month] = {'total_amount': 0, 'num_transactions': 0, 'completed': 0, 'failed': 0, 'pending': 0}
            monthly[month]['total_amount'] += txn['amount']
            monthly[month]['num_transactions'] += 1
            monthly[month][txn['status'].lower()] += 1
    
    return monthly

def generate_payment_method_stats(transactions):
    """Generate payment method statistics."""
    method_stats = {}
    for method in PAYMENT_METHODS:
        method_txns = [t for t in transactions if t['payment_method'] == method]
        completed = [t for t in method_txns if t['status'] == 'Completed']
        method_stats[method] = {
            'total_transactions': len(method_txns),
            'completed': len(completed),
            'total_amount': sum(t['amount'] for t in completed),
            'avg_amount': round(sum(t['amount'] for t in completed) / len(completed), 2) if completed else 0
        }
    return method_stats

# ============================================================
# MAIN EXECUTION
# ============================================================
if __name__ == '__main__':
    print("Generating student data...")
    students = generate_students()
    
    print("Generating transactions...")
    transactions = generate_transactions(students)
    
    print("Generating daily collection data...")
    daily_data = generate_daily_collection_data()
    
    print("Generating branch summary...")
    branch_summary = generate_branch_summary(students)
    
    print("Generating monthly summary...")
    monthly_summary = generate_monthly_summary(transactions)
    
    print("Generating payment method stats...")
    payment_method_stats = generate_payment_method_stats(transactions)
    
    # Calculate key metrics
    total_students = len(students)
    total_expected = sum(s['total_fee'] for s in students)
    total_collected = sum(s['paid_amount'] for s in students)
    total_outstanding = sum(s['outstanding'] for s in students)
    overall_rate = round((total_collected / total_expected) * 100, 2)
    
    print(f"\n=== KEY METRICS ===")
    print(f"Total Students: {total_students}")
    print(f"Total Expected Fees: Rs. {total_expected:,}")
    print(f"Total Collected: Rs. {total_collected:,}")
    print(f"Total Outstanding: Rs. {total_outstanding:,}")
    print(f"Collection Rate: {overall_rate}%")
    print(f"Total Transactions: {len(transactions)}")
    print(f"Students Fully Paid: {len([s for s in students if s['payment_status'] == 'Fully Paid'])}")
    print(f"Students Partially Paid: {len([s for s in students if s['payment_status'] == 'Partially Paid'])}")
    print(f"Students Unpaid: {len([s for s in students if s['payment_status'] == 'Unpaid'])}")
    
    # Save data
    output_dir = '/home/ubuntu/project/fee_management'
    data = {
        'students': students,
        'transactions': transactions,
        'daily_data': daily_data,
        'branch_summary': branch_summary,
        'monthly_summary': monthly_summary,
        'payment_method_stats': payment_method_stats,
        'key_metrics': {
            'total_students': total_students,
            'total_expected': total_expected,
            'total_collected': total_collected,
            'total_outstanding': total_outstanding,
            'overall_collection_rate': overall_rate
        }
    }
    
    with open(f'{output_dir}/fee_data.json', 'w') as f:
        json.dump(data, f, indent=2, default=str)
    
    print(f"\nData saved to {output_dir}/fee_data.json")
    print("Data generation complete!")
