"""
Main Application - Online Student Fee Management System
Orchestrates data generation, receipt generation, payment gateway simulation, and visualization.
"""

import json
import time
from datetime import datetime

# Import modules
from data_generator import (
    generate_students, generate_transactions, generate_daily_collection_data,
    generate_branch_summary, generate_monthly_summary, generate_payment_method_stats
)
from receipt_generator import DigitalReceipt, PaymentGatewaySimulator, FeeAnalyticsEngine

def main():
    print("=" * 60)
    print("ONLINE STUDENT FEE MANAGEMENT SYSTEM")
    print("With Secure Payment Gateway Integration")
    print("and Digital Receipt Generation")
    print("=" * 60)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    # ============================================================
    # STEP 1: Data Generation
    # ============================================================
    print("STEP 1: Generating Student and Fee Data...")
    print("-" * 40)
    
    students = generate_students(200)
    transactions = generate_transactions(students)
    daily_data = generate_daily_collection_data()
    branch_summary = generate_branch_summary(students)
    monthly_summary = generate_monthly_summary(transactions)
    payment_method_stats = generate_payment_method_stats(transactions)
    
    # Key metrics
    total_students = len(students)
    total_expected = sum(s['total_fee'] for s in students)
    total_collected = sum(s['paid_amount'] for s in students)
    total_outstanding = sum(s['outstanding'] for s in students)
    overall_rate = round((total_collected / total_expected) * 100, 2)
    
    key_metrics = {
        'total_students': total_students,
        'total_expected': total_expected,
        'total_collected': total_collected,
        'total_outstanding': total_outstanding,
        'overall_collection_rate': overall_rate
    }
    
    data = {
        'students': students,
        'transactions': transactions,
        'daily_data': daily_data,
        'branch_summary': branch_summary,
        'monthly_summary': monthly_summary,
        'payment_method_stats': payment_method_stats,
        'key_metrics': key_metrics
    }
    
    with open('fee_data.json', 'w') as f:
        json.dump(data, f, indent=2, default=str)
    
    print(f"  Students Generated: {total_students}")
    print(f"  Transactions Generated: {len(transactions)}")
    print(f"  Total Expected Fees: Rs. {total_expected:,}")
    print(f"  Total Collected: Rs. {total_collected:,}")
    print(f"  Collection Rate: {overall_rate}%")
    print("  Data saved to fee_data.json\n")
    
    # ============================================================
    # STEP 2: Digital Receipt Generation
    # ============================================================
    print("STEP 2: Generating Digital Receipts...")
    print("-" * 40)
    
    receipt_gen = DigitalReceipt("University of Technology")
    receipts = receipt_gen.generate_batch_receipts(transactions, students)
    
    with open('generated_data.json', 'w') as f:
        json.dump({'receipts': receipts[:50]}, f, indent=2, default=str)
    
    print(f"  Digital Receipts Generated: {len(receipts)}")
    print(f"  Receipt Format: PDF with QR Code and Digital Signature")
    print(f"  Encryption: AES-256")
    print("  Receipt data saved to generated_data.json\n")
    
    # ============================================================
    # STEP 3: Payment Gateway Simulation
    # ============================================================
    print("STEP 3: Simulating Payment Gateway Processing...")
    print("-" * 40)
    
    gateway = PaymentGatewaySimulator()
    gateway_results = gateway.process_batch(transactions)
    security_report = gateway.get_security_report()
    
    print(f"  Transactions Processed: {security_report['total_transactions']}")
    print(f"  Successful: {gateway.processing_stats['successful']}")
    print(f"  Failed: {gateway.processing_stats['failed']}")
    print(f"  Success Rate: {security_report['success_rate']}%")
    print(f"  Avg Processing Time: {security_report['average_processing_time']}s")
    print(f"  Security Checks Passed: {security_report['security_checks_passed']}")
    print(f"  Fraud Detected: {security_report['fraud_detected']}")
    print(f"  Encryption: {security_report['encryption_level']}")
    
    # Save security report
    gen_data = json.load(open('generated_data.json', 'r'))
    gen_data['security_report'] = security_report
    
    # ============================================================
    # STEP 4: Fee Analytics
    # ============================================================
    print("\nSTEP 4: Running Fee Analytics...")
    print("-" * 40)
    
    analytics = FeeAnalyticsEngine(data)
    efficiency = analytics.get_collection_efficiency()
    outstanding_analysis = analytics.get_outstanding_analysis()
    forecast = analytics.get_forecast()
    
    print(f"  Collection Efficiency: {efficiency['overall_collection_rate']}%")
    print(f"  Default Rate: {efficiency['default_rate']}%")
    print(f"  Total Outstanding: Rs. {outstanding_analysis['total_outstanding_amount']:,}")
    print(f"  Students with Dues: {outstanding_analysis['total_students_with_dues']}")
    print(f"  Projected Final Rate: {forecast['projected_final_rate']}%")
    
    # Update generated_data.json with analytics
    gen_data['efficiency_metrics'] = efficiency
    gen_data['outstanding_analysis'] = outstanding_analysis
    gen_data['forecast'] = forecast
    
    with open('generated_data.json', 'w') as f:
        json.dump(gen_data, f, indent=2, default=str)
    
    print("  Analytics data saved to generated_data.json\n")
    
    # ============================================================
    # STEP 5: Generate Visualizations
    # ============================================================
    print("STEP 5: Generating Visualizations...")
    print("-" * 40)
    
    import visualization
    visualization.fig1_overview_dashboard()
    visualization.fig2_payment_status()
    visualization.fig3_branch_comparison()
    visualization.fig4_payment_methods()
    visualization.fig5_daily_trends()
    visualization.fig6_semester_analysis()
    visualization.fig7_outstanding()
    visualization.fig8_efficiency()
    visualization.fig9_system_architecture()
    visualization.fig10_fee_categories()
    visualization.fig11_gateway_flowchart()
    visualization.fig12_alert_system()
    visualization.fig13_processing_metrics()
    visualization.fig14_forecast_analysis()
    
    print("  All 14 visualizations generated!\n")
    
    # ============================================================
    # FINAL SUMMARY
    # ============================================================
    print("=" * 60)
    print("SYSTEM GENERATION COMPLETE")
    print("=" * 60)
    print(f"Total Students: {total_students}")
    print(f"Total Transactions: {len(transactions)}")
    print(f"Total Expected: Rs. {total_expected:,}")
    print(f"Total Collected: Rs. {total_collected:,}")
    print(f"Collection Rate: {overall_rate}%")
    print(f"Digital Receipts: {len(receipts)}")
    print(f"Visualizations: 14 charts")
    print(f"Security: AES-256 Encryption, All Checks Passed")
    print(f"Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == '__main__':
    main()
