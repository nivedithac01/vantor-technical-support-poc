"""
Vantor Technical Support Operations Monitor

CLI tool for technical and customer support teams handling EMEA customers.
Provides visibility into customer case queues, SaaS incident tracking,
order status dashboards, escalation workflows, and on-call rotation.
"""

import argparse
import csv
import io
import os
import sys
from datetime import datetime, timedelta
import random

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def _load_csv(filename):
    """Load CSV data from the data directory."""
    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def cmd_case_queue(args):
    """Display EMEA customer case queue with priority and SLA status."""
    cases = _load_csv("cases.csv")
    if not cases:
        print("No case data found.")
        return

    print("\n=== EMEA Customer Case Queue ===\n")
    print(f"{'Case ID':<12} {'Customer':<22} {'Region':<8} {'Priority':<10} {'Type':<18} {'SLA Status':<12} {'Assigned To':<16}")
    print("-" * 100)

    open_cases = [c for c in cases if c["status"] == "Open"]
    if args.region:
        open_cases = [c for c in open_cases if c["region"].upper() == args.region.upper()]

    for case in sorted(open_cases, key=lambda x: {"P1": 0, "P2": 1, "P3": 2, "P4": 3}.get(x["priority"], 4)):
        sla_flag = "AT RISK" if case.get("sla_risk", "false") == "true" else "OK"
        print(f"{case['case_id']:<12} {case['customer']:<22} {case['region']:<8} {case['priority']:<10} {case['type']:<18} {sla_flag:<12} {case['assigned_to']:<16}")

    total = len(open_cases)
    at_risk = sum(1 for c in open_cases if c.get("sla_risk", "false") == "true")
    p1_count = sum(1 for c in open_cases if c["priority"] == "P1")
    print(f"\nTotal open: {total} | P1 critical: {p1_count} | SLA at risk: {at_risk}")


def cmd_saas_incidents(args):
    """Display SaaS platform incident tracker."""
    incidents = _load_csv("saas_incidents.csv")
    if not incidents:
        print("No SaaS incident data found.")
        return

    print("\n=== SaaS Platform Incident Tracker ===\n")
    print(f"{'Incident ID':<14} {'Platform':<20} {'Severity':<10} {'Status':<12} {'Reported By':<18} {'Description':<35}")
    print("-" * 110)

    for inc in incidents:
        desc = inc["description"][:33] + ".." if len(inc["description"]) > 35 else inc["description"]
        print(f"{inc['incident_id']:<14} {inc['platform']:<20} {inc['severity']:<10} {inc['status']:<12} {inc['reported_by']:<18} {desc:<35}")

    total = len(incidents)
    active = sum(1 for i in incidents if i["status"] in ("Open", "Investigating"))
    print(f"\nTotal incidents: {total} | Active: {active}")


def cmd_order_status(args):
    """Display order status and quality control dashboard."""
    orders = _load_csv("orders.csv")
    if not orders:
        print("No order data found.")
        return

    print("\n=== Order Status & Quality Control Dashboard ===\n")
    print(f"{'Order ID':<12} {'Customer':<22} {'Product':<20} {'Status':<14} {'QC Status':<12} {'Region':<8} {'Value':<10}")
    print("-" * 100)

    for order in orders:
        print(f"{order['order_id']:<12} {order['customer']:<22} {order['product']:<20} {order['status']:<14} {order['qc_status']:<12} {order['region']:<8} {order['value']:<10}")

    total = len(orders)
    pending_qc = sum(1 for o in orders if o["qc_status"] == "Pending")
    in_progress = sum(1 for o in orders if o["status"] == "In Progress")
    print(f"\nTotal orders: {total} | In progress: {in_progress} | Pending QC: {pending_qc}")


def cmd_escalations(args):
    """Display escalation workflow status."""
    escalations = _load_csv("escalations.csv")
    if not escalations:
        print("No escalation data found.")
        return

    print("\n=== Escalation Workflow Status ===\n")
    print(f"{'Esc ID':<10} {'Case ID':<12} {'Escalated To':<18} {'Reason':<28} {'Status':<12} {'Days Open':<10}")
    print("-" * 92)

    for esc in escalations:
        print(f"{esc['escalation_id']:<10} {esc['case_id']:<12} {esc['escalated_to']:<18} {esc['reason']:<28} {esc['status']:<12} {esc['days_open']:<10}")

    total = len(escalations)
    pending = sum(1 for e in escalations if e["status"] == "Pending")
    print(f"\nTotal escalations: {total} | Pending: {pending}")


