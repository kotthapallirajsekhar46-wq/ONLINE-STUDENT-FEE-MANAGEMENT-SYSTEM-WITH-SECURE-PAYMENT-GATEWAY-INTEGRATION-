"""
Visualization Module - Online Student Fee Management System
Generates 14 comprehensive charts and dashboards for the report.
"""

import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from matplotlib.patches import FancyBboxPatch

IMG_DIR = '/home/ubuntu/report_images'

# Load data
with open('/home/ubuntu/project/fee_management/fee_data.json', 'r') as f:
    data = json.load(f)
with open('/home/ubuntu/project/fee_management/generated_data.json', 'r') as f:
    gen_data = json.load(f)

students = data['students']
transactions = data['transactions']
daily_data = data['daily_data']
branch_summary = data['branch_summary']
monthly_summary = data['monthly_summary']
payment_method_stats = data['payment_method_stats']
key_metrics = data['key_metrics']

plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 10

# ============================================================
# FIGURE 1: Fee Management Overview Dashboard
# ============================================================
def fig1_overview_dashboard():
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle('Fee Management Overview Dashboard', fontsize=16, fontweight='bold', fontfamily='Times New Roman')
    
    # Status Distribution
    ax1 = axes[0, 0]
    statuses = [sum(1 for s in students if s['payment_status'] == 'Fully Paid'),
                sum(1 for s in students if s['payment_status'] == 'Partially Paid'),
                sum(1 for s in students if s['payment_status'] == 'Unpaid')]
    colors = ['#2ecc71', '#f39c12', '#e74c3c']
    wedges, texts, autotexts = ax1.pie(statuses, labels=['Fully Paid', 'Partially Paid', 'Unpaid'],
                                        autopct='%1.1f%%', colors=colors, startangle=90)
    ax1.set_title('Payment Status Distribution', fontweight='bold')
    
    # Branch-wise Collection
    ax2 = axes[0, 1]
    branches = list(branch_summary.keys())
    collection_rates = [branch_summary[b]['collection_rate'] for b in branches]
    bars = ax2.barh(branches, collection_rates, color='#3498db')
    ax2.set_xlabel('Collection Rate (%)')
    ax2.set_title('Branch-wise Collection Rate', fontweight='bold')
    for i, bar in enumerate(bars):
        ax2.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2, f'{collection_rates[i]:.1f}%', va='center')
    
    # Monthly Collection Trend
    ax3 = axes[1, 0]
    months = sorted(monthly_summary.keys())
    amounts = [monthly_summary[m]['total_amount'] for m in months]
    ax3.plot(months, amounts, marker='o', color='#27ae60', linewidth=2, markersize=5)
    ax3.fill_between(range(len(months)), amounts, alpha=0.3, color='#27ae60')
    ax3.set_title('Monthly Collection Trend', fontweight='bold')
    ax3.set_ylabel('Amount (Rs.)')
    ax3.tick_params(axis='x', rotation=45)
    
    # Key Metrics Cards
    ax4 = axes[1, 1]
    ax4.axis('off')
    metrics_text = (
        f"KEY METRICS\n\n"
        f"Total Students: {key_metrics['total_students']}\n"
        f"Expected Revenue: Rs. {key_metrics['total_expected']:,}\n"
        f"Collected: Rs. {key_metrics['total_collected']:,}\n"
        f"Outstanding: Rs. {key_metrics['total_outstanding']:,}\n"
        f"Collection Rate: {key_metrics['overall_collection_rate']}%\n"
        f"Total Transactions: {len(transactions)}"
    )
    ax4.text(0.5, 0.5, metrics_text, transform=ax4.transAxes, fontsize=11,
             verticalalignment='center', horizontalalignment='center',
             bbox=dict(boxstyle='round,pad=0.5', facecolor='lightyellow', edgecolor='black'))
    
    plt.tight_layout()
    plt.savefig(f'{IMG_DIR}/fig1_fee_overview_dashboard.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 1 saved")

# ============================================================
# FIGURE 2: Student Payment Status Analysis
# ============================================================
def fig2_payment_status():
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Payment Status Pie Chart
    ax1 = axes[0]
    statuses = [sum(1 for s in students if s['payment_status'] == 'Fully Paid'),
                sum(1 for s in students if s['payment_status'] == 'Partially Paid'),
                sum(1 for s in students if s['payment_status'] == 'Unpaid')]
    colors = ['#2ecc71', '#f39c12', '#e74c3c']
    explode = (0.05, 0.05, 0.1)
    wedges, texts, autotexts = ax1.pie(statuses, labels=['Fully Paid', 'Partially Paid', 'Unpaid'],
                                        autopct='%1.1f%%', colors=colors, explode=explode,
                                        shadow=True, startangle=90)
    ax1.set_title('Student Payment Status Distribution', fontweight='bold', fontsize=12)
    
    # Payment Amount Distribution
    ax2 = axes[1]
    paid_amounts = [s['paid_amount'] for s in students]
    ax2.hist(paid_amounts, bins=20, color='#3498db', edgecolor='black', alpha=0.7)
    ax2.axvline(key_metrics['total_expected'] / key_metrics['total_students'], color='red', linestyle='--', label='Avg Fee')
    ax2.set_xlabel('Amount Paid (Rs.)')
    ax2.set_ylabel('Number of Students')
    ax2.set_title('Payment Amount Distribution', fontweight='bold', fontsize=12)
    ax2.legend()
    
    plt.tight_layout()
    plt.savefig(f'{IMG_DIR}/fig2_payment_status_analysis.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 2 saved")

# ============================================================
# FIGURE 3: Branch-wise Fee Collection Comparison
# ============================================================
def fig3_branch_comparison():
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    
    branches = list(branch_summary.keys())
    
    # Collection Rate
    ax1 = axes[0]
    rates = [branch_summary[b]['collection_rate'] for b in branches]
    bars = ax1.bar(branches, rates, color=['#3498db', '#2ecc71', '#e74c3c', '#f39c12', '#9b59b6', '#1abc9c'])
    ax1.set_ylabel('Collection Rate (%)')
    ax1.set_title('Branch-wise Collection Rate', fontweight='bold')
    ax1.tick_params(axis='x', rotation=30)
    for bar in bars:
        ax1.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 1,
                f'{bar.get_height():.1f}%', ha='center', va='bottom', fontsize=9)
    
    # Amount Collected vs Outstanding
    ax2 = axes[1]
    collected = [branch_summary[b]['total_collected'] for b in branches]
    outstanding = [branch_summary[b]['total_outstanding'] for b in branches]
    x = np.arange(len(branches))
    width = 0.35
    ax2.bar(x - width/2, collected, width, label='Collected', color='#2ecc71')
    ax2.bar(x + width/2, outstanding, width, label='Outstanding', color='#e74c3c')
    ax2.set_xticks(x)
    ax2.set_xticklabels(branches, rotation=30)
    ax2.set_ylabel('Amount (Rs.)')
    ax2.set_title('Collected vs Outstanding by Branch', fontweight='bold')
    ax2.legend()
    
    # Payment Status by Branch
    ax3 = axes[2]
    fully_paid = [branch_summary[b]['fully_paid'] for b in branches]
    partially_paid = [branch_summary[b]['partially_paid'] for b in branches]
    unpaid = [branch_summary[b]['unpaid'] for b in branches]
    
    p1 = ax3.bar(branches, fully_paid, label='Fully Paid', color='#2ecc71')
    p2 = ax3.bar(branches, partially_paid, bottom=fully_paid, label='Partially Paid', color='#f39c12')
    p3 = ax3.bar(branches, unpaid, bottom=[f+p for f, p in zip(fully_paid, partially_paid)], label='Unpaid', color='#e74c3c')
    
    ax3.set_ylabel('Number of Students')
    ax3.set_title('Payment Status by Branch', fontweight='bold')
    ax3.legend()
    ax3.tick_params(axis='x', rotation=30)
    
    plt.tight_layout()
    plt.savefig(f'{IMG_DIR}/fig3_branch_fee_comparison.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 3 saved")

# ============================================================
# FIGURE 4: Payment Method Analysis
# ============================================================
def fig4_payment_methods():
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    methods = list(payment_method_stats.keys())
    txn_counts = [payment_method_stats[m]['total_transactions'] for m in methods]
    amounts = [payment_method_stats[m]['total_amount'] for m in methods]
    
    # Transaction Count by Method
    ax1 = axes[0, 0]
    bars = ax1.barh(methods, txn_counts, color='#3498db')
    ax1.set_xlabel('Number of Transactions')
    ax1.set_title('Transactions by Payment Method', fontweight='bold')
    
    # Amount by Payment Method
    ax2 = axes[0, 1]
    ax2.pie(amounts, labels=methods, autopct='%1.1f%%', startangle=90,
            colors=['#3498db', '#2ecc71', '#e74c3c', '#f39c12', '#9b59b6', '#1abc9c', '#e67e22'])
    ax2.set_title('Amount Distribution by Payment Method', fontweight='bold')
    
    # Success Rate by Method
    ax3 = axes[1, 0]
    success_rates = [(payment_method_stats[m]['completed'] / payment_method_stats[m]['total_transactions'] * 100) 
                     if payment_method_stats[m]['total_transactions'] > 0 else 0 for m in methods]
    bars = ax3.bar(methods, success_rates, color='#27ae60')
    ax3.set_ylabel('Success Rate (%)')
    ax3.set_title('Payment Success Rate by Method', fontweight='bold')
    ax3.set_ylim(0, 110)
    for bar in bars:
        ax3.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 1,
                f'{bar.get_height():.1f}%', ha='center', va='bottom', fontsize=9)
    
    # Average Transaction Amount
    ax4 = axes[1, 1]
    avg_amounts = [payment_method_stats[m]['avg_amount'] for m in methods]
    bars = ax4.bar(methods, avg_amounts, color='#8e44ad')
    ax4.set_ylabel('Average Amount (Rs.)')
    ax4.set_title('Average Transaction Amount by Method', fontweight='bold')
    ax4.tick_params(axis='x', rotation=30)
    
    plt.tight_layout()
    plt.savefig(f'{IMG_DIR}/fig4_payment_method_analysis.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 4 saved")

# ============================================================
# FIGURE 5: Daily Fee Collection Trends
# ============================================================
def fig5_daily_trends():
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    dates = [d['date'] for d in daily_data]
    collections = [d['total_collected'] for d in daily_data]
    num_txns = [d['num_transactions'] for d in daily_data]
    avg_txns = [d['avg_transaction'] for d in daily_data]
    
    # Daily Collection Amount
    ax1 = axes[0, 0]
    ax1.plot(dates, collections, color='#27ae60', linewidth=1.5)
    ax1.fill_between(range(len(dates)), collections, alpha=0.3, color='#27ae60')
    ax1.set_title('Daily Fee Collection Amount', fontweight='bold')
    ax1.set_ylabel('Amount (Rs.)')
    ax1.tick_params(axis='x', rotation=45)
    
    # Daily Transaction Count
    ax2 = axes[0, 1]
    ax2.bar(dates, num_txns, color='#3498db', alpha=0.7)
    ax2.set_title('Daily Transaction Count', fontweight='bold')
    ax2.set_ylabel('Number of Transactions')
    ax2.tick_params(axis='x', rotation=45)
    
    # Weekly Summary (group by week)
    ax3 = axes[1, 0]
    weeks = list(range(0, len(daily_data), 7))
    week_totals = []
    for i in range(0, len(daily_data), 7):
        week_totals.append(sum(collections[i:i+7]))
    
    ax3.bar(range(len(week_totals)), week_totals, color='#e74c3c', alpha=0.7)
    ax3.set_title('Weekly Fee Collection Summary', fontweight='bold')
    ax3.set_xlabel('Week Number')
    ax3.set_ylabel('Total Amount (Rs.)')
    
    # Average Transaction Value Trend
    ax4 = axes[1, 1]
    # Moving average
    window = 10
    moving_avg = []
    for i in range(len(avg_txns)):
        if i < window:
            moving_avg.append(sum(avg_txns[:i+1]) / (i+1))
        else:
            moving_avg.append(sum(avg_txns[i-window+1:i+1]) / window)
    
    ax4.plot(dates, avg_txns, color='#9b59b6', alpha=0.5, label='Daily Average')
    ax4.plot(dates, moving_avg, color='#e74c3c', linewidth=2, label=f'{window}-day Moving Avg')
    ax4.set_title('Transaction Value Trend', fontweight='bold')
    ax4.set_ylabel('Avg Amount (Rs.)')
    ax4.legend()
    ax4.tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig(f'{IMG_DIR}/fig5_daily_fee_trends.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 5 saved")

# ============================================================
# FIGURE 6: Semester-wise Fee Analysis
# ============================================================
def fig6_semester_analysis():
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    semesters = list(range(1, 9))
    
    # Collection Rate by Semester
    ax1 = axes[0]
    sem_rates = []
    for sem in semesters:
        sem_students = [s for s in students if s['semester'] == sem]
        if sem_students:
            total_expected = sum(s['total_fee'] for s in sem_students)
            total_paid = sum(s['paid_amount'] for s in sem_students)
            rate = (total_paid / total_expected) * 100 if total_expected > 0 else 0
        else:
            rate = 0
        sem_rates.append(rate)
    
    bars = ax1.bar(semesters, sem_rates, color=['#3498db', '#2ecc71', '#e74c3c', '#f39c12', '#9b59b6', '#1abc9c', '#e67e22', '#95a5a6'])
    ax1.set_xlabel('Semester')
    ax1.set_ylabel('Collection Rate (%)')
    ax1.set_title('Collection Rate by Semester', fontweight='bold')
    for bar in bars:
        ax1.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 1,
                f'{bar.get_height():.1f}%', ha='center', va='bottom', fontsize=9)
    
    # Student Count by Semester
    ax2 = axes[1]
    sem_counts = [len([s for s in students if s['semester'] == sem]) for sem in semesters]
    paid_counts = [len([s for s in students if s['semester'] == sem and s['payment_status'] == 'Fully Paid']) for sem in semesters]
    unpaid_counts = [len([s for s in students if s['semester'] == sem and s['payment_status'] == 'Unpaid']) for sem in semesters]
    
    x = np.arange(len(semesters))
    width = 0.25
    ax2.bar(x - width, sem_counts, width, label='Total Students', color='#3498db')
    ax2.bar(x, paid_counts, width, label='Fully Paid', color='#2ecc71')
    ax2.bar(x + width, unpaid_counts, width, label='Unpaid', color='#e74c3c')
    ax2.set_xticks(x)
    ax2.set_xticklabels([f'Sem {s}' for s in semesters])
    ax2.set_ylabel('Number of Students')
    ax2.set_title('Student Count by Payment Status', fontweight='bold')
    ax2.legend()
    
    plt.tight_layout()
    plt.savefig(f'{IMG_DIR}/fig6_semester_fee_analysis.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 6 saved")

# ============================================================
# FIGURE 7: Outstanding Payment Analysis
# ============================================================
def fig7_outstanding():
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Outstanding by Branch
    ax1 = axes[0]
    branches = list(branch_summary.keys())
    outstanding_amounts = [branch_summary[b]['total_outstanding'] for b in branches]
    bars = ax1.barh(branches, outstanding_amounts, color='#e74c3c')
    ax1.set_xlabel('Outstanding Amount (Rs.)')
    ax1.set_title('Outstanding Payment by Branch', fontweight='bold')
    for i, bar in enumerate(bars):
        ax1.text(bar.get_width() + 5000, bar.get_y() + bar.get_height()/2,
                f'Rs. {outstanding_amounts[i]:,}', va='center', fontsize=9)
    
    # Outstanding Distribution
    ax2 = axes[1]
    outstanding_vals = [s['outstanding'] for s in students if s['outstanding'] > 0]
    ranges = ['0-10k', '10k-30k', '30k-50k', '50k-70k', '70k-95k']
    bins_edges = [0, 10000, 30000, 50000, 70000, 95000]
    counts, _ = np.histogram(outstanding_vals, bins=bins_edges)
    
    colors = ['#e74c3c', '#e67e22', '#f39c12', '#f1c40f', '#2ecc71']
    bars = ax2.bar(ranges, counts, color=colors)
    ax2.set_ylabel('Number of Students')
    ax2.set_title('Outstanding Amount Distribution', fontweight='bold')
    for bar in bars:
        ax2.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.5,
                str(int(bar.get_height())), ha='center', va='bottom', fontsize=10)
    
    plt.tight_layout()
    plt.savefig(f'{IMG_DIR}/fig7_outstanding_analysis.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 7 saved")

# ============================================================
# FIGURE 8: Collection Efficiency Metrics
# ============================================================
def fig8_efficiency():
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    eff = gen_data.get('efficiency_metrics', {})
    
    # Gauge Chart for Collection Rate
    ax1 = axes[0, 0]
    rate = eff.get('overall_collection_rate', 65)
    gauge_values = [rate, 100 - rate]
    gauge_colors = ['#27ae60' if rate >= 70 else '#f39c12', '#ecf0f1']
    wedges = ax1.pie(gauge_values, startangle=90, colors=gauge_colors,
                     wedgeprops=dict(width=0.3))
    ax1.text(0, 0, f'{rate:.1f}%', ha='center', va='center', fontsize=20, fontweight='bold')
    ax1.set_title('Overall Collection Rate', fontweight='bold')
    
    # Payment Status Rates
    ax2 = axes[0, 1]
    full_rate = eff.get('full_payment_rate', 0)
    partial_rate = eff.get('partial_payment_rate', 0)
    default_rate = eff.get('default_rate', 0)
    
    categories = ['Fully Paid', 'Partially Paid', 'Unpaid']
    values = [full_rate, partial_rate, default_rate]
    colors = ['#2ecc71', '#f39c12', '#e74c3c']
    bars = ax2.bar(categories, values, color=colors)
    ax2.set_ylabel('Percentage (%)')
    ax2.set_title('Payment Status Rates', fontweight='bold')
    ax2.set_ylim(0, 100)
    for bar in bars:
        ax2.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 1,
                f'{bar.get_height():.1f}%', ha='center', va='bottom')
    
    # Monthly Collection Trend
    ax3 = axes[1, 0]
    months = sorted(monthly_summary.keys())
    amounts = [monthly_summary[m]['total_amount'] for m in months]
    ax3.plot(range(len(months)), amounts, marker='o', color='#3498db', linewidth=2)
    ax3.fill_between(range(len(months)), amounts, alpha=0.2, color='#3498db')
    ax3.set_xticks(range(len(months)))
    ax3.set_xticklabels([m.replace('-', '/') for m in months], rotation=45)
    ax3.set_ylabel('Amount Collected (Rs.)')
    ax3.set_title('Monthly Collection Trend', fontweight='bold')
    
    # Forecast
    ax4 = axes[1, 1]
    forecast = gen_data.get('forecast', {})
    forecast_data = {
        'Current Rate': forecast.get('current_collection_rate', 65),
        'Projected Rate': forecast.get('projected_final_rate', 78),
        'Target Rate': 90
    }
    
    bars = ax4.bar(list(forecast_data.keys()), list(forecast_data.values()),
                   color=['#3498db', '#2ecc71', '#e74c3c'])
    ax4.set_ylabel('Collection Rate (%)')
    ax4.set_title('Fee Collection Forecast', fontweight='bold')
    ax4.set_ylim(0, 100)
    for bar in bars:
        ax4.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 1,
                f'{bar.get_height():.1f}%', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig(f'{IMG_DIR}/fig8_collection_efficiency.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 8 saved")

# ============================================================
# FIGURE 9: System Architecture
# ============================================================
def fig9_system_architecture():
    fig, ax = plt.subplots(figsize=(14, 8))
    ax.axis('off')
    
    # Components
    components = {
        'Student Portal': (2, 7),
        'Admin Panel': (8, 7),
        'Fee Management Engine': (5, 4.5),
        'Payment Gateway': (2, 2),
        'Receipt Generator': (5, 2),
        'Notification Service': (8, 2),
        'Database': (5, -0.5),
        'Analytics & Reports': (8, -0.5)
    }
    
    colors_map = {
        'Student Portal': '#3498db',
        'Admin Panel': '#9b59b6',
        'Fee Management Engine': '#e74c3c',
        'Payment Gateway': '#2ecc71',
        'Receipt Generator': '#f39c12',
        'Notification Service': '#1abc9c',
        'Database': '#95a5a6',
        'Analytics & Reports': '#e67e22'
    }
    
    # Draw boxes
    for name, (x, y) in components.items():
        box = FancyBboxPatch((x-1.2, y-0.4), 2.4, 0.8, boxstyle="round,pad=0.3",
                            facecolor=colors_map[name], edgecolor='black', linewidth=2)
        ax.add_patch(box)
        ax.text(x, y, name, ha='center', va='center', fontsize=11, fontweight='bold', color='white')
    
    # Draw arrows
    arrows = [
        ('Student Portal', 'Fee Management Engine'),
        ('Admin Panel', 'Fee Management Engine'),
        ('Fee Management Engine', 'Payment Gateway'),
        ('Fee Management Engine', 'Receipt Generator'),
        ('Fee Management Engine', 'Database'),
        ('Payment Gateway', 'Receipt Generator'),
        ('Receipt Generator', 'Notification Service'),
        ('Database', 'Analytics & Reports'),
        ('Fee Management Engine', 'Notification Service')
    ]
    
    for src, dst in arrows:
        sx, sy = components[src]
        dx, dy = components[dst]
        ax.annotate('', xy=(dx, dy+0.4), xytext=(sx, sy-0.4),
                   arrowprops=dict(arrowstyle='->', color='black', lw=2))
    
    ax.set_xlim(-1, 11)
    ax.set_ylim(-2, 9)
    ax.set_title('Fee Management System Architecture', fontsize=16, fontweight='bold', fontfamily='Times New Roman')
    
    plt.tight_layout()
    plt.savefig(f'{IMG_DIR}/fig9_system_architecture.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 9 saved")

# ============================================================
# FIGURE 10: Fee Category Distribution
# ============================================================
def fig10_fee_categories():
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Fee Structure Comparison
    ax1 = axes[0]
    branches = list(FEE_STRUCTURE.keys()) if 'FEE_STRUCTURE' in dir() else list(branch_summary.keys())
    
    from data_generator import FEE_STRUCTURE
    categories = ['Tuition Fee', 'Examination Fee', 'Library Fee', 'Laboratory Fee']
    x = np.arange(len(branches))
    width = 0.2
    
    colors = ['#3498db', '#2ecc71', '#e74c3c', '#f39c12']
    for i, cat in enumerate(categories):
        values = [FEE_STRUCTURE[b].get(cat, 0) for b in branches]
        ax1.bar(x + i*width - width*1.5, values, width, label=cat, color=colors[i])
    
    ax1.set_xticks(x)
    ax1.set_xticklabels([b[:4] for b in branches], rotation=30)
    ax1.set_ylabel('Amount (Rs.)')
    ax1.set_title('Fee Structure by Branch', fontweight='bold')
    ax1.legend()
    
    # Payment Method Distribution
    ax2 = axes[1]
    methods = list(payment_method_stats.keys())
    counts = [payment_method_stats[m]['total_transactions'] for m in methods]
    
    explode = [0.05] * len(methods)
    ax2.pie(counts, labels=methods, autopct='%1.1f%%', explode=explode,
            startangle=90, shadow=True)
    ax2.set_title('Transaction Distribution by Payment Method', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(f'{IMG_DIR}/fig10_fee_category_distribution.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 10 saved")

# ============================================================
# FIGURE 11: Payment Gateway Flowchart
# ============================================================
def fig11_gateway_flowchart():
    fig, ax = plt.subplots(figsize=(14, 10))
    ax.axis('off')
    
    # Flowchart steps
    steps = {
        'Student Initiates Payment': (5, 9),
        'Redirect to Payment Gateway': (5, 7.5),
        'Gateway Authentication': (2, 6),
        'Payment Processing': (5, 6),
        'Fraud Detection Check': (8, 6),
        'Transaction Authorization': (5, 4.5),
        'Payment Successful': (3, 3),
        'Payment Failed': (7, 3),
        'Generate Digital Receipt': (5, 1.5),
        'Update Database': (2, 0),
        'Send Confirmation': (5, 0),
        'Update Balance': (8, 0)
    }
    
    colors_map = {
        'Student Initiates Payment': '#3498db',
        'Redirect to Payment Gateway': '#3498db',
        'Gateway Authentication': '#f39c12',
        'Payment Processing': '#f39c12',
        'Fraud Detection Check': '#f39c12',
        'Transaction Authorization': '#2ecc71',
        'Payment Successful': '#2ecc71',
        'Payment Failed': '#e74c3c',
        'Generate Digital Receipt': '#9b59b6',
        'Update Database': '#95a5a6',
        'Send Confirmation': '#1abc9c',
        'Update Balance': '#e67e22'
    }
    
    # Draw boxes
    for name, (x, y) in steps.items():
        box = FancyBboxPatch((x-1.5, y-0.3), 3, 0.6, boxstyle="round,pad=0.2",
                            facecolor=colors_map[name], edgecolor='black', linewidth=1.5)
        ax.add_patch(box)
        ax.text(x, y, name, ha='center', va='center', fontsize=9, fontweight='bold', color='white')
    
    # Draw connections
    connections = [
        ('Student Initiates Payment', 'Redirect to Payment Gateway'),
        ('Redirect to Payment Gateway', 'Gateway Authentication'),
        ('Redirect to Payment Gateway', 'Payment Processing'),
        ('Redirect to Payment Gateway', 'Fraud Detection Check'),
        ('Gateway Authentication', 'Transaction Authorization'),
        ('Payment Processing', 'Transaction Authorization'),
        ('Fraud Detection Check', 'Transaction Authorization'),
        ('Transaction Authorization', 'Payment Successful'),
        ('Transaction Authorization', 'Payment Failed'),
        ('Payment Successful', 'Generate Digital Receipt'),
        ('Generate Digital Receipt', 'Update Database'),
        ('Generate Digital Receipt', 'Send Confirmation'),
        ('Generate Digital Receipt', 'Update Balance')
    ]
    
    for src, dst in connections:
        sx, sy = steps[src]
        dx, dy = steps[dst]
        ax.annotate('', xy=(dx, dy+0.3), xytext=(sx, sy-0.3),
                   arrowprops=dict(arrowstyle='->', color='black', lw=1.5))
    
    ax.set_xlim(-1, 11)
    ax.set_ylim(-1.5, 10.5)
    ax.set_title('Payment Gateway Processing Flow', fontsize=16, fontweight='bold', fontfamily='Times New Roman')
    
    plt.tight_layout()
    plt.savefig(f'{IMG_DIR}/fig11_gateway_flowchart.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 11 saved")

# ============================================================
# FIGURE 12: Alert and Notification System
# ============================================================
def fig12_alert_system():
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Alert Types
    ax1 = axes[0]
    alert_types = ['Payment Due Reminder', 'Overdue Payment Alert', 'Partial Payment Notice',
                   'Receipt Generated', 'Payment Confirmation', 'Failed Payment Alert']
    alert_counts = [35, 20, 15, 45, 50, 8]
    colors = ['#3498db', '#e74c3c', '#f39c12', '#2ecc71', '#9b59b6', '#e67e22']
    
    bars = ax1.barh(alert_types, alert_counts, color=colors)
    ax1.set_xlabel('Number of Notifications')
    ax1.set_title('Notification Distribution by Type', fontweight='bold')
    
    # Delivery Channels
    ax2 = axes[1]
    channels = ['Email', 'SMS', 'In-App Notification', 'WhatsApp']
    channel_counts = [45, 30, 20, 5]
    
    ax2.pie(channel_counts, labels=channels, autopct='%1.1f%%',
            colors=['#3498db', '#2ecc71', '#f39c12', '#e74c3c'],
            startangle=90, shadow=True)
    ax2.set_title('Notification Delivery Channels', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(f'{IMG_DIR}/fig12_alert_notification_system.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 12 saved")

# ============================================================
# FIGURE 13: Registration Efficiency / Processing Metrics
# ============================================================
def fig13_processing_metrics():
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Processing Time Distribution
    ax1 = axes[0, 0]
    processing_times = np.random.normal(2.5, 1.0, 100)
    processing_times = np.clip(processing_times, 0.5, 8.0)
    ax1.hist(processing_times, bins=20, color='#3498db', edgecolor='black', alpha=0.7)
    ax1.axvline(np.mean(processing_times), color='red', linestyle='--', label=f'Avg: {np.mean(processing_times):.1f}s')
    ax1.set_xlabel('Processing Time (seconds)')
    ax1.set_ylabel('Frequency')
    ax1.set_title('Payment Processing Time Distribution', fontweight='bold')
    ax1.legend()
    
    # Gateway Usage
    ax2 = axes[0, 1]
    sec_report = gen_data.get('security_report', {})
    gateway_dist = sec_report.get('gateway_distribution', {'Razorpay': 80, 'PayU': 60, 'CCAvenue': 50, 'BillDesk': 45, 'Paytm': 35})
    gates = list(gateway_dist.keys())
    counts = list(gateway_dist.values())
    
    bars = ax2.bar(gates, counts, color=['#3498db', '#2ecc71', '#e74c3c', '#f39c12', '#9b59b6'])
    ax2.set_ylabel('Number of Transactions')
    ax2.set_title('Payment Gateway Usage Distribution', fontweight='bold')
    
    # Success Rate by Gateway
    ax3 = axes[1, 0]
    security_report_data = gen_data.get('security_report', {})
    success_rate = security_report_data.get('success_rate', 75)
    
    gauge_values = [success_rate, 100 - success_rate]
    gauge_colors = ['#27ae60', '#ecf0f1']
    ax3.pie(gauge_values, startangle=90, colors=gauge_colors, wedgeprops=dict(width=0.3))
    ax3.text(0, 0, f'{success_rate:.1f}%', ha='center', va='center', fontsize=20, fontweight='bold')
    ax3.set_title('Overall Payment Success Rate', fontweight='bold')
    
    # System Performance Timeline
    ax4 = axes[1, 1]
    days = range(1, 31)
    avg_times = [2.5 + np.random.uniform(-0.5, 0.5) for _ in days]
    error_rates = [np.random.uniform(2, 8) for _ in days]
    
    ax4_twin = ax4.twinx()
    ax4.plot(days, avg_times, 'b-o', label='Avg Processing Time (s)', linewidth=2)
    ax4_twin.plot(days, error_rates, 'r-s', label='Error Rate (%)', linewidth=2)
    ax4.set_xlabel('Day')
    ax4.set_ylabel('Processing Time (s)')
    ax4_twin.set_ylabel('Error Rate (%)')
    ax4.set_title('System Performance Timeline', fontweight='bold')
    ax4.legend(loc='upper left')
    ax4_twin.legend(loc='upper right')
    
    plt.tight_layout()
    plt.savefig(f'{IMG_DIR}/fig13_processing_metrics.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 13 saved")

# ============================================================
# FIGURE 14: Capacity Constraint / Outstanding Forecast
# ============================================================
def fig14_forecast_analysis():
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    forecast = gen_data.get('forecast', {})
    outstanding = gen_data.get('outstanding_analysis', {})
    
    # Outstanding by Branch (Horizontal Bar)
    ax1 = axes[0]
    outstanding_analysis = gen_data.get('outstanding_analysis', {})
    branches = list(branch_summary.keys())
    outstanding_amounts = [branch_summary[b]['total_outstanding'] for b in branches]
    
    sorted_idx = np.argsort(outstanding_amounts)
    sorted_branches = [branches[i] for i in sorted_idx]
    sorted_amounts = [outstanding_amounts[i] for i in sorted_idx]
    
    bars = ax1.barh(sorted_branches, sorted_amounts, color='#e74c3c')
    ax1.set_xlabel('Outstanding Amount (Rs.)')
    ax1.set_title('Outstanding Payment Forecast by Branch', fontweight='bold')
    for i, (bar, amt) in enumerate(zip(bars, sorted_amounts)):
        ax1.text(bar.get_width() + 5000, bar.get_y() + bar.get_height()/2,
                f'Rs. {amt:,}', va='center', fontsize=9)
    
    # Forecast Progress
    ax2 = axes[1]
    current_rate = forecast.get('current_collection_rate', 65)
    projected = forecast.get('projected_final_rate', 78)
    
    ax2.barh(['Current', 'Projected', 'Target'], [current_rate, projected, 90],
             color=['#3498db', '#2ecc71', '#e74c3c'])
    ax2.set_xlabel('Collection Rate (%)')
    ax2.set_title('Collection Rate Forecast', fontweight='bold')
    ax2.set_xlim(0, 100)
    
    # Add text
    ax2.text(current_rate + 1, 0, f'{current_rate:.1f}%', va='center', fontsize=10)
    ax2.text(projected + 1, 1, f'{projected:.1f}%', va='center', fontsize=10)
    ax2.text(90 + 1, 2, '90%', va='center', fontsize=10)
    
    plt.tight_layout()
    plt.savefig(f'{IMG_DIR}/fig14_forecast_analysis.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 14 saved")

# ============================================================
# RUN ALL FIGURES
# ============================================================
if __name__ == '__main__':
    print("Generating all visualizations...")
    fig1_overview_dashboard()
    fig2_payment_status()
    fig3_branch_comparison()
    fig4_payment_methods()
    fig5_daily_trends()
    fig6_semester_analysis()
    fig7_outstanding()
    fig8_efficiency()
    fig9_system_architecture()
    fig10_fee_categories()
    fig11_gateway_flowchart()
    fig12_alert_system()
    fig13_processing_metrics()
    fig14_forecast_analysis()
    print("All 14 visualizations generated successfully!")
