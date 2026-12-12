# whats-needed-tkinter
A category-based household product and expiration date tracker desktop app built with Python and Tkinter.

# 🛒 Ne Lazım? (What's Needed?)

A clean, category-based desktop application built with **Python** and **Tkinter** to organize household items and track their expiration dates in real time.


### ✨ Features

* **Category-Based Organization:** Manage items separately across *Fruits/Vegetables*, *Cleaning*, *Frozen Food*, *Food*, and *Notes*.
* **Smart Expiration Tracking:** Automatically calculates the remaining days from the entered expiration date and labels each item by status:
  * ✅ **Valid** — More than 3 days remaining
  * ⚠️ **Last 3 Days** — Expiring soon, prioritize usage
  * ❌ **Expired** — Past the expiration date
* **One-Click Filtering:** Filter your list in real time using radio buttons (*All*, *Expired*, *Last 3 Days*, *Valid*).
* **Input Validation & Safe Deletion:** Enforces the `DD.MM.YYYY` date format to prevent invalid entries and accurately deletes the selected item even while a filter is active.


### 🛠️ Built With

`Python 3` • `Tkinter` • `datetime`