def cmd_oncall(args):
    """Display on-call rotation schedule."""
    oncall = _load_csv("oncall.csv")
    if not oncall:
        print("No on-call data found.")
        return

    print("\n=== On-Call Rotation Schedule ===\n")
    print(f"{'Week':<12} {'Primary':<18} {'Secondary':<18} {'Region Cover':<14} {'Notes':<30}")
    print("-" * 94)

    for entry in oncall:
        print(f"{entry['week']:<12} {entry['primary']:<18} {entry['secondary']:<18} {entry['region_cover']:<14} {entry['notes']:<30}")


def cmd_report(args):
    """Generate daily support summary report."""
    cases = _load_csv("cases.csv")
    incidents = _load_csv("saas_incidents.csv")
    orders = _load_csv("orders.csv")
    escalations = _load_csv("escalations.csv")

    print("\n" + "=" * 60)
    print("  VANTOR TECHNICAL SUPPORT - DAILY SUMMARY REPORT")
    print(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 60)

    # Case queue summary
    open_cases = [c for c in cases if c["status"] == "Open"]
    p1_cases = [c for c in open_cases if c["priority"] == "P1"]
    sla_risk = [c for c in open_cases if c.get("sla_risk", "false") == "true"]
    print(f"\n  CASE QUEUE")
    print(f"    Open cases:       {len(open_cases)}")
    print(f"    P1 critical:      {len(p1_cases)}")
    print(f"    SLA at risk:      {len(sla_risk)}")

    # SaaS incidents
    active_inc = [i for i in incidents if i["status"] in ("Open", "Investigating")]
    print(f"\n  SAAS INCIDENTS")
    print(f"    Active:           {len(active_inc)}")
    print(f"    Total tracked:    {len(incidents)}")

    # Orders
    pending_qc = [o for o in orders if o["qc_status"] == "Pending"]
    print(f"\n  ORDERS & QC")
    print(f"    Active orders:    {len(orders)}")
    print(f"    Pending QC:       {len(pending_qc)}")

    # Escalations
    pending_esc = [e for e in escalations if e["status"] == "Pending"]
    print(f"\n  ESCALATIONS")
    print(f"    Pending:          {len(pending_esc)}")
    print(f"    Total:            {len(escalations)}")

    print("\n" + "=" * 60)
    print("  ACTION ITEMS:")
    if p1_cases:
        for c in p1_cases:
            print(f"    [P1] {c['case_id']}: {c['customer']} - immediate attention required")
    if sla_risk:
        for c in sla_risk:
            print(f"    [SLA] {c['case_id']}: {c['customer']} - SLA breach imminent")
    if pending_qc:
        for o in pending_qc:
            print(f"    [QC] {o['order_id']}: {o['customer']} - quality check pending")
    print("=" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="Vantor Technical Support Operations Monitor - EMEA customer support visibility tool"
    )
    sub = parser.add_subparsers(dest="command", help="Available commands")

    # case-queue
    cq = sub.add_parser("case-queue", help="Display EMEA customer case queue")
    cq.add_argument("--region", choices=["EMEA", "EU", "MEA", "AF"], help="Filter by region")

    # saas-incidents
    sub.add_parser("saas-incidents", help="Display SaaS platform incident tracker")

    # order-status
    sub.add_parser("order-status", help="Display order status and QC dashboard")

    # escalations
    sub.add_parser("escalations", help="Display escalation workflow status")

    # oncall
    sub.add_parser("oncall", help="Display on-call rotation schedule")

    # report
    sub.add_parser("report", help="Generate daily support summary report")

    args = parser.parse_args()

    commands = {
        "case-queue": cmd_case_queue,
        "saas-incidents": cmd_saas_incidents,
        "order-status": cmd_order_status,
        "escalations": cmd_escalations,
        "oncall": cmd_oncall,
        "report": cmd_report,
    }

    if args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
