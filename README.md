# Expense Calculator

A lightweight browser-based calculator for adding food and travel expenses in Indian rupees. Built with HTML, CSS and JavaScript, with no external dependencies.

## Getting started

Clone the repository or download its ZIP archive, then open `index.html` in a browser. No installation or build step is required.

## Usage

1. Enter food and travel expenses.
2. Click **Calculate** to display their combined total.
3. Leave an unused category empty to treat it as zero.

Negative amounts are rejected with an alert.

## Manual verification checklist

| Food | Travel | Expected result |
| --- | --- | --- |
| 100 | 50 | ₹150 |
| 0 | 0 | ₹0 |
| empty | 25 | ₹25 |
| -10 | 20 | Validation alert |

The calculator currently displays totals only; it does not save expense history.
