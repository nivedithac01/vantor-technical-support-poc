"""Tests for Vantor Technical Support Operations Monitor."""

import subprocess
import sys
import os

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def _run(cmd_args):
    """Run the CLI with given arguments and return output."""
    result = subprocess.run(
        [sys.executable, APP_PATH] + cmd_args,
        capture_output=True, text=True
    )
    return result


def test_case_queue():
    """Test case-queue command displays open cases."""
    result = _run(["case-queue"])
    assert result.returncode == 0
    assert "EMEA Customer Case Queue" in result.stdout
    assert "CS-1001" in result.stdout
    assert "AT RISK" in result.stdout


def test_case_queue_region_filter():
    """Test case-queue command with region filter."""
    result = _run(["case-queue", "--region", "MEA"])
    assert result.returncode == 0
    assert "CS-1010" in result.stdout


def test_saas_incidents():
    """Test saas-incidents command displays incidents."""
    result = _run(["saas-incidents"])
    assert result.returncode == 0
    assert "SaaS Platform Incident Tracker" in result.stdout
    assert "INC-2001" in result.stdout


def test_order_status():
    """Test order-status command displays orders and QC status."""
    result = _run(["order-status"])
    assert result.returncode == 0
    assert "Order Status" in result.stdout
    assert "ORD-3001" in result.stdout
    assert "Pending" in result.stdout


def test_escalations():
    """Test escalations command displays escalation workflow."""
    result = _run(["escalations"])
    assert result.returncode == 0
    assert "Escalation Workflow" in result.stdout
    assert "ESC-4001" in result.stdout


def test_oncall():
    """Test oncall command displays rotation schedule."""
    result = _run(["oncall"])
    assert result.returncode == 0
    assert "On-Call Rotation" in result.stdout
    assert "Sarah Chen" in result.stdout


def test_report():
    """Test report command generates daily summary."""
    result = _run(["report"])
    assert result.returncode == 0
    assert "DAILY SUMMARY REPORT" in result.stdout
    assert "CASE QUEUE" in result.stdout
    assert "ACTION ITEMS" in result.stdout


def test_help():
    """Test help output when no command given."""
    result = _run([])
    assert result.returncode == 0
    assert "case-queue" in result.stdout
