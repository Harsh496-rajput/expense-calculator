# Expense Calculator

Quickly total everyday food and travel spending without installing an accounting app.

## Overview and existing setup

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

## Technology stack

HTML, CSS and JavaScript.

## System architecture

```mermaid
flowchart TD
    N0["Food and travel inputs"] --> N1
    N1["Parse numeric values"] --> N2
    N2["Reject negative amounts"] --> N3
    N3["Add food and travel"] --> N4
    N4["Display total in rupees"]
```

## Application workflow

```mermaid
flowchart LR
    N0["Enter food expense"] --> N1
    N1["Enter travel expense or leave empty"] --> N2
    N2["Click Calculate"] --> N3
    N3["Validate numbers"] --> N4
    N4["Show combined total"]
```

## How to use

1. Enter food expense.
2. Enter travel expense or leave empty.
3. Click Calculate.
4. Validate numbers.
5. Show combined total.

## Project structure

```text
expense-calculator/
├── README.md
└── index.html
```

## Suggested verification checklist

- [ ] Confirm 100 and 50 returns ₹150.
- [ ] Confirm empty category is treated as zero.
- [ ] Check negative inputs are rejected.

This is a reproducible checklist for local verification; the documentation update does not claim that these tests were executed.

## Repository and portfolio

[Source code](https://github.com/Harsh496-rajput/expense-calculator) · [Harsh Raj portfolio](https://www.harshrajportfolio.in/)
